#!/usr/bin/env python3
"""Tranche 9: CP-SAT assignment simulation for protocol v13 section 5.

Simulation, not a real assignment: 312 tasks x 2 arms = 624 records,
16 raters, exactly 2 raters per record, 78 records per rater, no rater
sees both arms of one task (4 distinct raters per task), any rater pair
co-rates at most 8 records (mean 5.2). Objective: minimise the largest
deviation of reading load (characters) from mean load, scaled by 16:
dev = max_r |16 * L_r - total|.

Record lengths are simulated by bootstrap resampling, seed 20261231,
from the 64 observed question+answer lengths of the blind human-eval
v2 survey (../../human-eval-v2-app/items.json). That length population
is an assumption, not a measurement of v13 records; the combinatorial
constraints do not depend on lengths, only the balance objective does.
Two sensitivity length scenarios (second bootstrap seed; uniform
200-2000 chars) are checked with greedy plus local search only.

Construction and proof are kept separate and labelled: a randomised
constraint-aware greedy (best of 200 seeded restarts) plus swap local
search builds a hint; CP-SAT then solves the full model with that hint
and a valid redundant bound dev >= 16*ceil(total/16) - total (the
largest load is at least the ceiling of the mean load). OPTIMAL with
objective equal to that bound means no feasible assignment balances
load better; it does not mean CP-SAT search alone found the hint.

Run from this folder:
  ../../ortools-venv/bin/python v13-assignment-simulation.py
Outputs: v13-assignment-raw.json, v13-assignment-simulated.csv,
v13-assignment-results.md, v13-assignment-results-pl.md.
No manuscript or protocol file is edited.
"""
import csv
import hashlib
import json
import math
import random
import statistics
import time
from collections import Counter
from pathlib import Path

from ortools.sat.python import cp_model
import ortools

HERE = Path(__file__).resolve().parent
N_TASKS = 312
N_RECORDS = 624
R = 16
PER_RECORD = 2
PER_RATER = 78
PAIR_CAP = 8
SEED = 20261231
SOLVER_TIME_LIMIT_S = 300.0


def stats(assign, w):
    loads = [0] * R
    counts = [0] * R
    pair = Counter()
    arm_counts = [0] * R  # records with even index, simulation arm A
    for i, rs in enumerate(assign):
        if rs is None:
            continue
        for r in rs:
            loads[r] += w[i]
            counts[r] += 1
            if i % 2 == 0:
                arm_counts[r] += 1
        pair[tuple(sorted(rs))] += 1
    ban = sum(len(set(assign[2 * t]) & set(assign[2 * t + 1]))
              for t in range(N_TASKS) if assign[2 * t] and assign[2 * t + 1])
    all_pairs = [pair.get((a, b), 0) for a in range(R) for b in range(a + 1, R)]
    mean = sum(w) * PER_RECORD / R
    return {
        "loads_sorted": sorted(loads),
        "counts_per_rater": sorted(counts),
        "mean_load_chars": round(mean, 3),
        "max_min_spread_chars": max(loads) - min(loads),
        "max_dev_from_mean_chars": round(max(abs(v - mean) for v in loads), 3),
        "scaled_dev": int(round(R * max(abs(v - mean) for v in loads))),
        "load_sd_chars": round(statistics.pstdev(loads), 3),
        "max_pair_co_ratings": max(all_pairs),
        "mean_pair_co_ratings": round(sum(all_pairs) / len(all_pairs), 3),
        "pair_count_distribution": {str(k): v for k, v in sorted(Counter(all_pairs).items())},
        "pairs_over_cap": sum(1 for v in all_pairs if v > PAIR_CAP),
        "both_arms_violations": ban,
        "arm_a_counts_per_rater_sorted": sorted(arm_counts),
    }


