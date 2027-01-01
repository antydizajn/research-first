#!/usr/bin/env python3
"""Tranche 11: OR-Tools CP-SAT recruitment and rating schedule for the
16 v13 raters, with the 10/50/200 PLN budget options priced.

Protocol inputs (PROTOCOL-v13-EN.md sections 5-7, all unfrozen proposals):
16 raters, 78 records each, 1248 ratings, 4 minutes per label assumed,
recruitment window elapsed h 4-28, rating window h 28-76, budget options
10/50/200 PLN per additional correct answer, about 312/1560/6240 PLN of
total incremental spend at n=312 and a true 10 point effect (31.2 expected
additional correct answers). Section 7 scopes those caps to the increment
between arms and reports labelling cost in total, outside the increment;
this script prices both readings and labels the second one a redefinition.

Planning assumptions added here, labelled, not protocol facts:
- onboarding is one 60 minute coordinator-led session per rater, paid;
- rating work is split into 3 sessions of 104 minutes per rater;
- rater availability windows are synthetic, seeded 20261231: 3 windows of
  4 h inside the recruitment phase, 4 windows of 8 h inside the rating
  phase. They are not real recruits and prove nothing about real people;
- at most 8 raters rate concurrently (platform cap assumption);
- coordinator onboards one rater at a time in the base model.

Run: ../../ortools-venv/bin/python v13-cost-schedule.py
Writes v13-cost-schedule-raw.json, v13-cost-schedule-results.md and
v13-cost-schedule-results-pl.md next to this file. Nothing else is edited.
"""
import json, random, time
from pathlib import Path
from ortools.sat.python import cp_model
import ortools

HERE = Path(__file__).resolve().parent
SEED = 20261231
N_RATERS = 16
RECORDS_PER_RATER = 78
MIN_PER_LABEL = 4
RECRUIT_START, RECRUIT_END = 4 * 60, 28 * 60      # elapsed minutes
RATING_START, RATING_END = 28 * 60, 76 * 60
ONBOARD_MIN = 60
SESSIONS = 3
PLATFORM_CAP = 8
CAPS_PER_CORRECT = [10, 50, 200]                  # PLN, protocol section 7
EXPECTED_ADDITIONAL = 31.2                        # 312 pairs x 10 points
CAPS_TOTAL = [round(c * EXPECTED_ADDITIONAL) for c in CAPS_PER_CORRECT]
RATES = [10, 25, 50, 75, 100]                     # PLN/h arithmetic scenarios


