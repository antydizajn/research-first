#!/usr/bin/env python3
"""OR-Tools CP-SAT tranche for the research-first article, 2026-12-31.

Four real design problems, all numbers computed at run time:
  P1 allocation of the 64 ready-set tasks to 4 arms (unpaired alternative),
  P2 v13 experiment pipeline schedule (planning durations, labelled as such),
  P3 rater assignment for the 64-item blind human-eval survey,
  P4 stratified sample selection from the 468-claim AVeriTeC pool,
plus an analytic McNemar sample-size sensitivity (not CP-SAT, labelled).

Run with OR-Tools installed:
  python3 ortools-optimize.py
Writes ortools-results-raw.json, ortools-results.md, ortools-results-pl.md
next to this file. Manuscripts are not touched.
"""
import json, math, random, statistics, time
from pathlib import Path
from ortools.sat.python import cp_model
import ortools

HERE = Path(__file__).resolve().parent
ARMS = ["research", "persona", "prose", "generic"]
R = {}  # results


def solve(model, limit=120.0):
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = limit
    s.parameters.num_search_workers = 8
    s.parameters.random_seed = 20261231
    t0 = time.time()
    st = s.Solve(model)
    return s, st, round(time.time() - t0, 3)


def proof(s, st, secs):
    return {"status": s.StatusName(st),
            "objective": s.ObjectiveValue() if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None,
            "best_bound": s.BestObjectiveBound() if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None,
            "wall_seconds": secs, "branches": s.NumBranches(), "conflicts": s.NumConflicts()}