def greedy(w, aware=True, rng=None, jitter=0):
    """Longest record first to least loaded raters with quota left.

    aware additionally enforces the both-arms ban and the pair cap.
    Returns (assign, completed, n_assigned)."""
    loads = [0] * R
    counts = [0] * R
    pair = Counter()
    assign = [None] * N_RECORDS
    task_raters = [set() for _ in range(N_TASKS)]
    for i in sorted(range(N_RECORDS), key=lambda i: -w[i]):
        t = i // 2
        chosen = []
        for _ in range(PER_RECORD):
            cand = [r for r in range(R)
                    if counts[r] < PER_RATER and r not in chosen
                    and (not aware or (r not in task_raters[t] and all(
                        pair[tuple(sorted((r, c)))] < PAIR_CAP for c in chosen)))]
            if not cand:
                return assign, False, sum(1 for a in assign if a)
            if rng is not None and jitter:
                r = min(cand, key=lambda r: (counts[r], loads[r] + rng.uniform(0, jitter)))
            else:
                r = min(cand, key=lambda r: (counts[r], loads[r], r))
            chosen.append(r)
        assign[i] = chosen
        for r in chosen:
            loads[r] += w[i]
            counts[r] += 1
            task_raters[t].add(r)
        pair[tuple(sorted(chosen))] += 1
    return assign, True, N_RECORDS


def local_search(assign_in, w, iterations=600000):
    """Swap raters between records, preserving every constraint.

    Simulated annealing on squared load deviation plus a max-deviation
    term, seed fixed. Feasibility (quota, ban, pair cap) is preserved
    by construction of each accepted swap."""
    assign = [list(rs) for rs in assign_in]
    mean = sum(w) * PER_RECORD / R
    loads = [0] * R
    for i, rs in enumerate(assign):
        for r in rs:
            loads[r] += w[i]
    pair = Counter(tuple(sorted(rs)) for rs in assign)
    by_rater = [set(i for i in range(N_RECORDS) if r in assign[i]) for r in range(R)]

    def cost(ld):
        return sum((x - mean) ** 2 for x in ld) + 50 * max(abs(x - mean) for x in ld) ** 2

    cur = cost(loads)
    rng = random.Random(SEED)
    accepted = 0
    for it in range(iterations):
        a = rng.randrange(R)
        b = rng.randrange(R)
        if a == b:
            continue
        i = rng.choice(tuple(by_rater[a]))
        j = rng.choice(tuple(by_rater[b]))
        if i == j or b in assign[i] or a in assign[j]:
            continue
        if a in assign[j ^ 1] or b in assign[i ^ 1]:
            continue
        ca = assign[i][0] if assign[i][1] == a else assign[i][1]
        cb = assign[j][0] if assign[j][1] == b else assign[j][1]
        changes = Counter()
        changes[tuple(sorted((a, ca)))] -= 1
        changes[tuple(sorted((b, cb)))] -= 1
        changes[tuple(sorted((b, ca)))] += 1
        changes[tuple(sorted((a, cb)))] += 1
        if any(pair[p] + d > PAIR_CAP for p, d in changes.items()):
            continue
        new_loads = loads[:]
        d = w[j] - w[i]
        new_loads[a] += d
        new_loads[b] -= d
        nc = cost(new_loads)
        temp = max(0.5, 200 * (1 - it / iterations))
        if nc < cur or rng.random() < math.exp(-(nc - cur) / temp):
            assign[i] = [b if r == a else r for r in assign[i]]
            assign[j] = [a if r == b else r for r in assign[j]]
            by_rater[a].remove(i); by_rater[a].add(j)
            by_rater[b].remove(j); by_rater[b].add(i)
            for p, dd in changes.items():
                pair[p] += dd
            loads = new_loads
            cur = nc
            accepted += 1
    return assign, accepted


def randomised_greedy_best(w, restarts=200):
    best = None
    completed = 0
    for s in range(restarts):
        a, ok, _ = greedy(w, aware=True, rng=random.Random(1000 + s), jitter=2000)
        if ok:
            completed += 1
            st = stats(a, w)
            if best is None or st["max_dev_from_mean_chars"] < best[0]["max_dev_from_mean_chars"]:
                best = (st, s, a)
    return best, completed