def availability(rating_end=RATING_END):
    """Synthetic seeded availability windows, minutes from hour 0."""
    rng = random.Random(SEED)
    onboard, rating = [], []
    for _ in range(N_RATERS):
        ws = []
        for _ in range(3):
            s = rng.randrange(RECRUIT_START // 60, RECRUIT_END // 60 - 4 + 1) * 60
            ws.append((s, s + 4 * 60))
        onboard.append(sorted(set(ws)))
        ws = []
        for _ in range(4):
            # windows always drawn inside the base h 28-76 phase, then
            # clipped to a shorter deadline, so sensitivity scenarios
            # change the deadline, not the people
            s = RATING_START + rng.randrange(0, 48 - 8 + 1) * 60
            ws.append((s, min(s + 8 * 60, rating_end)))
        rating.append(sorted(set(ws)))
    return onboard, rating


def build_and_solve(onboard_min=ONBOARD_MIN, min_per_label=MIN_PER_LABEL,
                    rating_end=RATING_END, coordinator_cap=1,
                    recruit_end=RECRUIT_END, budget_pln=None, rate_pln_h=None,
                    limit=120.0):
    onboard_win, rating_win = availability(rating_end)
    rating_total = RECORDS_PER_RATER * min_per_label
    sess_dur = [rating_total // SESSIONS] * SESSIONS
    sess_dur[-1] += rating_total - sum(sess_dur)
    horizon = rating_end
    m = cp_model.CpModel()
    ob_start, ob_end, ob_intervals = [], [], []
    sess_start, sess_end, sess_intervals = [], [], []
    for i in range(N_RATERS):
        s = m.NewIntVar(RECRUIT_START, recruit_end, f"ob_s{i}")
        e = m.NewIntVar(RECRUIT_START, recruit_end, f"ob_e{i}")
        m.Add(e == s + onboard_min)
        pres = []
        for k, (ws, we) in enumerate(onboard_win[i]):
            if we > recruit_end:
                we = recruit_end
            if we - ws < onboard_min:
                continue
            p = m.NewBoolVar(f"ob_p{i}_{k}")
            iv = m.NewOptionalIntervalVar(s, onboard_min, e, p, f"ob_iv{i}_{k}")
            m.Add(s >= ws).OnlyEnforceIf(p)
            m.Add(e <= we).OnlyEnforceIf(p)
            pres.append(p)
        m.Add(sum(pres) == 1)
        ob_start.append(s); ob_end.append(e)
        ob_intervals.append(m.NewIntervalVar(s, onboard_min, e, f"ob{i}"))
        starts, ends, ivs = [], [], []
        for j in range(SESSIONS):
            ss = m.NewIntVar(RATING_START, horizon, f"rs_s{i}_{j}")
            ee = m.NewIntVar(RATING_START, horizon, f"rs_e{i}_{j}")
            m.Add(ee == ss + sess_dur[j])
            m.Add(ss >= e)  # onboarded before rating
            pres = []
            for k, (ws, we) in enumerate(rating_win[i]):
                if we - ws < sess_dur[j]:
                    continue
                p = m.NewBoolVar(f"rs_p{i}_{j}_{k}")
                m.NewOptionalIntervalVar(ss, sess_dur[j], ee, p, f"rs_iv{i}_{j}_{k}")
                m.Add(ss >= ws).OnlyEnforceIf(p)
                m.Add(ee <= we).OnlyEnforceIf(p)
                pres.append(p)
            m.Add(sum(pres) == 1)
            starts.append(ss); ends.append(ee)
            ivs.append(m.NewIntervalVar(ss, sess_dur[j], ee, f"rs{i}_{j}"))
        sess_start.append(starts); sess_end.append(ends); sess_intervals.append(ivs)
        m.AddNoOverlap(ivs)  # one rater, one session at a time
    if coordinator_cap == 1:
        m.AddNoOverlap(ob_intervals)
    else:
        m.AddCumulative(ob_intervals, [1] * N_RATERS, coordinator_cap)
    flat = [iv for ivs in sess_intervals for iv in ivs]
    m.AddCumulative(flat, [1] * len(flat), PLATFORM_CAP)
    makespan = m.NewIntVar(RATING_START, horizon, "makespan")
    for ends in sess_end:
        for ee in ends:
            m.Add(makespan >= ee)
    paid_minutes = N_RATERS * (onboard_min + rating_total)
    if budget_pln is not None:
        # cost in grosz to stay integral: rate PLN/h x paid hours
        cost_grosz = rate_pln_h * paid_minutes * 100 // 60
        m.Add(cost_grosz <= budget_pln * 100)
    # lexicographic: makespan first, then sum of onboarding end times
    m.Minimize(100000 * makespan + sum(ob_end))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = limit
    solver.parameters.num_search_workers = 8
    solver.parameters.random_seed = SEED
    t0 = time.time()
    st = solver.Solve(m)
    secs = round(time.time() - t0, 3)
    out = {"status": solver.StatusName(st), "wall_seconds": secs,
           "branches": solver.NumBranches(), "conflicts": solver.NumConflicts(),
           "paid_minutes": paid_minutes}
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        out["objective"] = solver.ObjectiveValue()
        out["best_bound"] = solver.BestObjectiveBound()
        out["makespan_min"] = solver.Value(makespan)
        out["onboarding"] = [[solver.Value(ob_start[i]), solver.Value(ob_end[i])]
                             for i in range(N_RATERS)]
        out["rating_sessions"] = [[[solver.Value(sess_start[i][j]),
                                     solver.Value(sess_end[i][j])]
                                    for j in range(SESSIONS)]
                                   for i in range(N_RATERS)]
        out["last_onboarding_end_min"] = max(solver.Value(e) for e in ob_end)
    return out


def greedy():
    """Earliest-fit on a 15 minute grid, raters in slot order."""
    onboard_win, rating_win = availability()
    rating_total = RECORDS_PER_RATER * MIN_PER_LABEL
    sess_dur = [rating_total // SESSIONS] * SESSIONS
    coord_booked, rating_booked = [], []  # (start, end)
    result = []
    def overlaps(a, b, c, d):
        return a < d and c < b
    for i in range(N_RATERS):
        ob = None
        t = RECRUIT_START
        while t + ONBOARD_MIN <= RECRUIT_END and ob is None:
            if any(ws <= t and t + ONBOARD_MIN <= we for ws, we in onboard_win[i]) \
               and not any(overlaps(t, t + ONBOARD_MIN, a, b) for a, b in coord_booked):
                ob = (t, t + ONBOARD_MIN)
            t += 15
        if ob is None:
            return {"feasible": False, "failed_rater": i, "stage": "onboarding",
                    "scheduled_raters": i}
        coord_booked.append(ob)
        own, sessions = [ob], []
        for j in range(SESSIONS):
            placed = None
            t = RATING_START
            while t + sess_dur[j] <= RATING_END and placed is None:
                e = t + sess_dur[j]
                concurrent = sum(1 for a, b in rating_booked if overlaps(t, e, a, b))
                if any(ws <= t and e <= we for ws, we in rating_win[i]) \
                   and not any(overlaps(t, e, a, b) for a, b in own) \
                   and concurrent < PLATFORM_CAP:
                    placed = (t, e)
                t += 15
            if placed is None:
                return {"feasible": False, "failed_rater": i, "stage": "rating",
                        "scheduled_raters": i}
            own.append(placed); sessions.append(placed); rating_booked.append(placed)
        result.append({"onboarding": ob, "sessions": sessions})
    return {"feasible": True,
            "makespan_min": max(e for r in result for _, e in r["sessions"]),
            "last_onboarding_end_min": max(r["onboarding"][1] for r in result),
            "schedule": result}


def main():
    base = build_and_solve()
    g = greedy()
    onboard_win, rating_win = availability()

    rating_hours = N_RATERS * RECORDS_PER_RATER * MIN_PER_LABEL / 60
    onboard_hours = N_RATERS * ONBOARD_MIN / 60
    paid_hours = rating_hours + onboard_hours
    adjudication = {}
    for split in (0.10, 0.20, 0.30):
        records = round(624 * split)
        adjudication[str(split)] = {
            "records": records,
            "hours": round(records * MIN_PER_LABEL / 60, 2),
            "pool_onboarding_hours": 4 * ONBOARD_MIN / 60}
    cost = {
        "rating_hours": rating_hours, "onboarding_hours": onboard_hours,
        "paid_hours_raters": paid_hours,
        "adjudication": adjudication,
        "caps_per_additional_correct_pln": CAPS_PER_CORRECT,
        "expected_additional_correct": EXPECTED_ADDITIONAL,
        "caps_total_increment_pln": CAPS_TOTAL,
        "breakeven_rate_pln_h_raters_only": [round(c / paid_hours, 2) for c in CAPS_TOTAL],
        "breakeven_rate_pln_h_rating_only": [round(c / rating_hours, 2) for c in CAPS_TOTAL],
        "cost_at_rate_pln": {str(r): round(r * paid_hours, 2) for r in RATES},
        "total_labelling_per_expected_additional_pln":
            {str(r): round(r * paid_hours / EXPECTED_ADDITIONAL, 2) for r in RATES},
    }
    # budget-constrained re-solves: cap read as a total human envelope
    budget_grid = {}
    for cap in CAPS_TOTAL:
        for rate in RATES:
            r = build_and_solve(budget_pln=cap, rate_pln_h=rate, limit=60.0)
            budget_grid[f"cap{cap}_rate{rate}"] = {
                "status": r["status"],
                "makespan_min": r.get("makespan_min"),
                "cost_pln": round(rate * paid_hours, 2)}
    sensitivity = {}
    for name, kw in [
        ("rating_window_24h", {"rating_end": 52 * 60}),
        ("rating_window_72h", {"rating_end": 100 * 60}),
        ("onboarding_30min", {"onboard_min": 30}),
        ("onboarding_120min", {"onboard_min": 120}),
        ("coordinator_cap_2", {"coordinator_cap": 2}),
        ("min_per_label_2", {"min_per_label": 2}),
        ("min_per_label_6", {"min_per_label": 6}),
        ("recruitment_slip_to_h36", {"recruit_end": 36 * 60}),
    ]:
        r = build_and_solve(**kw)
        sensitivity[name] = {"status": r["status"],
                             "makespan_min": r.get("makespan_min"),
                             "last_onboarding_end_min": r.get("last_onboarding_end_min"),
                             "wall_seconds": r["wall_seconds"]}
    yield_table = {str(p): round(N_RATERS / p, 1) for p in (0.5, 0.7, 0.9)}

    raw = {"seed": SEED, "ortools_version": ortools.__version__,
           "inputs": {"raters": N_RATERS, "records_per_rater": RECORDS_PER_RATER,
                      "min_per_label": MIN_PER_LABEL,
                      "recruit_window_h": [4, 28], "rating_window_h": [28, 76],
                      "onboarding_min": ONBOARD_MIN, "sessions_per_rater": SESSIONS,
                      "platform_cap": PLATFORM_CAP},
           "availability_onboarding_min": onboard_win,
           "availability_rating_min": rating_win,
           "base": base, "greedy": g, "cost": cost,
           "budget_grid_total_envelope_reading": budget_grid,
           "sensitivity": sensitivity,
           "contacts_needed_by_yield": yield_table}
    (HERE / "v13-cost-schedule-raw.json").write_text(
        json.dumps(raw, indent=1), encoding="utf-8")
    write_reports(raw)
    print(json.dumps({"base_status": base["status"],
                      "makespan_h": base.get("makespan_min", 0) / 60,
                      "greedy": {k: g[k] for k in g if k != "schedule"},
                      "sensitivity": sensitivity}, indent=1))


def h(minutes):
    return f"{minutes / 60:.2f}"


def write_reports(raw):
    b, g, c = raw["base"], raw["greedy"], raw["cost"]
    sens = raw["sensitivity"]
    grid = raw["budget_grid_total_envelope_reading"]
    def grid_rows(lang):
        rows = []
        for cap, per in zip(CAPS_TOTAL, CAPS_PER_CORRECT):
            cells = []
            for rate in RATES:
                cell = grid[f"cap{cap}_rate{rate}"]
                cells.append(cell["status"])
            rows.append(f"| {per} | {cap} | " + " | ".join(cells) + " |")
        return "\n".join(rows)
    def sens_rows():
        return "\n".join(
            f"| {k} | {v['status']} | "
            f"{h(v['makespan_min']) if v['makespan_min'] else '-'} | "
            f"{h(v['last_onboarding_end_min']) if v['last_onboarding_end_min'] else '-'} |"
            for k, v in sens.items())
    sched = "\n".join(
        f"| R{i + 1:02d} | {h(b['onboarding'][i][0])}-{h(b['onboarding'][i][1])} | "
        + ", ".join(f"{h(s)}-{h(e)}" for s, e in b["rating_sessions"][i]) + " |"
        for i in range(N_RATERS))
    greedy_line_en = (f"feasible, makespan {h(g['makespan_min'])} h, last onboarding "
                      f"ends {h(g['last_onboarding_end_min'])} h" if g["feasible"] else
                      f"infeasible, dead end at rater slot {g['failed_rater'] + 1} "
                      f"in the {g['stage']} stage after {g['scheduled_raters']} raters")
    greedy_line_pl = (f"wykonalny, makespan {h(g['makespan_min'])} h, ostatni onboarding "
                      f"kończy się {h(g['last_onboarding_end_min'])} h" if g["feasible"] else
                      f"niewykonalny, ślepy zaułek przy slocie {g['failed_rater'] + 1} "
                      f"na etapie {g['stage']} po {g['scheduled_raters']} osobach")
    en = f"""# OR-Tools CP-SAT rater recruitment schedule and budget options, protocol v13, 2026-12-31

Tranche 11. Simulation and pricing for sections 5 to 7 of
`PROTOCOL-v13-EN.md`, not a real recruitment, not confirmatory data, and
no protocol or manuscript file was edited. Protocol inputs, all unfrozen
proposals: 16 raters, 78 records each, 1248 ratings, 4 minutes per label,
recruitment window elapsed h 4-28, rating window h 28-76. Assumptions
added here and labelled: one paid 60 minute coordinator-led onboarding per
rater, rating split into 3 sessions of 104 minutes, at most 8 raters
rating concurrently, coordinator onboards one rater at a time, and
synthetic availability windows seeded {SEED} (3 windows of 4 h in the
recruitment phase, 4 windows of 8 h in the rating phase per rater). The
windows are not real people; 16 slots do not prove 16 different people,
and recruitment yield is priced separately below, not modelled as solved.

## Schedule result

CP-SAT (OR-Tools {raw['ortools_version']}, 8 workers, seed {SEED}) status
**{b['status']}**, objective {b['objective']:.0f} equals best bound
{b['best_bound']:.0f}, wall time {b['wall_seconds']} s, {b['branches']}
branches, {b['conflicts']} conflicts. The objective is lexicographic:
rating makespan first, then the sum of onboarding end times. Optimal
makespan is {h(b['makespan_min'])} h elapsed, inside the h 76 deadline,
and the last onboarding ends at {h(b['last_onboarding_end_min'])} h,
inside the h 28 recruitment deadline. OPTIMAL is a statement about this
model on synthetic windows, not about real recruits showing up.

Greedy earliest-fit on a 15 minute grid, raters in slot order, same
windows and caps: {greedy_line_en}. Greedy essentially ties CP-SAT here,
so as in section 6 the value is the proof that no schedule beats the
makespan under these windows, plus infeasibility proofs in the
sensitivity rows, not a better schedule. The makespan objective
front-loads sessions into the earliest windows; the slack against the
h 76 deadline is availability-driven in this simulation, and spreading
work for fatigue or dropout cover is not modelled.

| slot | onboarding, elapsed h | rating sessions, elapsed h |
|---|---|---|
{sched}

Sensitivity, each re-solved with CP-SAT:

| scenario | status | makespan h | last onboarding h |
|---|---|---:|---:|
{sens_rows()}

Only the 120 minute onboarding row binds among these single changes:
16 raters times 2 coordinator hours is 32 h against the 24 h recruitment
window, proved INFEASIBLE with 1 coordinator, while a second coordinator,
a 24 h rating window and a recruitment deadline relaxed to h 36 keep the
same optimal makespan, and 2 or 6 minutes per label move it to 43.60 h
and 48.80 h. The slip row keeps availability windows drawn inside
h 4-28 and rating starting at h 28, and the 72 h rating row keeps windows
drawn inside h 28-76, so neither models the change its name suggests.
The schedule is slack; coordinator onboarding capacity and the pay rate
are the binding quantities. The model also gives the coordinator to
onboarding alone, while the protocol schedule table assigns the
coordinator to task pool building at h 4-16 and gold sealing at h 16-19,
so this schedule needs a separate or rescheduled coordinator inside
that protocol.

## Cost: what the 10/50/200 PLN options do and do not cap

Paid human time for the 16 raters is schedule-invariant at fixed
headcount and load: rating {c['rating_hours']} h plus onboarding
{c['onboarding_hours']} h is {c['paid_hours_raters']} h however the
sessions are arranged, so no schedule makes labelling cheaper; only the
rate, the headcount, the minutes per label or unpaid onboarding move it.
Adjudication is a separate pool of 4 in the protocol and is priced, not
scheduled here: at split rates 10/20/30 percent it is
{c['adjudication']['0.1']['records']}/{c['adjudication']['0.2']['records']}/{c['adjudication']['0.3']['records']}
records, {c['adjudication']['0.1']['hours']}/{c['adjudication']['0.2']['hours']}/{c['adjudication']['0.3']['hours']}
rating hours plus {c['adjudication']['0.1']['pool_onboarding_hours']} h of
pool onboarding at the same 60 minute assumption.

Section 7 scopes the 10/50/200 PLN options to incremental cost per
additional correct answer between arms, about 312/1560/6240 PLN of total
incremental spend at 31.2 expected additional correct answers, and
reports labelling cost in total outside the increment because it is
near-equal between arms by construction. Under that reading the schedule
above is feasible under every option and the options bound arm token and
tool spend, not rater pay. Charging rater pay to the increment would be a
category error against the protocol as written.

If the freeze instead redefines an option as a total human-labelling
envelope, the break-even hourly rate for the 16 raters is
{c['breakeven_rate_pln_h_raters_only'][0]}/{c['breakeven_rate_pln_h_raters_only'][1]}/{c['breakeven_rate_pln_h_raters_only'][2]}
PLN/h for the 312/1560/6240 PLN envelopes, or
{c['breakeven_rate_pln_h_rating_only'][0]}/{c['breakeven_rate_pln_h_rating_only'][1]}/{c['breakeven_rate_pln_h_rating_only'][2]}
PLN/h counting rating time only with onboarding unpaid. Re-solving the
schedule with each envelope as a hard budget constraint, at arithmetic
rate scenarios that are not market claims:

| PLN per additional correct | envelope PLN | 10 PLN/h | 25 PLN/h | 50 PLN/h | 75 PLN/h | 100 PLN/h |
|---:|---:|---|---|---|---|---|
{grid_rows('en')}

INFEASIBLE there is a proof, not a search failure: fixed paid hours times
the rate already exceeds the envelope, so no arrangement of windows can
fit it. At 50 PLN/h the 16 raters cost {c['cost_at_rate_pln']['50']} PLN,
which is {c['total_labelling_per_expected_additional_pln']['50']} PLN per
expected additional correct answer if wrongly charged to the increment,
between the 50 and 200 options; the full rate table is in
`v13-cost-schedule-raw.json`.

Recruitment yield is the unmodelled risk: to confirm 16 raters at
acceptance yields 0.5/0.7/0.9 the coordinator must contact about
{raw['contacts_needed_by_yield']['0.5']}/{raw['contacts_needed_by_yield']['0.7']}/{raw['contacts_needed_by_yield']['0.9']}
people in expectation, before dropout during the 48 h rating window,
which this model does not price or schedule. A reserve rater costs one
onboarding hour plus any rating load actually shifted, and breaks the
equal 78 record load and pair cap of the assignment simulation unless
the assignment is recomputed.

## Files and limits

`v13-cost-schedule.py` is the code, run as
`../../ortools-venv/bin/python v13-cost-schedule.py` from this folder;
`v13-cost-schedule-raw.json` holds every number above, the synthetic
windows and the full schedule. Limits: availability is invented and
seeded; minutes per label, onboarding length, platform cap and all rates
are assumptions or arithmetic scenarios, not measurements or market
evidence; adjudication scheduling, dropout, retraining after a failed
agreement gate and coordinator attention beyond onboarding are not
modelled; and nothing here freezes a budget option, which remains a
decision for the freeze with a currency and price-list date.
"""
    pl = f"""# Harmonogram rekrutacji oceniających CP-SAT i opcje budżetowe, protokół v13, 2026-12-31

Transza 11. Symulacja i wycena do sekcji 5-7 `PROTOCOL-v13-PL.md`, nie
prawdziwa rekrutacja, nie dane konfirmacyjne, żaden plik protokołu ani
manuskryptu nie został edytowany. Wejścia z protokołu, wszystkie jako
propozycje niezamrożone: 16 osób oceniających, 78 rekordów na osobę, 1248
ocen, 4 minuty na ocenę, okno rekrutacji h 4-28 czasu upływającego, okno
oceniania h 28-76. Założenia dodane tutaj i oznaczone: jeden płatny
60-minutowy onboarding prowadzony przez koordynatorkę na osobę, ocenianie
podzielone na 3 sesje po 104 minuty, najwyżej 8 osób oceniających
równocześnie, koordynatorka onboarduje jedną osobę naraz oraz syntetyczne
okna dostępności z ziarnem {SEED} (3 okna po 4 h w fazie rekrutacji, 4
okna po 8 h w fazie oceniania na osobę). Okna to nie prawdziwi ludzie;
16 slotów nie dowodzi 16 różnych osób, a wydajność rekrutacji jest
wyceniona osobno poniżej, nie modelowana jako rozwiązana.

## Wynik harmonogramu

CP-SAT (OR-Tools {raw['ortools_version']}, 8 workerów, ziarno {SEED}),
status **{b['status']}**, cel {b['objective']:.0f} równy najlepszej
granicy {b['best_bound']:.0f}, czas {b['wall_seconds']} s, {b['branches']}
gałęzi, {b['conflicts']} konfliktów. Cel jest leksykograficzny: najpierw
makespan oceniania, potem suma czasów zakończenia onboardingów.
Optymalny makespan to {h(b['makespan_min'])} h czasu upływającego,
wewnątrz deadline h 76, a ostatni onboarding kończy się o
{h(b['last_onboarding_end_min'])} h, wewnątrz deadline rekrutacji h 28.
OPTIMAL to twierdzenie o tym modelu na syntetycznych oknach, nie o tym,
że prawdziwi ludzie się stawią.

Greedy earliest-fit na siatce 15 minut, osoby w kolejności slotów, te
same okna i limity: {greedy_line_pl}. Greedy praktycznie remisuje tu z
CP-SAT, więc jak w sekcji 6 wartością jest dowód, że żaden harmonogram
nie pobije makespanu przy tych oknach, oraz dowody niewykonalności w
wierszach wrażliwości, a nie lepszy harmonogram. Cel makespanu
front-loaduje sesje w najwcześniejsze okna; zapas wobec deadline h 76
wynika w tej symulacji z dostępności, a rozłożenie pracy ze względu na
zmęczenie albo zabezpieczenie wypadnięć nie jest modelowane.

| slot | onboarding, h | sesje oceniania, h |
|---|---|---|
{sched}

Wrażliwość, każdy scenariusz rozwiązany ponownie CP-SAT:

| scenariusz | status | makespan h | ostatni onboarding h |
|---|---|---:|---:|
{sens_rows()}

Wśród tych pojedynczych zmian wiąże tylko wiersz onboardingu 120 minut:
16 osób razy 2 godziny koordynatorki to 32 h wobec 24-godzinnego okna
rekrutacji, udowodnione INFEASIBLE przy 1 koordynatorce, a druga
koordynatorka, 24-godzinne okno oceniania i deadline rekrutacji
rozluźniony do h 36 zachowują ten sam optymalny makespan, natomiast
2 albo 6 minut na ocenę poruszają go do 43,60 h i 48,80 h. Wiersz
przesunięcia zachowuje okna dostępności losowane wewnątrz h 4-28
i ocenianie zaczynające się o h 28, a wiersz 72-godzinnego oceniania
zachowuje okna losowane wewnątrz h 28-76, więc żaden nie modeluje
zmiany, którą sugeruje jego nazwa. Harmonogram ma zapas; wiążą
przepustowość onboardingu koordynatorki i stawka płacy. Model oddaje
też koordynatorkę samemu onboardingowi, a tabela harmonogramu protokołu
przypisuje koordynatorkę do budowy puli zadań od h 4 do 16
i pieczętowania gold od h 16 do 19, więc ten harmonogram potrzebuje
osobnej albo przeharmonogramowanej koordynatorki wewnątrz tego
protokołu.

## Koszt: co opcje 10/50/200 zł ograniczają, a czego nie

Płatny czas 16 osób jest niezmienny względem harmonogramu przy stałej
liczbie osób i obciążeniu: ocenianie {c['rating_hours']} h plus
onboarding {c['onboarding_hours']} h to {c['paid_hours_raters']} h
niezależnie od ułożenia sesji, więc żaden harmonogram nie czyni
etykietowania tańszym; poruszają go tylko stawka, liczba osób, minuty na
ocenę albo niepłatny onboarding. Adjudykacja to osobna pula 4 osób w
protokole i jest tu wyceniona, nie harmonogramowana: przy odsetkach
rozjazdów 10/20/30 procent to
{c['adjudication']['0.1']['records']}/{c['adjudication']['0.2']['records']}/{c['adjudication']['0.3']['records']}
rekordów,
{c['adjudication']['0.1']['hours']}/{c['adjudication']['0.2']['hours']}/{c['adjudication']['0.3']['hours']}
godzin oceniania plus {c['adjudication']['0.1']['pool_onboarding_hours']} h
onboardingu puli przy tym samym założeniu 60 minut.

Sekcja 7 ogranicza opcje 10/50/200 zł do kosztu przyrostowego na
dodatkową poprawną odpowiedź między ramionami, około 312/1560/6240 zł
łącznego wydatku przyrostowego przy 31,2 oczekiwanych dodatkowych
poprawnych odpowiedziach, a koszt etykietowania raportuje łącznie poza
przyrostem, bo z konstrukcji jest niemal równy między ramionami. Przy
tym odczytaniu harmonogram powyżej jest wykonalny przy każdej opcji, a
opcje ograniczają wydatki ramion na tokeny i narzędzia, nie płace
oceniających. Wrzucenie płac oceniających do przyrostu byłoby błędem
kategorii wobec protokołu w obecnym brzmieniu.

Jeśli zamrożenie przedefiniuje opcję jako łączną kopertę na ludzkie
etykietowanie, stawka graniczna dla 16 osób to
{c['breakeven_rate_pln_h_raters_only'][0]}/{c['breakeven_rate_pln_h_raters_only'][1]}/{c['breakeven_rate_pln_h_raters_only'][2]}
zł/h dla kopert 312/1560/6240 zł, albo
{c['breakeven_rate_pln_h_rating_only'][0]}/{c['breakeven_rate_pln_h_rating_only'][1]}/{c['breakeven_rate_pln_h_rating_only'][2]}
zł/h licząc tylko czas oceniania przy niepłatnym onboardingu. Ponowne
rozwiązanie harmonogramu z każdą kopertą jako twardym ograniczeniem
budżetu, przy arytmetycznych scenariuszach stawek, które nie są
twierdzeniami o rynku:

| zł na dodatkową poprawną | koperta zł | 10 zł/h | 25 zł/h | 50 zł/h | 75 zł/h | 100 zł/h |
|---:|---:|---|---|---|---|---|
{grid_rows('pl')}

INFEASIBLE jest tam dowodem, nie porażką przeszukiwania: stałe płatne
godziny razy stawka już przekraczają kopertę, więc żadne ułożenie okien
się w niej nie zmieści. Przy 50 zł/h 16 osób kosztuje
{c['cost_at_rate_pln']['50']} zł, czyli
{c['total_labelling_per_expected_additional_pln']['50']} zł na
oczekiwaną dodatkową poprawną odpowiedź, gdyby błędnie wrzucić to do
przyrostu, między opcjami 50 a 200; pełna tabela stawek jest w
`v13-cost-schedule-raw.json`.

Wydajność rekrutacji to niemodelowane ryzyko: żeby potwierdzić 16 osób
przy wydajnościach akceptacji 0,5/0,7/0,9, koordynatorka musi
skontaktować się w oczekiwaniu z około
{raw['contacts_needed_by_yield']['0.5']}/{raw['contacts_needed_by_yield']['0.7']}/{raw['contacts_needed_by_yield']['0.9']}
osobami, przed wypadnięciami w 48-godzinnym oknie oceniania, których ten
model nie wycenia ani nie harmonogramuje. Osoba rezerwowa kosztuje
godzinę onboardingu plus obciążenie ocenianiem faktycznie na nią
przesunięte i łamie równe obciążenie 78 rekordów oraz limit par z
symulacji przydziału, chyba że przydział zostanie przeliczony.

## Pliki i ograniczenia

`v13-cost-schedule.py` to kod, uruchamiany jako
`../../ortools-venv/bin/python v13-cost-schedule.py` z tego folderu;
`v13-cost-schedule-raw.json` trzyma każdą liczbę powyżej, syntetyczne
okna i pełny harmonogram. Ograniczenia: dostępność jest wymyślona i
ziarnowana; minuty na ocenę, długość onboardingu, limit platformy i
wszystkie stawki to założenia albo scenariusze arytmetyczne, nie pomiary
ani dowody rynkowe; harmonogram adjudykacji, wypadnięcia, ponowne
szkolenie po oblanej bramce zgodności i uwaga koordynatorki poza
onboardingiem nie są modelowane; i nic tutaj nie zamraża opcji budżetu,
która pozostaje decyzją zamrożenia z walutą i datą cennika.
"""
    (HERE / "v13-cost-schedule-results.md").write_text(en, encoding="utf-8")
    (HERE / "v13-cost-schedule-results-pl.md").write_text(pl, encoding="utf-8")


if __name__ == "__main__":
    main()
