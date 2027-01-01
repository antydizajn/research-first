#!/usr/bin/env python3
"""fix48 tranche H: OR-Tools CP-SAT models.

1) Mission schedule to 11:00 CET 2027-01-01 (start anchor 03:35 CET,
   horizon 445 min). Durations are PLANNING ASSUMPTIONS in minutes,
   not measured times. 4 parallel tranche lanes, 1 integrator hand
   for integration-class tasks. Objective: minimize makespan.
   Greedy baseline: serial schedule generation in listed order.
2) Evaluator assignment template for the confirmatory project.
   Parameters are PLANNING ASSUMPTIONS (the frozen protocol tranche
   owns the real numbers): 40 tasks x 2 arms = 80 masked items,
   4 categories, 10 rater slots, 2 raters per item, 16 items per
   rater, arm balance 8/8, category balance 4 per category, no rater
   sees both arms of one task. Costs are deterministic synthetic
   planning costs (seeded), not real people. Objective: min cost.
   Greedy baseline: items in order, cheapest feasible raters first.

OPTIMAL proves optimality w.r.t. these models and assumptions only.
Writes only fix48-ortools-results.json next to this script.
Run: ./ortools-venv/bin/python fix48-ortools.py
"""
import hashlib
import json
import random
import time
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import ortools
from ortools.sat.python import cp_model