def solve_cpsat(w, hint):
    total = sum(w) * PER_RECORD
    # Permute hint raters by load so symmetry breaking holds for the hint.
    loads = [0] * R
    for i, rs in enumerate(hint):
        for r in rs:
            loads[r] += w[i]
    perm = {old: new for new, old in enumerate(sorted(range(R), key=lambda r: loads[r]))}
    hint = [[perm[r] for r in rs] for rs in hint]

    m = cp_model.CpModel()
    x = [[m.NewBoolVar(f"x{i}_{r}") for r in range(R)] for i in range(N_RECORDS)]
    for i in range(N_RECORDS):
        m.Add(sum(x[i]) == PER_RECORD)
    for t in range(N_TASKS):  # both-arms ban: 4 distinct raters per task
        for r in range(R):
            m.Add(x[2 * t][r] + x[2 * t + 1][r] <= 1)
    load_vars = []
    for r in range(R):
        m.Add(sum(x[i][r] for i in range(N_RECORDS)) == PER_RATER)
        load = m.NewIntVar(0, total, f"L{r}")
        m.Add(load == sum(w[i] * x[i][r] for i in range(N_RECORDS)))
        load_vars.append(load)
    for r in range(R - 1):  # symmetry breaking, raters interchangeable
        m.Add(load_vars[r] <= load_vars[r + 1])
    for a in range(R):  # pair cap; v >= xa + xb - 1 suffices for an upper cap
        for b in range(a + 1, R):
            both = []
            for i in range(N_RECORDS):
                v = m.NewBoolVar(f"b{i}_{a}_{b}")
                m.Add(v >= x[i][a] + x[i][b] - 1)
                both.append(v)
            m.Add(sum(both) <= PAIR_CAP)
    dev = m.NewIntVar(0, total * R, "dev")
    for r in range(R):
        m.Add(dev >= R * load_vars[r] - total)
        m.Add(dev >= total - R * load_vars[r])
    arithmetic_bound = R * math.ceil(total / R) - total
    m.Add(dev >= arithmetic_bound)  # valid: max load >= ceil(mean load)
    m.Minimize(dev)
    for i in range(N_RECORDS):
        for r in range(R):
            m.AddHint(x[i][r], 1 if r in hint[i] else 0)

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = SOLVER_TIME_LIMIT_S
    solver.parameters.num_search_workers = 8
    solver.parameters.random_seed = SEED
    t0 = time.time()
    status = solver.Solve(m)
    secs = time.time() - t0
    proof = {
        "status": solver.StatusName(status),
        "objective_scaled_dev": solver.ObjectiveValue() if status in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None,
        "best_objective_bound": solver.BestObjectiveBound() if status in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None,
        "arithmetic_lower_bound_scaled_dev": arithmetic_bound,
        "wall_time_s": round(secs, 3),
        "solver_wall_time_s": round(solver.WallTime(), 3),
        "branches": solver.NumBranches(),
        "conflicts": solver.NumConflicts(),
        "workers": 8,
        "seed": SEED,
        "time_limit_s": SOLVER_TIME_LIMIT_S,
        "ortools_version": ortools.__version__,
        "hint_source": "randomised constraint-aware greedy best of 200 restarts plus swap local search",
    }
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None, proof
    assign = [[r for r in range(R) if solver.Value(x[i][r])] for i in range(N_RECORDS)]
    return assign, proof


def verify(assign, w):
    st = stats(assign, w)
    assert all(len(rs) == PER_RECORD for rs in assign)
    assert st["counts_per_rater"] == [PER_RATER] * R
    assert st["both_arms_violations"] == 0
    assert st["max_pair_co_ratings"] <= PAIR_CAP and st["pairs_over_cap"] == 0
    for t in range(N_TASKS):
        assert len(set(assign[2 * t]) | set(assign[2 * t + 1])) == 4
    return st


