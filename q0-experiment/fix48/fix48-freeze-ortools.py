#!/usr/bin/env python3
"""fix48 freeze: fresh CP-SAT rater-assignment proof for protocol v13 design.
Inputs: simulated lengths + hint from q0-experiment/v13/v13-assignment-simulated.csv
(624 records = 312 tasks x 2 arms, 16 raters, 78 each, 2/record, pair cap 8,
no rater sees both arms of a task). Objective: minimise max load deviation
scaled by 16. Writes fix48-freeze-ortools.json next to this script.
Simulation only: lengths are bootstrapped, slots are not people.
"""
import csv, json, itertools, collections, pathlib, time, os, sys

HERE = pathlib.Path(__file__).resolve().parent


def resolve_src():
    # Article folder layout: q0-experiment/v13/... below this script.
    # q0 copy and repository layout: this script sits in
    # q0-experiment/fix48/, so v13/ sits one level up.
    for cand in (HERE / "q0-experiment/v13/v13-assignment-simulated.csv",
                 HERE.parent / "v13/v13-assignment-simulated.csv"):
        if cand.exists():
            return cand
    raise SystemExit(
        "BOUNDARY: v13-assignment-simulated.csv not found under "
        "q0-experiment/v13/ beside this script or under v13/ one level up."
    )


SRC = resolve_src()
try:
    from ortools.sat.python import cp_model
    import ortools
except ImportError:
    raise SystemExit(
        "BOUNDARY: OR-Tools is not installed in this environment; "
        "the input path resolved, rerunning needs OR-Tools 9.15.6755 "
        "installed by the reader."
    )
rows = list(csv.DictReader(open(SRC)))
rec_len, rec_task, hint = {}, {}, collections.defaultdict(set)
for r in rows:
    rec_len[r["record_blind_id"]] = int(r["length_chars"])
    rec_task[r["record_blind_id"]] = r["task_pair_blind_id"]
    hint[r["record_blind_id"]].add(int(r["rater_slot"]) - 1)
records = sorted(rec_len)
tasks = collections.defaultdict(list)
for rec in records:
    tasks[rec_task[rec]].append(rec)
assert len(records) == 624 and len(tasks) == 312 and all(len(v) == 2 for v in tasks.values())
R = 16
total_load = sum(2 * rec_len[r] for r in records)  # each record rated twice
mean_load = total_load / R

m = cp_model.CpModel()
x = {(i, k): m.NewBoolVar(f"x_{i}_{k}") for i in range(624) for k in range(R)}
for i, rec in enumerate(records):
    m.Add(sum(x[i, k] for k in range(R)) == 2)
    for k in range(R):
        m.AddHint(x[i, k], 1 if k in hint[rec] else 0)
for k in range(R):
    m.Add(sum(x[i, k] for i in range(624)) == 78)
idx = {rec: i for i, rec in enumerate(records)}
for task, recs in tasks.items():
    a, b = idx[recs[0]], idx[recs[1]]
    for k in range(R):
        m.Add(x[a, k] + x[b, k] <= 1)
# pair co-rating cap 8 via auxiliary vars
for k1, k2 in itertools.combinations(range(R), 2):
    co = []
    for i in range(624):
        y = m.NewBoolVar(f"y_{i}_{k1}_{k2}")
        m.AddMultiplicationEquality(y, [x[i, k1], x[i, k2]])
        co.append(y)
    m.Add(sum(co) <= 8)
# arm balance: simulated arm = order within task pair; coordinator-only input,
# raters see blind IDs only. Bound 39 +/- 4 of 78.
arm0=[idx[sorted(v)[0]] for v in tasks.values()]
for k in range(R if os.environ.get('FIX48_ARM_BALANCE','1')=='1' else 0):
    m.Add(sum(x[i,k] for i in arm0) >= 35)
    m.Add(sum(x[i,k] for i in arm0) <= 43)
dev = m.NewIntVar(0, 10**7, "dev_scaled16")
for k in range(R):
    load16 = sum(16 * rec_len[records[i]] * x[i, k] for i in range(624))
    m.Add(load16 - round(16 * mean_load) <= dev)
    m.Add(round(16 * mean_load) - load16 <= dev)
# valid redundant bound: max load >= ceil(mean) -> dev >= 16*ceil(mean)-16*mean
import math
lb = math.ceil(16 * (math.ceil(mean_load) - mean_load))
m.Add(dev >= lb)
m.Minimize(dev)

solver = cp_model.CpSolver()
solver.parameters.num_search_workers = 8
solver.parameters.random_seed = 20261231
solver.parameters.max_time_in_seconds = 300
t0 = time.time()
status = solver.Solve(m)
wall = time.time() - t0

assign = {records[i]: [k + 1 for k in range(R) if solver.Value(x[i, k])] for i in range(624)}
loads = [sum(rec_len[records[i]] for i in range(624) if solver.Value(x[i, k])) for k in range(R)]
pair_counts = collections.Counter()
both_viol = 0
for rec, ks in assign.items():
    pair_counts[tuple(sorted(ks))] += 1
for task, recs in tasks.items():
    if set(assign[recs[0]]) & set(assign[recs[1]]):
        both_viol += 1
out = {
    "design": "protocol v13 section 13, fix48 design freeze, simulation lengths",
    "ortools_version": ortools.__version__, "seed": 20261231, "workers": 8,
    "status": solver.StatusName(status),
    "objective_scaled16": solver.ObjectiveValue() if status in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None,
    "best_bound_scaled16": solver.BestObjectiveBound(),
    "redundant_lower_bound_scaled16": lb,
    "max_load_deviation_chars": solver.ObjectiveValue() / 16 if status in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None,
    "wall_seconds": round(wall, 3), "branches": solver.NumBranches(), "conflicts": solver.NumConflicts(),
    "n_tasks": 312, "n_records": 624, "n_raters": 16, "records_per_rater": 78,
    "ratings_total": 1248, "pair_cap": 8, "arm_balance_bound_per_rater_of_78": [35,43], "arm_counts_sorted": sorted(sum(1 for i in arm0 if solver.Value(x[i,k])) for k in range(R)),
    "loads_chars_sorted": sorted(loads), "load_spread_chars": max(loads) - min(loads),
    "mean_load_chars": mean_load,
    "max_pair_co_ratings": max(pair_counts.values()),
    "pairs_over_cap": sum(1 for v in pair_counts.values() if v > 8),
    "both_arms_violations": both_viol,
    "records_not_exactly_2_raters": sum(1 for v in assign.values() if len(v) != 2),
    "source_csv": "q0-experiment/v13/v13-assignment-simulated.csv",
    "limits": "simulated lengths bootstrapped from 64 observed lengths; 16 slots do not prove 16 people; real assignment must be recomputed on real stripped records",
}
(HERE / os.environ.get("FIX48_OUT","fix48-freeze-ortools.json")).write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