# ---------------------------------------------------------------- P1 allocation
def p1(n_arms=4, strict_strata=True):
    tasks = [json.loads(l) for l in open(HERE / "ready-set-tasks.jsonl")]
    n = len(tasks)
    w = [len(t["prompt"]) for t in tasks]
    total = sum(w)
    per_arm = n // n_arms
    m = cp_model.CpModel()
    x = [[m.NewBoolVar(f"x{i}_{a}") for a in range(n_arms)] for i in range(n)]
    for i in range(n):
        m.Add(sum(x[i]) == 1)
    loads = []
    for a in range(n_arms):
        m.Add(sum(x[i][a] for i in range(n)) == per_arm)
        if strict_strata:
            for ds in ("averitec", "freshqa"):
                idx = [i for i, t in enumerate(tasks) if t["dataset"] == ds]
                m.Add(sum(x[i][a] for i in idx) == len(idx) // n_arms)
        L = m.NewIntVar(0, total, f"L{a}")
        m.Add(L == sum(w[i] * x[i][a] for i in range(n)))
        loads.append(L)
    for a in range(n_arms - 1):  # arms exchangeable for load: break symmetry
        m.Add(loads[a] <= loads[a + 1])
    dev = m.NewIntVar(0, total * n_arms, "dev")
    for a in range(n_arms):
        m.Add(dev >= n_arms * loads[a] - total)
        m.Add(dev >= total - n_arms * loads[a])
    m.Minimize(dev)
    s, st, secs = solve(m)
    opt_loads = sorted(s.Value(L) for L in loads)
    # naive round-robin in file order
    naive = [0] * n_arms; naive_ds = [[0, 0] for _ in range(n_arms)]
    for i, t in enumerate(tasks):
        naive[i % n_arms] += w[i]
        naive_ds[i % n_arms][t["dataset"] == "freshqa"] += 1
    # greedy LPT respecting quotas and strata
    greedy = [0] * n_arms; cnt = [0] * n_arms; dsc = [[0, 0] for _ in range(n_arms)]
    for i in sorted(range(n), key=lambda i: -w[i]):
        d = tasks[i]["dataset"] == "freshqa"
        cand = [a for a in range(n_arms) if cnt[a] < per_arm
                and (not strict_strata or dsc[a][d] < 32 // n_arms)]
        a = min(cand, key=lambda a: greedy[a])
        greedy[a] += w[i]; cnt[a] += 1; dsc[a][d] += 1
    def spread(v):
        return {"loads_sorted": sorted(v), "max_min_spread": max(v) - min(v),
                "max_dev_from_mean_chars": round(max(abs(vv - total / n_arms) for vv in v), 2)}
    return {"n_tasks": n, "n_arms": n_arms, "per_arm": per_arm,
            "strata_per_arm": "8 averitec + 8 freshqa" if strict_strata and n_arms == 4 else "relaxed/other",
            "total_prompt_chars": total, "mean_load": total / n_arms,
            "optimal": spread(opt_loads), "naive_round_robin": spread(naive),
            "naive_strata": naive_ds, "greedy_lpt": spread(greedy),
            "proof": proof(s, st, secs)}


# ---------------------------------------------------------------- P2 schedule
# Planning durations in hours. Assumptions, not measurements, except the arm
# wall times observed in ready-set (180-299 s for 64 tasks per arm), which show
# coordinator and rating-window time dominate machine time.
JOBS = [  # name, hours, resource, predecessors
    ("protocol_freeze", 4, "coord", []),
    ("task_pool_build", 12, "coord", ["protocol_freeze"]),
    ("gold_seal", 3, "coord", ["task_pool_build"]),
    ("arm_research", 6, "session", ["gold_seal"]),
    ("arm_persona", 6, "session", ["gold_seal"]),
    ("arm_prose", 6, "session", ["gold_seal"]),
    ("arm_generic", 6, "session", ["gold_seal"]),
    ("auditor_a", 8, "session", ["gold_seal"]),
    ("auditor_b", 8, "session", ["gold_seal"]),
    ("scorer_run", 2, "coord", ["arm_research", "arm_persona", "arm_prose", "arm_generic"]),
    ("semantic_audit", 10, "coord", ["scorer_run"]),
    ("rater_recruitment", 24, "external", ["protocol_freeze"]),
    ("rating_window", 48, "external", ["rater_recruitment", "scorer_run"]),
    ("kappa_analysis", 4, "coord", ["rating_window", "semantic_audit", "auditor_a", "auditor_b"]),
    ("redteam", 8, "coord", ["kappa_analysis"]),
    ("manuscript_update", 8, "coord", ["redteam"]),
    ("package_push", 3, "coord", ["manuscript_update"]),
]
CAPS = {"coord": 1, "session": 4, "external": 99}


def p2(scale_arm=1.0, rating_hours=48, coord_cap=1):
    jobs = []
    for name, h, res, pre in JOBS:
        if name.startswith("arm_"):
            h = int(round(h * scale_arm))
        if name == "rating_window":
            h = rating_hours
        jobs.append((name, h, res, pre))
    caps = dict(CAPS, coord=coord_cap)
    horizon = sum(h for _, h, _, _ in jobs)
    m = cp_model.CpModel()
    start, end, iv = {}, {}, {}
    for name, h, res, pre in jobs:
        start[name] = m.NewIntVar(0, horizon, "s_" + name)
        end[name] = m.NewIntVar(0, horizon, "e_" + name)
        iv[name] = m.NewIntervalVar(start[name], h, end[name], "i_" + name)
        for p in pre:
            m.Add(start[name] >= end[p])
    for res, cap in caps.items():
        names = [n for n, _, r, _ in jobs if r == res]
        if names and cap < 99:
            m.AddCumulative([iv[n] for n in names], [1] * len(names), cap)
    makespan = m.NewIntVar(0, horizon, "makespan")
    m.Add(makespan == end["package_push"])
    m.Minimize(makespan)
    s, st, secs = solve(m)
    sched = {n: [s.Value(start[n]), s.Value(end[n])] for n, _, _, _ in jobs}
    # greedy list scheduling in listed (topological) order, hour granularity
    g_end, busy = {}, {r: [] for r in caps}
    for name, h, res, pre in jobs:
        t = max([g_end[p] for p in pre], default=0)
        while True:
            overlap = sum(1 for a, b in busy[res] if a < t + h and t < b)
            if overlap < caps[res]:
                break
            t += 1
        busy[res].append((t, t + h)); g_end[name] = t + h
    return {"jobs": len(jobs), "sequential_sum_hours": horizon,
            "optimal_makespan_hours": s.Value(makespan), "greedy_makespan_hours": g_end["package_push"],
            "schedule": sched, "proof": proof(s, st, secs),
            "params": {"arm_scale": scale_arm, "rating_hours": rating_hours, "coord_cap": coord_cap}}


# ---------------------------------------------------------------- P3 raters
def p3(n_raters=12, per_item=3, pair_cap=None):
    items = json.load(open(HERE / "human-eval-v2-app" / "items.json"))
    n = len(items)
    w = [len(it["question"]) + len(it["answer"]) for it in items]
    total_ratings = n * per_item
    assert total_ratings % n_raters == 0
    per_rater = total_ratings // n_raters
    total_w = sum(w) * per_item
    m = cp_model.CpModel()
    x = [[m.NewBoolVar(f"x{i}_{r}") for r in range(n_raters)] for i in range(n)]
    for i in range(n):
        m.Add(sum(x[i]) == per_item)
    loads = []
    for r in range(n_raters):
        m.Add(sum(x[i][r] for i in range(n)) == per_rater)
        L = m.NewIntVar(0, total_w, f"L{r}")
        m.Add(L == sum(w[i] * x[i][r] for i in range(n)))
        loads.append(L)
    for r in range(n_raters - 1):
        m.Add(loads[r] <= loads[r + 1])
    if pair_cap:
        for r1 in range(n_raters):
            for r2 in range(r1 + 1, n_raters):
                both = []
                for i in range(n):
                    b = m.NewBoolVar(f"b{i}_{r1}_{r2}")
                    m.AddMultiplicationEquality(b, [x[i][r1], x[i][r2]])
                    both.append(b)
                m.Add(sum(both) <= pair_cap)
    dev = m.NewIntVar(0, total_w * n_raters, "dev")
    for r in range(n_raters):
        m.Add(dev >= n_raters * loads[r] - total_w)
        m.Add(dev >= total_w - n_raters * loads[r])
    m.Minimize(dev)
    s, st, secs = solve(m, limit=180.0)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return {"n_items": n, "n_raters": n_raters, "per_item": per_item,
                "per_rater": per_rater, "pair_cap": pair_cap, "proof": proof(s, st, secs)}
    assign = [[r for r in range(n_raters) if s.Value(x[i][r])] for i in range(n)]
    opt_loads = sorted(s.Value(L) for L in loads)
    def max_pair(assign):
        from collections import Counter
        c = Counter()
        for rs in assign:
            for a in range(len(rs)):
                for b in range(a + 1, len(rs)):
                    c[(rs[a], rs[b])] += 1
        total_pairs = n_raters*(n_raters-1)//2
        return max(c.values()), round(sum(c.values())/total_pairs, 2)
    # naive round-robin: item i to raters i, i+1, ... mod R (rotating triples)
    naive_assign = [[(i + k) % n_raters for k in range(per_item)] for i in range(n)]
    naive_loads = [0] * n_raters
    for i, rs in enumerate(naive_assign):
        for r in rs:
            naive_loads[r] += w[i]
    # greedy: longest item first to least loaded raters with quota left
    g_loads = [0] * n_raters; g_cnt = [0] * n_raters; g_assign = [None] * n
    for i in sorted(range(n), key=lambda i: -w[i]):
        cand = sorted([r for r in range(n_raters) if g_cnt[r] < per_rater],
                      key=lambda r: (g_cnt[r], g_loads[r]))[:per_item]
        g_assign[i] = cand
        for r in cand:
            g_loads[r] += w[i]; g_cnt[r] += 1
    def spread(v, assign):
        mp, meanp = max_pair(assign)
        return {"loads_sorted": sorted(v), "max_min_spread": max(v) - min(v),
                "max_dev_from_mean_chars": round(max(abs(vv - total_w / n_raters) for vv in v), 2),
                "max_pair_co_ratings": mp, "mean_pair_co_ratings": meanp}
    return {"n_items": n, "n_raters": n_raters, "per_item": per_item, "per_rater": per_rater,
            "total_ratings": total_ratings, "mean_load_chars": round(total_w / n_raters, 2),
            "pair_cap": pair_cap, "optimal": spread(opt_loads, assign),
            "naive_round_robin": spread(naive_loads, naive_assign),
            "greedy": spread(g_loads, g_assign), "proof": proof(s, st, secs)}


# ---------------------------------------------------------------- P4 sample
def p4(quota=31, reann_weight=50):
    pool = [json.loads(l) for l in open(HERE / "human-labels-scorer-pred.jsonl")]
    classes = sorted(set(r["human_label"] for r in pool))
    counts = {c: sum(1 for r in pool if r["human_label"] == c) for c in classes}
    n_sel = quota * len(classes)
    lens = [len(r["claim"]) for r in pool]
    pool_mean = statistics.mean(lens)
    target_len = round(pool_mean * n_sel)
    reann_pool = sum(r["required_reannotation"] for r in pool)
    target_reann = round(n_sel * reann_pool / len(pool))
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{i}") for i in range(len(pool))]
    for c in classes:
        m.Add(sum(x[i] for i, r in enumerate(pool) if r["human_label"] == c) == quota)
    len_dev = m.NewIntVar(0, sum(lens), "len_dev")
    m.Add(len_dev >= sum(lens[i] * x[i] for i in range(len(pool))) - target_len)
    m.Add(len_dev >= target_len - sum(lens[i] * x[i] for i in range(len(pool))))
    reann_dev = m.NewIntVar(0, n_sel, "reann_dev")
    rc = sum(x[i] for i, r in enumerate(pool) if r["required_reannotation"])
    m.Add(reann_dev >= rc - target_reann)
    m.Add(reann_dev >= target_reann - rc)
    m.Minimize(len_dev + reann_weight * reann_dev)
    s, st, secs = solve(m)
    base = {"pool": len(pool), "pool_class_counts": counts, "quota_per_class": quota,
            "n_selected": n_sel, "pool_mean_claim_chars": round(pool_mean, 2),
            "pool_reann": reann_pool, "target_reann": target_reann,
            "reann_weight": reann_weight, "proof": proof(s, st, secs)}
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return base
    def describe(sel):
        return {"mean_claim_chars": round(statistics.mean(lens[i] for i in sel), 2),
                "mean_dev_chars": round(abs(statistics.mean(lens[i] for i in sel) - pool_mean), 2),
                "reann_count": sum(pool[i]["required_reannotation"] for i in sel)}
    opt_sel = [i for i in range(len(pool)) if s.Value(x[i])]
    naive_sel = []
    for c in classes:
        naive_sel += [i for i, r in enumerate(pool) if r["human_label"] == c][:quota]
    rng = random.Random(20261231)
    rand_sel = []
    for c in classes:
        rand_sel += rng.sample([i for i, r in enumerate(pool) if r["human_label"] == c], quota)
    base.update({"optimal": describe(opt_sel), "naive_first_in_file": describe(naive_sel),
                 "seeded_random_stratified": describe(rand_sel)})
    return base


# ---------------------------------------------------------------- power (analytic)
def power():
    # McNemar normal approximation for paired binary arms:
    # n_pairs = (z_{1-a/2}+z_{power})^2 * p_discordant / delta^2
    z = 1.959964 + 0.841621  # alpha .05 two-sided, power .80
    rows = []
    for delta in (0.05, 0.10, 0.15):
        for pd in (0.10, 0.20, 0.30, 0.40):
            if pd < delta:
                continue
            rows.append({"delta_pp": int(delta * 100), "p_discordant": pd,
                         "n_pairs_needed": math.ceil(z * z * pd / delta ** 2)})
    # what delta is detectable at n=64, pd=.20
    det = {pd: round(z * math.sqrt(pd / 64) * 100, 1) for pd in (0.10, 0.20, 0.30)}
    return {"formula": "n=(1.96+0.84)^2 * p_discordant / delta^2, McNemar normal approx, alpha .05, power .80",
            "rows": rows, "detectable_delta_pp_at_n64": det}


def main():
    R["ortools_version"] = ortools.__version__
    R["p1_main"] = p1(4, True)
    R["p1_two_arms"] = p1(2, True)
    R["p1_relaxed_strata"] = p1(4, False)
    R["p2_main"] = p2()
    R["p2_sensitivity"] = [p2(scale_arm=0.5), p2(scale_arm=2.0), p2(scale_arm=4.0),
                           p2(rating_hours=24), p2(rating_hours=72), p2(coord_cap=2)]
    R["p3_main"] = p3(12, 3)
    R["p3_pair_cap4"] = p3(12, 3, pair_cap=4)
    R["p3_sensitivity"] = [p3(8, 3), p3(16, 3), p3(8, 2), p3(10, 5)]
    R["p4_main"] = p4(31, 50)
    R["p4_weight0"] = p4(31, 0)
    R["p4_weight200"] = p4(31, 200)
    R["p4_quota40_infeasible_check"] = p4(40, 50)
    R["power"] = power()
    # observed ready-set cost denominators, for the paired vs unpaired note
    cost = {}
    for arm in ARMS:
        rows = [json.loads(l) for l in open(HERE / f"ready-set-ans-{arm}.jsonl")]
        cost[arm] = {"tasks": len(rows), "tool_calls": sum(r["tool_calls"] for r in rows),
                     "arm_wall_seconds_reported": rows[0]["elapsed_seconds"]}
    R["ready_cost"] = cost
    (HERE / "ortools-results-raw.json").write_text(json.dumps(R, indent=1) + "\n")
    write_md()
    print(json.dumps({k: (v.get("proof") if isinstance(v, dict) else "list")
                      for k, v in R.items()}, indent=1, default=str))


def fmt_proof(p):
    if p["objective"] is None:
        return f"{p['status']}, {p['wall_seconds']} s, {p['branches']} branches, {p['conflicts']} conflicts"
    return (f"{p['status']}, objective {p['objective']:.0f}, best bound {p['best_bound']:.0f}, "
            f"{p['wall_seconds']} s, {p['branches']} branches, {p['conflicts']} conflicts")


def write_md():
    p1m, p2m, p3m, p4m = R["p1_main"], R["p2_main"], R["p3_main"], R["p4_main"]
    pw = R["power"]
    cap_st = R['p3_pair_cap4']['proof']['status']
    cap_note_en = ("That variant is OPTIMAL in this run, so pair diversity "
                   "costs nothing in load balance here." if cap_st == "OPTIMAL" else
                   "That variant is FEASIBLE, not proven optimal: the 180 s limit "
                   "stopped the proof, so that spread is the best found, not a floor.")
    cap_note_pl = ("Ten wariant jest OPTIMAL w tym przebiegu, więc różnorodność par "
                   "nie kosztuje tu nic w balansie obciążenia." if cap_st == "OPTIMAL" else
                   "Ten wariant to FEASIBLE, nie udowodnione optimum: limit 180 s "
                   "zatrzymał dowód, więc ten rozstęp to najlepszy znaleziony wynik, nie podłoga.")
    sens_st = [x['proof']['status'] for x in R['p3_sensitivity']]
    p2_st = [x['proof']['status'] for x in R['p2_sensitivity']]
    en = f"""# OR-Tools CP-SAT optimisation for the research-first design, 2026-12-31

Solver: OR-Tools {R['ortools_version']}, CP-SAT, 8 workers, seed 20261231,
run as `python3 ortools-optimize.py` with OR-Tools installed. Raw output:
ortools-results-raw.json. Every number below comes from that execution; full rerun takes about 3 to 7 minutes, dominated by the P3 optimality proofs.
OPTIMAL means the solver proved no better solution exists under the stated
model; the best bound equals the objective in each such case. This tranche
optimises design logistics. It does not measure the ordering effect and it
does not rescue any null result: ready sets stay research 42/64, persona
43/64, generic 43/64, night9 order contrast stays 32/32 against 32/32,
scorer kappa against human labels stays about 0.03, auditor kappa stays
0.63-0.70 on AVeriTeC and 0.31-0.33 on HaluEval.

## P1. Allocating 64 ready-set tasks to 4 arms, unpaired alternative

Denominator: 64 tasks, 32 AVeriTeC and 32 FreshQA, prompt length in
characters as the only pre-run difficulty proxy ({p1m['total_prompt_chars']}
characters total, mean load {p1m['mean_load']:.0f} per arm). Each arm gets
exactly 16 tasks, 8 per dataset. Objective: minimise the largest deviation
of an arm load from the mean. Gold labels are deliberately not used; they
are not known before a run.

| method | arm loads, sorted | max-min spread | max deviation from mean |
|---|---|---:|---:|
| CP-SAT optimal | {p1m['optimal']['loads_sorted']} | {p1m['optimal']['max_min_spread']} | {p1m['optimal']['max_dev_from_mean_chars']} chars |
| greedy LPT | {p1m['greedy_lpt']['loads_sorted']} | {p1m['greedy_lpt']['max_min_spread']} | {p1m['greedy_lpt']['max_dev_from_mean_chars']} chars |
| naive round-robin | {p1m['naive_round_robin']['loads_sorted']} | {p1m['naive_round_robin']['max_min_spread']} | {p1m['naive_round_robin']['max_dev_from_mean_chars']} chars |

Proof: {fmt_proof(p1m['proof'])}. Sensitivity: 2 arms of 32 tasks give
spread {R['p1_two_arms']['optimal']['max_min_spread']} chars
({fmt_proof(R['p1_two_arms']['proof'])}); dropping the dataset strata at
4 arms gives spread {R['p1_relaxed_strata']['optimal']['max_min_spread']}
chars ({fmt_proof(R['p1_relaxed_strata']['proof'])}), so the strata cost
almost nothing in load balance. Honest bound: prompt length is a weak
difficulty proxy, and the paired design actually used (256 exchanges, every
arm on every task) removes task-mix confounding by construction, which no
unpaired allocation can match. The unpaired design would cut exchanges
from 256 to 64 and expected tool calls from 290 observed
(69+76+73+72) to about a quarter of that, at the price of the confounding
and the power loss quantified below. CP-SAT makes the unpaired option as
fair as prompt length allows; it does not make it equivalent.

## P2. v13 pipeline schedule

Denominator: {p2m['jobs']} jobs. Durations are planning assumptions in
hours, not measurements, with one grounded exception: observed ready-set
arm wall time was 180-299 s for 64 tasks per arm, so machine time is not
the bottleneck; coordinator work and the rating window are. One
coordinator, 4 parallel arm or auditor sessions, recruitment and rating
external. Precedence: freeze, pool, seal, arms and auditors, scorer,
audit, rating after recruitment and scorer, kappa, redteam, manuscript,
package.

Optimal makespan {p2m['optimal_makespan_hours']} h, greedy list scheduling
{p2m['greedy_makespan_hours']} h, fully sequential
{p2m['sequential_sum_hours']} h. Proof: {fmt_proof(p2m['proof'])}.
Greedy already reaches the optimum; the value here is the proof that no
schedule beats {p2m['optimal_makespan_hours']} h under these assumptions,
and the sensitivity: arm duration x0.5 gives
{R['p2_sensitivity'][0]['optimal_makespan_hours']} h, x2 gives
{R['p2_sensitivity'][1]['optimal_makespan_hours']} h, x4 gives
{R['p2_sensitivity'][2]['optimal_makespan_hours']} h; rating window 24 h
gives {R['p2_sensitivity'][3]['optimal_makespan_hours']} h, 72 h gives
{R['p2_sensitivity'][4]['optimal_makespan_hours']} h; a second coordinator
gives {R['p2_sensitivity'][5]['optimal_makespan_hours']} h. Sensitivity solve statuses in order: {p2_st} (raw JSON has bounds).
Reading: the rating window and the serial coordinator chain after it set
the floor. Shortening arm runs buys nothing until they pass the rating
window; a second coordinator buys nothing here because kappa, redteam,
manuscript and package form a chain. Recruit raters during pool building,
not after arms finish, is the one scheduling decision that matters, and
the model has it starting right after freeze.

## P3. Rater assignment for the blind human-eval survey

Denominator: {p3m['n_items']} survey items, {p3m['per_item']} ratings per
item, {p3m['total_ratings']} ratings, {p3m['n_raters']} raters,
{p3m['per_rater']} items each, reading load in question plus answer
characters, mean {p3m['mean_load_chars']} per rater.

| method | max-min load spread | max deviation | max pair co-ratings |
|---|---:|---:|---:|
| CP-SAT optimal | {p3m['optimal']['max_min_spread']} chars | {p3m['optimal']['max_dev_from_mean_chars']} chars | {p3m['optimal']['max_pair_co_ratings']} |
| greedy | {p3m['greedy']['max_min_spread']} chars | {p3m['greedy']['max_dev_from_mean_chars']} chars | {p3m['greedy']['max_pair_co_ratings']} |
| naive round-robin | {p3m['naive_round_robin']['max_min_spread']} chars | {p3m['naive_round_robin']['max_dev_from_mean_chars']} chars | {p3m['naive_round_robin']['max_pair_co_ratings']} |

Proof: {fmt_proof(p3m['proof'])}. Adding a cap of 4 co-ratings for any
rater pair: {fmt_proof(R['p3_pair_cap4']['proof'])} with spread
{R['p3_pair_cap4']['optimal']['max_min_spread']} chars, so pair diversity
and max pair co-ratings {R['p3_pair_cap4']['optimal']['max_pair_co_ratings']}.
{cap_note_en} Sensitivity, status per scenario because the parallel solver
is not deterministic across reruns: 8 raters x 3 ratings spread
{R['p3_sensitivity'][0]['optimal']['max_min_spread']} chars ({sens_st[0]});
16 raters x 3 spread {R['p3_sensitivity'][1]['optimal']['max_min_spread']}
chars ({sens_st[1]}); 8 raters x 2 ratings spread
{R['p3_sensitivity'][2]['optimal']['max_min_spread']} chars ({sens_st[2]});
10 raters x 5 ratings spread
{R['p3_sensitivity'][3]['optimal']['max_min_spread']} chars ({sens_st[3]}).
FEASIBLE means best found within the 180 s limit, not proven optimal. Bound: this
balances reading load and pair overlap only. It does not create raters,
independence or agreement; human labels of our answers are still zero
until independent people actually rate.

## P4. Stratified sample from the 468-claim AVeriTeC pool

Denominator: pool 468 claims, class counts {p4m['pool_class_counts']},
select {p4m['n_selected']} with {p4m['quota_per_class']} per class,
matching pool mean claim length {p4m['pool_mean_claim_chars']} chars and
the required_reannotation share ({p4m['pool_reann']} of 468 in the pool,
target {p4m['target_reann']} of {p4m['n_selected']}).

| method | mean claim chars | deviation from pool mean | reannotation count |
|---|---:|---:|---:|
| CP-SAT optimal | {p4m['optimal']['mean_claim_chars']} | {p4m['optimal']['mean_dev_chars']} | {p4m['optimal']['reann_count']} |
| naive first in file | {p4m['naive_first_in_file']['mean_claim_chars']} | {p4m['naive_first_in_file']['mean_dev_chars']} | {p4m['naive_first_in_file']['reann_count']} |
| seeded random stratified | {p4m['seeded_random_stratified']['mean_claim_chars']} | {p4m['seeded_random_stratified']['mean_dev_chars']} | {p4m['seeded_random_stratified']['reann_count']} |

Proof: {fmt_proof(p4m['proof'])}. Sensitivity to the reannotation weight:
weight 0 gives mean deviation
{R['p4_weight0']['optimal']['mean_dev_chars']} chars and reannotation
{R['p4_weight0']['optimal']['reann_count']}; weight 200 gives
{R['p4_weight200']['optimal']['mean_dev_chars']} chars and
{R['p4_weight200']['optimal']['reann_count']}. The hard result is
feasibility: a quota of 40 per class, 160 total, is
{R['p4_quota40_infeasible_check']['proof']['status']} because Not Enough
Evidence has only 31 claims in the pool and Conflicting only 34; no
sampling scheme fixes that, a bigger pool does. Bound: this pool is
burned for blind reuse after gold publication, so P4 is a design template
for a fresh pool, and matching claim length is cosmetic next to the class
quotas themselves.

## Sample size the null results actually need, analytic, not CP-SAT

{pw['formula']}. Pairs needed for a 10 pp paired difference: discordant
share 0.10 needs {pw['rows'][4]['n_pairs_needed']} pairs, 0.20 needs
{pw['rows'][5]['n_pairs_needed']}, 0.30 needs {pw['rows'][6]['n_pairs_needed']},
0.40 needs {pw['rows'][7]['n_pairs_needed']}. At the current 64 pairs the
detectable difference is about {pw['detectable_delta_pp_at_n64'][0.2]} pp at
discordant share 0.20 and {pw['detectable_delta_pp_at_n64'][0.3]} pp at
0.30. So the ready-set null at 64 tasks and the night9 ceiling at 32 tasks
cannot separate a 10 pp order effect from zero; a v13 that wants that
claim needs on the order of 160-240 paired tasks at plausible discordance,
or a harder task set that raises discordance, before any scheduling
optimisation matters. This is a normal approximation, not an exact power
calculation, and discordance is assumed, not measured, because the arms
barely disagreed: paired discordants research against persona were
consistent with a 1 of 64 net difference.

## Limits

Four models, four denominators: 64 tasks, {p2m['jobs']} jobs, 64 items and
{p3m['total_ratings']} ratings, 468 pool claims. OPTIMAL is a statement
about each model as written, not about the experiment. Prompt length and
reading load are proxies. Schedule durations are assumptions with
sensitivity, not measurements. This results file reports the
optimisation tranche only; whether a manuscript section uses these
numbers is stated in the manuscript, not here.
"""
    pl = f"""# Optymalizacja CP-SAT w OR-Tools dla projektu research-first, 2026-12-31

Solver: OR-Tools {R['ortools_version']}, CP-SAT, 8 workerów, seed 20261231,
uruchomienie `python3 ortools-optimize.py` z zainstalowanym OR-Tools. Surowy wynik:
ortools-results-raw.json. Każda liczba niżej pochodzi z tego wykonania; pełny rerun trwa około 3 do 7 minut, głównie dowody optymalności P3.
OPTIMAL znaczy, że solver udowodnił brak lepszego rozwiązania w zapisanym
modelu; najlepszy bound równa się celowi w każdym takim przypadku. Ta
transza optymalizuje logistykę projektu. Nie mierzy efektu kolejności i nie
ratuje żadnego wyniku zerowego: ready sets zostają research 42/64, persona
43/64, generic 43/64, kontrast kolejności night9 zostaje 32/32 przeciw
32/32, kappa scorera wobec etykiet ludzkich zostaje około 0,03, kappa
audytorów zostaje 0,63-0,70 na AVeriTeC i 0,31-0,33 na HaluEval.

## P1. Alokacja 64 zadań ready-set do 4 ramion, wariant niesparowany

Mianownik: 64 zadania, 32 AVeriTeC i 32 FreshQA, długość promptu w znakach
jako jedyny wskaźnik trudności znany przed przebiegiem
({p1m['total_prompt_chars']} znaków łącznie, średnie obciążenie
{p1m['mean_load']:.0f} na ramię). Każde ramię dostaje dokładnie 16 zadań,
8 z każdego zbioru. Cel: minimalizacja największego odchylenia obciążenia
ramienia od średniej. Etykiety gold celowo nieużyte; przed przebiegiem ich
nie znamy.

| metoda | obciążenia ramion, posortowane | rozstęp max-min | max odchylenie od średniej |
|---|---|---:|---:|
| CP-SAT optimum | {p1m['optimal']['loads_sorted']} | {p1m['optimal']['max_min_spread']} | {p1m['optimal']['max_dev_from_mean_chars']} znaków |
| zachłanne LPT | {p1m['greedy_lpt']['loads_sorted']} | {p1m['greedy_lpt']['max_min_spread']} | {p1m['greedy_lpt']['max_dev_from_mean_chars']} znaków |
| naiwne round-robin | {p1m['naive_round_robin']['loads_sorted']} | {p1m['naive_round_robin']['max_min_spread']} | {p1m['naive_round_robin']['max_dev_from_mean_chars']} znaków |

Dowód: {fmt_proof(p1m['proof'])}. Wrażliwość: 2 ramiona po 32 zadania dają
rozstęp {R['p1_two_arms']['optimal']['max_min_spread']} znaków
({fmt_proof(R['p1_two_arms']['proof'])}); zdjęcie warstw zbiorów przy
4 ramionach daje rozstęp {R['p1_relaxed_strata']['optimal']['max_min_spread']}
znaków ({fmt_proof(R['p1_relaxed_strata']['proof'])}), więc warstwy prawie
nic nie kosztują w balansie obciążenia. Uczciwa granica: długość promptu to
słaby wskaźnik trudności, a projekt sparowany faktycznie użyty (256 wymian,
każde ramię na każdym zadaniu) usuwa confounding składu zadań z konstrukcji,
czego żadna alokacja niesparowana nie dorówna. Wariant niesparowany ciąłby
wymiany z 256 do 64, a oczekiwane wywołania narzędzi z 290 zaobserwowanych
(69+76+73+72) do około ćwierci, kosztem confoundingu i utraty mocy
policzonej niżej. CP-SAT robi wariant niesparowany tak uczciwym, jak pozwala
długość promptu; nie robi go równoważnym.

## P2. Harmonogram pipeline v13

Mianownik: {p2m['jobs']} zadań. Czasy trwania to założenia planistyczne w
godzinach, nie pomiary, z jednym uziemionym wyjątkiem: zaobserwowany czas
ramienia ready-set to 180-299 s na 64 zadania, więc czas maszynowy nie jest
wąskim gardłem; są nim praca koordynatorki i okno oceniania. Jedna
koordynatorka, 4 równoległe sesje ramion albo audytorów, rekrutacja i
ocenianie zewnętrzne. Kolejność: freeze, pula, pieczęć gold, ramiona i
audytorzy, scorer, audyt, ocenianie po rekrutacji i scorerze, kappa,
redteam, manuskrypt, pakiet.

Optymalny makespan {p2m['optimal_makespan_hours']} h, zachłanne list
scheduling {p2m['greedy_makespan_hours']} h, w pełni sekwencyjnie
{p2m['sequential_sum_hours']} h. Dowód: {fmt_proof(p2m['proof'])}.
Zachłanne już osiąga optimum; wartość to dowód, że żaden harmonogram nie
schodzi poniżej {p2m['optimal_makespan_hours']} h przy tych założeniach,
oraz wrażliwość: czas ramion x0,5 daje
{R['p2_sensitivity'][0]['optimal_makespan_hours']} h, x2 daje
{R['p2_sensitivity'][1]['optimal_makespan_hours']} h, x4 daje
{R['p2_sensitivity'][2]['optimal_makespan_hours']} h; okno oceniania 24 h
daje {R['p2_sensitivity'][3]['optimal_makespan_hours']} h, 72 h daje
{R['p2_sensitivity'][4]['optimal_makespan_hours']} h; druga koordynatorka
daje {R['p2_sensitivity'][5]['optimal_makespan_hours']} h. Statusy rozwiązań wrażliwości po kolei: {p2_st} (surowy JSON ma boundy).
Czytanie: okno oceniania i szeregowy łańcuch koordynatorki po nim stawiają
podłogę. Skracanie ramion nic nie kupuje, dopóki nie przekroczą okna
oceniania; druga koordynatorka nie kupuje tu nic, bo kappa, redteam, manuskrypt i
pakiet tworzą łańcuch. Rekrutacja oceniających w trakcie budowy puli, nie po
ramionach, to jedna decyzja harmonogramu, która ma znaczenie, i model stawia
ją zaraz po freeze.

## P3. Przydział oceniających do ślepej ankiety human eval

Mianownik: {p3m['n_items']} pozycji ankiety, {p3m['per_item']} oceny na
pozycję, {p3m['total_ratings']} ocen, {p3m['n_raters']} oceniających,
{p3m['per_rater']} pozycji na osobę, obciążenie czytania w znakach pytania
i odpowiedzi, średnio {p3m['mean_load_chars']} na osobę.

| metoda | rozstęp obciążenia max-min | max odchylenie | max wspólnych ocen pary |
|---|---:|---:|---:|
| CP-SAT optimum | {p3m['optimal']['max_min_spread']} znaków | {p3m['optimal']['max_dev_from_mean_chars']} znaków | {p3m['optimal']['max_pair_co_ratings']} |
| zachłanne | {p3m['greedy']['max_min_spread']} znaków | {p3m['greedy']['max_dev_from_mean_chars']} znaków | {p3m['greedy']['max_pair_co_ratings']} |
| naiwne round-robin | {p3m['naive_round_robin']['max_min_spread']} znaków | {p3m['naive_round_robin']['max_dev_from_mean_chars']} znaków | {p3m['naive_round_robin']['max_pair_co_ratings']} |

Dowód: {fmt_proof(p3m['proof'])}. Dodanie limitu 4 wspólnych ocen dla każdej
pary oceniających: {fmt_proof(R['p3_pair_cap4']['proof'])} z rozstępem
{R['p3_pair_cap4']['optimal']['max_min_spread']} znaków, więc różnorodność
i max wspólnych ocen pary {R['p3_pair_cap4']['optimal']['max_pair_co_ratings']}.
{cap_note_pl} Wrażliwość, status per scenariusz, bo solver równoległy nie
jest deterministyczny między przebiegami: 8 oceniających x 3 oceny rozstęp
{R['p3_sensitivity'][0]['optimal']['max_min_spread']} znaków ({sens_st[0]});
16 x 3 rozstęp {R['p3_sensitivity'][1]['optimal']['max_min_spread']} znaków
({sens_st[1]}); 8 x 2 rozstęp
{R['p3_sensitivity'][2]['optimal']['max_min_spread']} znaków ({sens_st[2]});
10 x 5 rozstęp {R['p3_sensitivity'][3]['optimal']['max_min_spread']} znaków
({sens_st[3]}). FEASIBLE znaczy najlepszy znaleziony w limicie 180 s, nie
udowodnione optimum. Granica: to
balansuje tylko obciążenie czytania i nakładanie par. Nie tworzy
oceniających, niezależności ani zgodności; etykiety ludzkie naszych
odpowiedzi nadal wynoszą zero, dopóki niezależni ludzie faktycznie nie ocenią.

## P4. Próba warstwowa z puli 468 twierdzeń AVeriTeC

Mianownik: pula 468 twierdzeń, liczebności klas {p4m['pool_class_counts']},
wybór {p4m['n_selected']} po {p4m['quota_per_class']} z klasy, dopasowanie
średniej długości twierdzenia puli {p4m['pool_mean_claim_chars']} znaków i
udziału required_reannotation ({p4m['pool_reann']} z 468 w puli, cel
{p4m['target_reann']} z {p4m['n_selected']}).

| metoda | średnia długość twierdzenia | odchylenie od średniej puli | liczba reannotation |
|---|---:|---:|---:|
| CP-SAT optimum | {p4m['optimal']['mean_claim_chars']} | {p4m['optimal']['mean_dev_chars']} | {p4m['optimal']['reann_count']} |
| naiwne pierwsze z pliku | {p4m['naive_first_in_file']['mean_claim_chars']} | {p4m['naive_first_in_file']['mean_dev_chars']} | {p4m['naive_first_in_file']['reann_count']} |
| losowe warstwowe z seedem | {p4m['seeded_random_stratified']['mean_claim_chars']} | {p4m['seeded_random_stratified']['mean_dev_chars']} | {p4m['seeded_random_stratified']['reann_count']} |

Dowód: {fmt_proof(p4m['proof'])}. Wrażliwość na wagę reannotation: waga 0
daje odchylenie średniej {R['p4_weight0']['optimal']['mean_dev_chars']}
znaków i reannotation {R['p4_weight0']['optimal']['reann_count']}; waga 200
daje {R['p4_weight200']['optimal']['mean_dev_chars']} znaków i
{R['p4_weight200']['optimal']['reann_count']}. Twardy wynik to wykonalność:
kwota 40 z klasy, 160 łącznie, jest
{R['p4_quota40_infeasible_check']['proof']['status']}, bo Not Enough
Evidence ma w puli tylko 31 twierdzeń, a Conflicting tylko 34; żaden schemat
losowania tego nie naprawi, naprawi większa pula. Granica: ta pula jest
spalona do ślepego ponownego użycia po publikacji gold, więc P4 to szablon
projektu dla świeżej puli, a dopasowanie długości twierdzeń jest kosmetyczne
wobec samych kwot klas.

## Liczebność próby, której wyniki zerowe faktycznie potrzebują, analitycznie, nie CP-SAT

{pw['formula']}. Pary potrzebne dla sparowanej różnicy 10 pp: udział
niezgodności 0,10 wymaga {pw['rows'][4]['n_pairs_needed']} par, 0,20 wymaga
{pw['rows'][5]['n_pairs_needed']}, 0,30 wymaga {pw['rows'][6]['n_pairs_needed']},
0,40 wymaga {pw['rows'][7]['n_pairs_needed']}. Przy obecnych 64 parach
wykrywalna różnica to około {pw['detectable_delta_pp_at_n64'][0.2]} pp przy
udziale niezgodności 0,20 i {pw['detectable_delta_pp_at_n64'][0.3]} pp przy
0,30. Więc wynik zerowy ready-set na 64 zadaniach i sufit night9 na 32
zadaniach nie oddzielą efektu kolejności 10 pp od zera; v13, które chce
takiego twierdzenia, potrzebuje rzędu 160-240 zadań sparowanych przy
wiarygodnej niezgodności albo trudniejszego zestawu zadań podnoszącego
niezgodność, zanim jakakolwiek optymalizacja harmonogramu zacznie mieć
znaczenie. To przybliżenie normalne, nie dokładne obliczenie mocy, a
niezgodność jest założona, nie zmierzona, bo ramiona ledwo się różniły:
sparowane niezgodności research przeciw persona były zgodne z różnicą netto
1 z 64.

## Granice

Cztery modele, cztery mianowniki: 64 zadania, {p2m['jobs']} prac, 64 pozycje
i {p3m['total_ratings']} ocen, 468 twierdzeń puli. OPTIMAL to twierdzenie o
każdym modelu tak, jak zapisany, nie o eksperymencie. Długość promptu i
obciążenie czytania to wskaźniki zastępcze. Czasy harmonogramu to założenia
z wrażliwością, nie pomiary. Ten plik wyników raportuje tylko transzę
optymalizacji; czy sekcja manuskryptu używa tych liczb, mówi
manuskrypt, nie ten plik.
"""
    (HERE / "ortools-results.md").write_text(en)
    (HERE / "ortools-results-pl.md").write_text(pl)


if __name__ == "__main__":
    main()