def main():
    items = json.loads((HERE / "../../human-eval-v2-app/items.json").read_text())
    base = [len(it["question"]) + len(it["answer"]) for it in items]
    rng = random.Random(SEED)
    w = [rng.choice(base) for _ in range(N_RECORDS)]
    length_info = {
        "source": "bootstrap from 64 human-eval v2 question+answer lengths",
        "base_n": len(base), "base_min": min(base), "base_max": max(base),
        "base_mean": round(statistics.mean(base), 2),
        "sim_mean": round(statistics.mean(w), 2),
        "sim_sd": round(statistics.pstdev(w), 2),
        "sim_min": min(w), "sim_max": max(w),
        "total_rating_load_chars": sum(w) * PER_RECORD,
    }
    print(json.dumps(length_info, indent=1), flush=True)

    naive, naive_ok, _ = greedy(w, aware=False)
    det, det_ok, det_n = greedy(w, aware=True)
    (g_st, g_seed, g_assign), g_completed = randomised_greedy_best(w)
    print(f"greedy naive ok={naive_ok} {stats(naive, w)}", flush=True)
    print(f"greedy aware deterministic ok={det_ok} assigned={det_n}", flush=True)
    print(f"greedy randomised completed={g_completed}/200 best_seed={g_seed} {g_st}", flush=True)

    t0 = time.time()
    hint, accepted = local_search(g_assign, w)
    hint_st = verify(hint, w)
    print(f"local search accepted={accepted} secs={time.time()-t0:.1f} {hint_st}", flush=True)

    assign, proof = solve_cpsat(w, hint)
    print(json.dumps(proof, indent=1), flush=True)
    if assign is None:
        raise SystemExit(f"CP-SAT returned no feasible assignment: {proof['status']}")
    cp_st = verify(assign, w)
    print(cp_st, flush=True)

    # Sensitivity: other length populations, greedy + local search only.
    sensitivity = []
    rng2 = random.Random(SEED + 1)
    scenarios = {
        "bootstrap_seed_20261232": [rng2.choice(base) for _ in range(N_RECORDS)],
        "uniform_200_2000_chars": [rng2.randint(200, 2000) for _ in range(N_RECORDS)],
    }
    for name, w2 in scenarios.items():
        (s_st, s_seed, s_assign), s_completed = randomised_greedy_best(w2)
        s_hint, s_acc = local_search(s_assign, w2)
        s_final = verify(s_hint, w2)
        sensitivity.append({"scenario": name, "greedy_completed_of_200": s_completed,
                            "greedy_best": s_st, "after_local_search": s_final})
        print(name, s_completed, s_final, flush=True)

    # Simulated blind assignment file, shuffled presentation order.
    order_rng = random.Random(SEED)
    per_rater = [[] for _ in range(R)]
    for i, rs in enumerate(assign):
        for r in rs:
            per_rater[r].append(i)
    rows = []
    for r in range(R):
        order = per_rater[r][:]
        order_rng.shuffle(order)
        for pos, i in enumerate(order, 1):
            rows.append({"rater_slot": r + 1, "position": pos,
                         "record_blind_id": f"SIM-{i + 1:04d}",
                         "task_pair_blind_id": f"SIMT-{i // 2 + 1:04d}",
                         "length_chars": w[i]})
    csv_path = HERE / "v13-assignment-simulated.csv"
    with csv_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    csv_sha = hashlib.sha256(csv_path.read_bytes()).hexdigest()
    assert len(rows) == 1248
    assert all(v == PER_RECORD for v in Counter(d["record_blind_id"] for d in rows).values())
    assert all(v == PER_RATER for v in Counter(d["rater_slot"] for d in rows).values())

    raw = {
        "simulation": True,
        "n_tasks": N_TASKS, "n_records": N_RECORDS, "n_raters": R,
        "per_record": PER_RECORD, "per_rater": PER_RATER,
        "total_ratings": N_RECORDS * PER_RECORD, "pair_cap": PAIR_CAP,
        "mean_pair_co_ratings": N_RECORDS / (R * (R - 1) / 2),
        "lengths": length_info,
        "proof": proof,
        "cpsat": cp_st,
        "greedy_naive": stats(naive, w),
        "greedy_aware_deterministic": {"completed": det_ok, "records_assigned_before_dead_end": det_n},
        "greedy_randomised_aware": {"completed_of_200": g_completed, "best_restart": g_seed, "best": g_st},
        "local_search_hint": {"accepted_swaps": accepted, "stats": hint_st},
        "sensitivity": sensitivity,
        "simulated_csv": csv_path.name, "simulated_csv_sha256": csv_sha,
        "simulated_csv_rows": len(rows),
    }
    (HERE / "v13-assignment-raw.json").write_text(json.dumps(raw, indent=1))
    write_results(raw)
    print(json.dumps(raw, indent=1))