HERE = Path(__file__).resolve().parent
START = datetime(2027, 1, 1, 3, 35, tzinfo=ZoneInfo("Europe/Warsaw"))
DEADLINE = datetime(2027, 1, 1, 11, 0, tzinfo=ZoneInfo("Europe/Warsaw"))
HORIZON = int((DEADLINE - START).total_seconds() // 60)  # 445
LANES = 4

# id, name PL, duration min (assumption), predecessors, integrator-only
TASKS = [
    ("thinking-ortools", "myślenie MCP i OR-Tools (ta tranża)", 45, [], False),
    ("protocol-freeze", "protokół potwierdzający, zamrożenie i hashe", 90,
     ["thinking-ortools"], False),
    ("external-anchor", "kotwica poza repo, receipt live", 30,
     ["protocol-freeze"], False),
    ("human-labels-ready", "gotowe zestawy etykiet, kalibracja narzędzi", 75, [], False),
    ("gate-registers", "bramka i rejestry, cited evidence", 60, [], False),
    ("scorer-narrow", "scorer zawężony, testy", 60, [], False),
    ("interceptor-test", "interceptor, dane niezależne", 75, [], False),
    ("cost-demand", "koszt zmierzony i sygnały popytu", 60, [], False),
    ("readme-surface", "README EN/PL, jedna droga wejścia", 45,
     ["human-labels-ready", "gate-registers", "scorer-narrow",
      "interceptor-test", "cost-demand"], True),
    ("manuscript-integration", "sekcja naprawcza EN/PL, parytet liczb", 90,
     ["protocol-freeze", "external-anchor", "human-labels-ready",
      "gate-registers", "scorer-narrow", "interceptor-test",
      "cost-demand"], True),
    ("mimicry-final", "mimicry-lab na końcu tekstu", 30,
     ["readme-surface", "manuscript-integration"], True),
    ("redteam", "redteam niezależne soczewki na hash", 60,
     ["mimicry-final"], False),
    ("redteam-fixes", "naprawy po redteamie i nowy hash", 45,
     ["redteam"], True),
    ("push", "bramka hasha i push po PASS", 20, ["redteam-fixes"], True),
    ("bridge-reeval", "bridge PR, ponowna ocena GPT", 15, ["push"], True),
]


def clock(minutes):
    return (START + timedelta(minutes=int(minutes))).strftime("%H:%M")


def solve_schedule():
    model = cp_model.CpModel()
    starts, ends, intervals = {}, {}, {}
    for tid, _name, dur, _preds, _integ in TASKS:
        starts[tid] = model.new_int_var(0, HORIZON, f"s_{tid}")
        ends[tid] = model.new_int_var(0, HORIZON, f"e_{tid}")
        intervals[tid] = model.new_interval_var(
            starts[tid], dur, ends[tid], f"i_{tid}")
    for tid, _name, _dur, preds, _integ in TASKS:
        for p in preds:
            model.add(starts[tid] >= ends[p])
    model.add_cumulative(
        [intervals[t[0]] for t in TASKS], [1] * len(TASKS), LANES)
    integ = [intervals[t[0]] for t in TASKS if t[4]]
    model.add_no_overlap(integ)
    makespan = model.new_int_var(0, HORIZON, "makespan")
    model.add_max_equality(makespan, [ends[t[0]] for t in TASKS])
    model.minimize(makespan)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 60
    solver.parameters.num_search_workers = 8
    solver.parameters.random_seed = 20270101
    t0 = time.time()
    status = solver.solve(model)
    wall = time.time() - t0
    rows = []
    for tid, name, dur, preds, is_integ in TASKS:
        s, e = solver.value(starts[tid]), solver.value(ends[tid])
        rows.append({"id": tid, "name_pl": name, "duration_min": dur,
                     "predecessors": preds, "integrator_only": is_integ,
                     "start_min": s, "end_min": e,
                     "start_cet": clock(s), "end_cet": clock(e)})
    rows.sort(key=lambda r: (r["start_min"], r["id"]))
    return {
        "status": solver.status_name(status),
        "objective_makespan_min": solver.value(makespan),
        "best_objective_bound": solver.best_objective_bound,
        "finish_cet": clock(solver.value(makespan)),
        "slack_to_1100_min": HORIZON - solver.value(makespan),
        "wall_seconds": round(wall, 3),
        "branches": solver.num_branches,
        "conflicts": solver.num_conflicts,
        "tasks": rows,
    }


def greedy_schedule():
    """Serial schedule generation: listed order, earliest feasible start
    respecting predecessors, lane capacity and integrator mutex."""
    placed = {}  # id -> (start, end, integrator)
    for tid, _name, dur, preds, is_integ in TASKS:
        est = max([placed[p][1] for p in preds], default=0)
        t = est
        while True:
            ok = True
            for minute in range(t, t + dur):
                running = [v for v in placed.values()
                           if v[0] <= minute < v[1]]
                if len(running) >= LANES:
                    ok = False
                    break
                if is_integ and any(v[2] for v in running):
                    ok = False
                    break
            if ok:
                break
            t += 1
        placed[tid] = (t, t + dur, is_integ)
    makespan = max(v[1] for v in placed.values())
    rows = [{"id": tid, "start_min": placed[tid][0],
             "end_min": placed[tid][1],
             "start_cet": clock(placed[tid][0]),
             "end_cet": clock(placed[tid][1])} for tid, *_ in TASKS]
    return {"makespan_min": makespan, "finish_cet": clock(makespan),
            "tasks": rows}


# --- evaluator assignment template -------------------------------------
N_TASKS, ARMS, CATS, RATERS, PER_ITEM = 40, 2, 4, 10, 2
ITEMS = N_TASKS * ARMS  # 80
PER_RATER = ITEMS * PER_ITEM // RATERS  # 16


def item_task(i):
    return i // ARMS


def item_arm(i):
    return i % ARMS


def item_cat(i):
    return item_task(i) % CATS


def costs():
    rng = random.Random(20270101)
    # rater-category mismatch penalty (planning assumption) + jitter
    pref = [[rng.randint(0, 30) for _ in range(CATS)] for _ in range(RATERS)]
    return [[pref[r][item_cat(i)] + rng.randint(0, 20)
             for r in range(RATERS)] for i in range(ITEMS)]


def solve_assignment(cost):
    model = cp_model.CpModel()
    x = {(i, r): model.new_bool_var(f"x_{i}_{r}")
         for i in range(ITEMS) for r in range(RATERS)}
    for i in range(ITEMS):
        model.add(sum(x[i, r] for r in range(RATERS)) == PER_ITEM)
    for r in range(RATERS):
        model.add(sum(x[i, r] for i in range(ITEMS)) == PER_RATER)
        for a in range(ARMS):
            model.add(sum(x[i, r] for i in range(ITEMS)
                          if item_arm(i) == a) == PER_RATER // ARMS)
        for c in range(CATS):
            model.add(sum(x[i, r] for i in range(ITEMS)
                          if item_cat(i) == c) == PER_RATER // CATS)
        for t in range(N_TASKS):
            model.add(sum(x[t * ARMS + a, r] for a in range(ARMS)) <= 1)
    model.minimize(sum(cost[i][r] * x[i, r]
                       for i in range(ITEMS) for r in range(RATERS)))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 180
    solver.parameters.num_search_workers = 8
    solver.parameters.random_seed = 20270101
    t0 = time.time()
    status = solver.solve(model)
    wall = time.time() - t0
    assign = {f"item_{i:02d}": [r for r in range(RATERS)
                                 if solver.value(x[i, r])]
              for i in range(ITEMS)}
    return {
        "status": solver.status_name(status),
        "objective_cost": int(solver.objective_value),
        "best_objective_bound": solver.best_objective_bound,
        "wall_seconds": round(wall, 3),
        "branches": solver.num_branches,
        "conflicts": solver.num_conflicts,
        "assignment_rater_slots_per_item": assign,
    }


def greedy_assignment(cost):
    """Items in order; cheapest raters that keep hard caps feasible so far.
    Caps: per-rater total, arm balance, category balance, same-task ban.
    A greedy that cannot finish reports how far it got."""
    load = [0] * RATERS
    arm_load = [[0] * ARMS for _ in range(RATERS)]
    cat_load = [[0] * CATS for _ in range(RATERS)]
    seen_task = [set() for _ in range(RATERS)]
    total, done = 0, 0
    for i in range(ITEMS):
        cands = sorted(range(RATERS), key=lambda r: cost[i][r])
        picked = []
        for r in cands:
            if len(picked) == PER_ITEM:
                break
            if (load[r] < PER_RATER
                    and arm_load[r][item_arm(i)] < PER_RATER // ARMS
                    and cat_load[r][item_cat(i)] < PER_RATER // CATS
                    and item_task(i) not in seen_task[r]):
                picked.append(r)
        if len(picked) < PER_ITEM:
            return {"completed_items": done, "of_items": ITEMS,
                    "partial_cost": total, "feasible_complete": False}
        for r in picked:
            load[r] += 1
            arm_load[r][item_arm(i)] += 1
            cat_load[r][item_cat(i)] += 1
            seen_task[r].add(item_task(i))
            total += cost[i][r]
        done += 1
    return {"completed_items": done, "of_items": ITEMS,
            "total_cost": total, "feasible_complete": True,
            "loads": load}


def main():
    cost = costs()
    sched = solve_schedule()
    greedy_sched = greedy_schedule()
    assign = solve_assignment(cost)
    greedy_assign = greedy_assignment(cost)
    result = {
        "generated_cet": datetime.now(
            ZoneInfo("Europe/Warsaw")).isoformat(),
        "ortools_version": ortools.__version__,
        "assumptions": {
            "schedule_start_cet": START.isoformat(),
            "deadline_cet": DEADLINE.isoformat(),
            "horizon_min": HORIZON,
            "lanes": LANES,
            "durations": "planning assumptions, not measured",
            "assignment": {
                "tasks": N_TASKS, "arms": ARMS, "items": ITEMS,
                "categories": CATS, "rater_slots": RATERS,
                "raters_per_item": PER_ITEM, "items_per_rater": PER_RATER,
                "costs": "deterministic synthetic planning costs, "
                         "seed 20270101, not real people",
            },
        },
        "schedule_cpsat": sched,
        "schedule_greedy_serial": greedy_sched,
        "schedule_delta_min": (greedy_sched["makespan_min"]
                               - sched["objective_makespan_min"]),
        "assignment_cpsat": assign,
        "assignment_greedy": greedy_assign,
    }
    if greedy_assign.get("feasible_complete"):
        result["assignment_delta_cost"] = (
            greedy_assign["total_cost"] - assign["objective_cost"])
    out = HERE / "fix48-ortools-results.json"
    data = json.dumps(result, ensure_ascii=False, indent=2).encode()
    out.write_bytes(data)
    print(json.dumps({
        "schedule_status": sched["status"],
        "makespan_min": sched["objective_makespan_min"],
        "bound": sched["best_objective_bound"],
        "finish_cet": sched["finish_cet"],
        "slack_min": sched["slack_to_1100_min"],
        "greedy_makespan_min": greedy_sched["makespan_min"],
        "greedy_finish_cet": greedy_sched["finish_cet"],
        "delta_min": result["schedule_delta_min"],
        "assignment_status": assign["status"],
        "assignment_cost": assign["objective_cost"],
        "assignment_bound": assign["best_objective_bound"],
        "assignment_wall_s": assign["wall_seconds"],
        "greedy_assignment": greedy_assign,
        "results_sha256": hashlib.sha256(data).hexdigest(),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