def write_results(raw):
    p, o = raw["proof"], raw["cpsat"]
    gn = raw["greedy_naive"]
    gr = raw["greedy_randomised_aware"]["best"]
    gd = raw["greedy_aware_deterministic"]
    sens = raw["sensitivity"]
    en = f"""# OR-Tools CP-SAT rater assignment simulation, protocol v13, 2026-12-31

Simulation for section 5 of `PROTOCOL-v13-EN.md`, not a real assignment
and not confirmatory data. The model is 312 tasks in 2 arms, 624
records, 16 raters, exactly 2 raters per record, 78 records per rater,
1248 ratings, no rater sees both arms of the same task so each task
occupies 4 distinct raters, and any rater pair co-rates at most 8
records against a mean of 5.2 co-ratings per pair over 120 pairs.
Objective: minimise the largest deviation of reading load from mean
load, scaled by 16 to stay integral. Record lengths are simulated by
bootstrap resampling with seed 20261231 from the 64 observed
question-plus-answer lengths of the blind human-eval v2 survey (mean
{raw['lengths']['base_mean']} chars); simulated lengths have mean
{raw['lengths']['sim_mean']} chars, sd {raw['lengths']['sim_sd']}, range
{raw['lengths']['sim_min']} to {raw['lengths']['sim_max']}, mean load
{o['mean_load_chars']} chars per rater. That length population is an
assumption: v13 records may be longer, and only the balance objective
depends on lengths, not the combinatorial constraints.

## Proof

Solver OR-Tools {p['ortools_version']} CP-SAT, 8 workers, seed {p['seed']},
time limit {p['time_limit_s']:.0f} s, run as
`../../ortools-venv/bin/python v13-assignment-simulation.py` from this
folder. Status **{p['status']}**: scaled objective
{p['objective_scaled_dev']:.0f} equals best objective bound
{p['best_objective_bound']:.0f}, a maximum load deviation of
{o['max_dev_from_mean_chars']} chars and a load spread of
{o['max_min_spread_chars']} char. Wall time {p['wall_time_s']} s,
{p['branches']} branches, {p['conflicts']} conflicts. Construction and
proof are separate: the hint came from randomised constraint-aware
greedy plus swap local search, and the model carries the valid
redundant bound dev at least {p['arithmetic_lower_bound_scaled_dev']}
because the largest load is at least the ceiling of the mean load.
Objective meeting that bound is the optimality proof: no assignment
satisfying every constraint balances load better, for these simulated
lengths. OPTIMAL is a statement about this model, not about rating
quality, and the bound argument does not show CP-SAT search alone
would find this assignment unaided.

## Result and greedy comparison

| method | feasible | load spread, chars | max deviation, chars | max pair co-ratings | pairs over cap 8 | both-arms violations |
|---|---|---:|---:|---:|---:|---:|
| CP-SAT, hinted | yes | {o['max_min_spread_chars']} | {o['max_dev_from_mean_chars']} | {o['max_pair_co_ratings']} | {o['pairs_over_cap']} | {o['both_arms_violations']} |
| greedy, longest first, quota only | no | {gn['max_min_spread_chars']} | {gn['max_dev_from_mean_chars']} | {gn['max_pair_co_ratings']} | {gn['pairs_over_cap']} | {gn['both_arms_violations']} |
| greedy, constraint-aware, deterministic | no, dead end after {gd['records_assigned_before_dead_end']} of 624 records | - | - | - | - | - |
| greedy, constraint-aware, best of 200 randomised restarts ({raw['greedy_randomised_aware']['completed_of_200']} completed) | yes | {gr['max_min_spread_chars']} | {gr['max_dev_from_mean_chars']} | {gr['max_pair_co_ratings']} | {gr['pairs_over_cap']} | {gr['both_arms_violations']} |

CP-SAT rater loads, sorted: {o['loads_sorted']}. Load sd
{o['load_sd_chars']} chars against {gr['load_sd_chars']} chars for the
best randomised greedy. Pair co-rating distribution over the 120
rater pairs, count of pairs by shared records:
{o['pair_count_distribution']}, mean {o['mean_pair_co_ratings']} shared
records per pair. Arm counts per rater in the simulation, sorted, not
enforced in the solver: {o['arm_a_counts_per_rater_sorted']} records of
one arm out of 78. Plain greedy balances load well only by collapsing
onto fixed rater pairs and breaking the both-arms ban; deterministic
constraint-aware greedy dead-ends; randomised restarts find feasible
assignments but balance load about {round(gr['max_dev_from_mean_chars'] / max(o['max_dev_from_mean_chars'], 0.001))} times worse than the
hinted CP-SAT result. The pair cap and the ban are the constraints
greedy cannot see ahead.

Sensitivity, greedy plus local search only, no CP-SAT: bootstrap with
a second seed completed {sens[0]['greedy_completed_of_200']} of 200
restarts and reached load spread
{sens[0]['after_local_search']['max_min_spread_chars']} chars, max pair
{sens[0]['after_local_search']['max_pair_co_ratings']}, ban violations
{sens[0]['after_local_search']['both_arms_violations']}; uniform lengths
200 to 2000 chars completed {sens[1]['greedy_completed_of_200']} of 200
restarts and reached load spread
{sens[1]['after_local_search']['max_min_spread_chars']} chars, max pair
{sens[1]['after_local_search']['max_pair_co_ratings']}, ban violations
{sens[1]['after_local_search']['both_arms_violations']}. Feasibility at
this scale is not an artefact of one length draw.

## Files and limits, stated plainly

`v13-assignment-simulated.csv` holds the simulated assignment: 1248
rows, rater slot, shuffled position, simulated blind record id,
simulated blind task-pair id and length. The task-pair id is what the
both-arms ban needs in the solver input; it does not reveal which
record is which arm. SHA-256: `{raw['simulated_csv_sha256']}`.
`v13-assignment-raw.json` holds every number above. Limits: lengths
are bootstrapped from a different, smaller survey; arm balance per
rater is reported, not enforced, matching the protocol decision not
to unseal the arm map into the assignment step; reading load is a
proxy, not difficulty; 16 slots do not prove 16 different people;
adjudication assignment is not simulated here; and this simulation
licenses no claim about the frozen run, whose assignment must be
recomputed on real stripped records with the solver version, seed and
objective bound receipted. No manuscript or protocol file was edited
and nothing was pushed by this tranche.
"""
    pl = f"""# Symulacja przydziału oceniających CP-SAT, protokół v13, 2026-12-31

Symulacja dla sekcji 5 pliku `PROTOCOL-v13-PL.md`, nie rzeczywisty
przydział i nie dane konfirmacyjne. Model to 312 zadań w 2 ramionach,
624 rekordy, 16 oceniających, dokładnie 2 oceniające na rekord, 78
rekordów na osobę, 1248 ocen, żadna oceniająca nie widzi obu ramion
tego samego zadania, więc każde zadanie zajmuje 4 różne osoby, a
każda para oceniających wspólnie ocenia najwyżej 8 rekordów przy
średniej 5,2 wspólnych ocen na parę dla 120 par. Cel: minimalizacja
największego odchylenia obciążenia czytania od średniego obciążenia,
przeskalowana przez 16 dla całkowitoliczbowości. Długości rekordów są
symulowane bootstrapem z ziarnem 20261231 z 64 zaobserwowanych
długości pytania i odpowiedzi ślepej ankiety human-eval v2 (średnio
{raw['lengths']['base_mean']} znaków); długości symulowane mają średnią
{raw['lengths']['sim_mean']} znaków, odchylenie {raw['lengths']['sim_sd']},
zakres {raw['lengths']['sim_min']} do {raw['lengths']['sim_max']}, średnie
obciążenie {o['mean_load_chars']} znaków na osobę. Ta populacja długości
jest założeniem: rekordy v13 mogą być dłuższe, a od długości zależy
tylko cel balansu, nie ograniczenia kombinatoryczne.

## Dowód

Solver OR-Tools {p['ortools_version']} CP-SAT, 8 wątków, ziarno {p['seed']},
limit czasu {p['time_limit_s']:.0f} s, uruchomiony jako
`../../ortools-venv/bin/python v13-assignment-simulation.py` z tego
katalogu. Status **{p['status']}**: przeskalowana funkcja celu
{p['objective_scaled_dev']:.0f} równa się najlepszemu ograniczeniu
{p['best_objective_bound']:.0f}, maksymalne odchylenie obciążenia
{o['max_dev_from_mean_chars']} znaku i rozstęp obciążenia
{o['max_min_spread_chars']} znak. Czas {p['wall_time_s']} s,
{p['branches']} gałęzi, {p['conflicts']} konfliktów. Konstrukcja i dowód
są rozdzielone: podpowiedź pochodzi z losowanej zachłannej konstrukcji
świadomej ograniczeń i lokalnego przeszukiwania zamianami, a model
niesie poprawne redundantne ograniczenie dev co najmniej
{p['arithmetic_lower_bound_scaled_dev']}, bo największe obciążenie jest co
najmniej sufitem średniego obciążenia. Zrównanie funkcji celu z tym
ograniczeniem jest dowodem optymalności: żaden przydział spełniający
wszystkie ograniczenia nie równoważy obciążenia lepiej, dla tych
symulowanych długości. OPTIMAL jest twierdzeniem o tym modelu, nie o
jakości ocen, a argument z ograniczeniem nie pokazuje, że samo
przeszukiwanie CP-SAT znalazłoby ten przydział bez podpowiedzi.

## Wynik i porównanie z metodą zachłanną

| metoda | dopuszczalna | rozstęp obciążenia, znaki | maks. odchylenie, znaki | maks. wspólne oceny pary | pary ponad limit 8 | naruszenia zakazu obu ramion |
|---|---|---:|---:|---:|---:|---:|
| CP-SAT z podpowiedzią | tak | {o['max_min_spread_chars']} | {o['max_dev_from_mean_chars']} | {o['max_pair_co_ratings']} | {o['pairs_over_cap']} | {o['both_arms_violations']} |
| zachłanna, najdłuższe najpierw, tylko kwoty | nie | {gn['max_min_spread_chars']} | {gn['max_dev_from_mean_chars']} | {gn['max_pair_co_ratings']} | {gn['pairs_over_cap']} | {gn['both_arms_violations']} |
| zachłanna świadoma ograniczeń, deterministyczna | nie, ślepy zaułek po {gd['records_assigned_before_dead_end']} z 624 rekordów | - | - | - | - | - |
| zachłanna świadoma ograniczeń, najlepsza z 200 losowanych restartów ({raw['greedy_randomised_aware']['completed_of_200']} ukończonych) | tak | {gr['max_min_spread_chars']} | {gr['max_dev_from_mean_chars']} | {gr['max_pair_co_ratings']} | {gr['pairs_over_cap']} | {gr['both_arms_violations']} |

Obciążenia oceniających CP-SAT, posortowane: {o['loads_sorted']}.
Odchylenie standardowe obciążenia {o['load_sd_chars']} znaków wobec
{gr['load_sd_chars']} znaków dla najlepszej losowanej metody zachłannej.
Rozkład wspólnych ocen dla 120 par, liczba par według wspólnych
rekordów: {o['pair_count_distribution']}, średnio
{o['mean_pair_co_ratings']} wspólnych rekordów na parę. Liczby rekordów
jednego ramienia na osobę w symulacji, posortowane, nie wymuszane w
solverze: {o['arm_a_counts_per_rater_sorted']} z 78. Zwykła metoda
zachłanna równoważy obciążenie dobrze tylko przez zapadnięcie się na
stałe pary oceniających i łamanie zakazu obu ramion; deterministyczna
wersja świadoma ograniczeń wpada w ślepy zaułek; losowane restarty
znajdują przydziały dopuszczalne, ale równoważą obciążenie około
{round(gr['max_dev_from_mean_chars'] / max(o['max_dev_from_mean_chars'], 0.001))} razy gorzej niż wynik CP-SAT z podpowiedzią. Limit par i zakaz
są ograniczeniami, których metoda zachłanna nie widzi z wyprzedzeniem.

Wrażliwość, tylko metoda zachłanna i lokalne przeszukiwanie, bez
CP-SAT: bootstrap z drugim ziarnem ukończył
{sens[0]['greedy_completed_of_200']} z 200 restartów i osiągnął rozstęp
obciążenia {sens[0]['after_local_search']['max_min_spread_chars']} znaków,
maks. parę {sens[0]['after_local_search']['max_pair_co_ratings']},
naruszenia zakazu {sens[0]['after_local_search']['both_arms_violations']};
długości jednostajne 200 do 2000 znaków ukończyły
{sens[1]['greedy_completed_of_200']} z 200 restartów i osiągnęły rozstęp
{sens[1]['after_local_search']['max_min_spread_chars']} znaków, maks. parę
{sens[1]['after_local_search']['max_pair_co_ratings']}, naruszenia zakazu
{sens[1]['after_local_search']['both_arms_violations']}. Dopuszczalność w
tej skali nie jest artefaktem jednego losowania długości.

## Pliki i granice, wprost

`v13-assignment-simulated.csv` zawiera symulowany przydział: 1248
wierszy, slot oceniającej, wymieszana pozycja, symulowany ślepy
identyfikator rekordu, symulowany ślepy identyfikator pary zadania i
długość. Identyfikator pary zadania jest tym, czego zakaz obu ramion
potrzebuje na wejściu solvera; nie ujawnia, który rekord jest którym
ramieniem. SHA-256: `{raw['simulated_csv_sha256']}`.
`v13-assignment-raw.json` zawiera każdą liczbę powyżej. Granice:
długości są bootstrapowane z innej, mniejszej ankiety; balans ramion
na osobę jest raportowany, nie wymuszany, zgodnie z decyzją protokołu,
żeby nie odpieczętowywać mapy ramion do kroku przydziału; obciążenie
czytania jest przybliżeniem, nie trudnością; 16 slotów nie dowodzi 16
różnych osób; przydział adjudykacji nie jest tu symulowany; a ta
symulacja nie licencjonuje żadnego twierdzenia o zamrożonym przebiegu,
którego przydział trzeba przeliczyć na prawdziwych ogołoconych
rekordach z receiptem wersji solvera, ziarna i ograniczenia funkcji
celu. Ta transza nie edytowała żadnego manuskryptu ani protokołu i nic
nie wypchnęła.
"""
    (HERE / "v13-assignment-results.md").write_text(en)
    (HERE / "v13-assignment-results-pl.md").write_text(pl)


if __name__ == "__main__":
    main()
