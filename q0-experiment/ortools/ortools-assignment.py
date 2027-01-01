#!/usr/bin/env python3
"""Actual rater assignment for the blind human-eval v2 survey (64 items).

Constraints (task specification):
  64 items, 12 raters, 16 items per rater, exactly 3 ratings per item,
  any rater pair co-rates at most 4 items.
Objective: minimise the maximum deviation of a rater's reading load
(question + answer characters) from the mean load, scaled by 12 to stay
integral: dev = max_r |12 * L_r - total_w|.

Outputs:
  ortools-assignment-blind.csv   public: rater_code, position,
                                 assignment_code, blind_id. No arm names,
                                 no task ids, no dataset names.
  ortools-assignment-results.md / ortools-assignment-results-pl.md
  ortools-assignment-raw.json    solver proof and comparison numbers.
  map JSON (default outside this directory, see --map-out): the only file
  linking blind codes to internal rater slots and the code seed. It must
  never be published with the article. This script never reads or
  reconstructs the sealed arm/gold map, so arm balance per rater is NOT
  enforced; that is stated in the results files.

Run: ./ortools-venv/bin/python ortools-assignment.py
"""
import argparse
import csv
import hashlib
import json
import os
import random
import secrets
import statistics
import string
import sys
import time
from collections import Counter
from pathlib import Path

from ortools.sat.python import cp_model

HERE = Path(__file__).resolve().parent
N_RATERS = 12
PER_ITEM = 3
PAIR_CAP = 4
SOLVER_SEED = 20261231


def solve_assignment(w):
    n = len(w)
    per_rater = n * PER_ITEM // N_RATERS
    total_w = sum(w) * PER_ITEM
    m = cp_model.CpModel()
    x = [[m.NewBoolVar(f"x{i}_{r}") for r in range(N_RATERS)] for i in range(n)]
    for i in range(n):
        m.Add(sum(x[i]) == PER_ITEM)
    loads = []
    for r in range(N_RATERS):
        m.Add(sum(x[i][r] for i in range(n)) == per_rater)
        load = m.NewIntVar(0, total_w, f"L{r}")
        m.Add(load == sum(w[i] * x[i][r] for i in range(n)))
        loads.append(load)
    for r in range(N_RATERS - 1):  # symmetry breaking, slots sorted by load
        m.Add(loads[r] <= loads[r + 1])
    for r1 in range(N_RATERS):
        for r2 in range(r1 + 1, N_RATERS):
            both = []
            for i in range(n):
                b = m.NewBoolVar(f"b{i}_{r1}_{r2}")
                m.AddMultiplicationEquality(b, [x[i][r1], x[i][r2]])
                both.append(b)
            m.Add(sum(both) <= PAIR_CAP)
    dev = m.NewIntVar(0, total_w * N_RATERS, "dev")
    for r in range(N_RATERS):
        m.Add(dev >= N_RATERS * loads[r] - total_w)
        m.Add(dev >= total_w - N_RATERS * loads[r])
    m.Minimize(dev)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 600.0
    solver.parameters.num_search_workers = 8
    solver.parameters.random_seed = SOLVER_SEED
    t0 = time.time()
    status = solver.Solve(m)
    secs = time.time() - t0
    proof = {
        "status": solver.StatusName(status),
        "objective_scaled_dev": solver.ObjectiveValue() if status in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None,
        "best_objective_bound": solver.BestObjectiveBound() if status in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None,
        "wall_time_s": round(secs, 3),
        "solver_wall_time_s": round(solver.WallTime(), 3),
        "branches": solver.NumBranches(),
        "conflicts": solver.NumConflicts(),
        "workers": 8,
        "seed": SOLVER_SEED,
    }
    if status != cp_model.OPTIMAL:
        return None, proof
    assign = [[r for r in range(N_RATERS) if solver.Value(x[i][r])] for i in range(n)]
    return assign, proof


def greedy(w, pair_aware=False):
    """Longest item first to the least loaded raters with quota left.

    pair_aware additionally refuses a rater whose co-rating count with an
    already chosen rater for this item has reached PAIR_CAP.
    Returns (assign, completed)."""
    n = len(w)
    per_rater = n * PER_ITEM // N_RATERS
    loads = [0] * N_RATERS
    counts = [0] * N_RATERS
    pair_counts = Counter()
    assign = [None] * n
    for i in sorted(range(n), key=lambda i: -w[i]):
        chosen = []
        for _ in range(PER_ITEM):
            cand = [r for r in range(N_RATERS)
                    if counts[r] < per_rater and r not in chosen
                    and (not pair_aware or all(
                        pair_counts[tuple(sorted((r, c)))] < PAIR_CAP for c in chosen))]
            if not cand:
                return assign, False
            r = min(cand, key=lambda r: (counts[r], loads[r]))
            chosen.append(r)
        assign[i] = chosen
        for r in chosen:
            loads[r] += w[i]
            counts[r] += 1
        for a in range(len(chosen)):
            for b in range(a + 1, len(chosen)):
                pair_counts[tuple(sorted((chosen[a], chosen[b])))] += 1
    return assign, True


def stats(assign, w):
    loads = [0] * N_RATERS
    counts = [0] * N_RATERS
    pair_counts = Counter()
    for i, rs in enumerate(assign):
        for r in rs:
            loads[r] += w[i]
            counts[r] += 1
        for a in range(len(rs)):
            for b in range(a + 1, len(rs)):
                pair_counts[tuple(sorted((rs[a], rs[b])))] += 1
    all_pairs = [pair_counts.get((a, b), 0)
                 for a in range(N_RATERS) for b in range(a + 1, N_RATERS)]
    mean_load = sum(w) * PER_ITEM / N_RATERS
    return {
        "loads_sorted": sorted(loads),
        "counts_per_rater": sorted(counts),
        "mean_load_chars": round(mean_load, 2),
        "max_min_spread_chars": max(loads) - min(loads),
        "max_dev_from_mean_chars": round(max(abs(v - mean_load) for v in loads), 2),
        "load_sd_chars": round(statistics.pstdev(loads), 2),
        "max_pair_co_ratings": max(all_pairs),
        "mean_pair_co_ratings": round(sum(all_pairs) / len(all_pairs), 3),
        "pair_count_distribution": {str(k): v for k, v in sorted(Counter(all_pairs).items())},
        "pairs_over_cap": sum(1 for v in all_pairs if v > PAIR_CAP),
    }


def make_codes(rng, prefix, count, length=6):
    alphabet = "".join(c for c in string.ascii_uppercase + string.digits
                       if c not in "0O1IL")
    codes = set()
    while len(codes) < count:
        codes.add(prefix + "-" + "".join(rng.choice(alphabet) for _ in range(length)))
    return sorted(codes)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--map-out", default=str(
        Path.home() / "workspace/private-ortools-assignment/ortools-assignment-map-local.json"))
    args = ap.parse_args()
    map_path = Path(args.map_out).resolve()
    if HERE in map_path.parents or map_path.parent == HERE:
        sys.exit("refusing to write the code map inside the article directory")

    items = json.loads((HERE / "human-eval-v2-app/items.json").read_text())
    assert len(items) == 64
    blind_ids = [it["blind_id"] for it in items]
    assert len(set(blind_ids)) == 64
    w = [len(it["question"]) + len(it["answer"]) for it in items]

    assign, proof = solve_assignment(w)
    print(json.dumps(proof, indent=1))
    if assign is None:
        sys.exit(f"solver did not prove OPTIMAL: {proof['status']}")
    opt = stats(assign, w)

    g_assign, g_done = greedy(w, pair_aware=False)
    g_stats = stats(g_assign, w) if g_done else None
    gp_assign, gp_done = greedy(w, pair_aware=True)
    gp_stats = stats(gp_assign, w) if gp_done else None

    # Blind codes. The seed lives only in the local map, never in outputs.
    seed = os.environ.get("ORTOOLS_ASSIGNMENT_SEED") or secrets.token_hex(16)
    rng = random.Random(seed)
    rater_codes = make_codes(rng, "R", N_RATERS)
    rng.shuffle(rater_codes)  # code order must not reveal load-sorted slot
    assignment_codes = make_codes(rng, "A", len(items) * PER_ITEM)
    rng.shuffle(assignment_codes)

    rows = []
    code_iter = iter(assignment_codes)
    per_rater_items = [[] for _ in range(N_RATERS)]
    for i, rs in enumerate(assign):
        for r in rs:
            per_rater_items[r].append(blind_ids[i])
    map_rows = []
    for r in range(N_RATERS):
        order = per_rater_items[r][:]
        rng.shuffle(order)  # presentation order, not load order
        for pos, bid in enumerate(order, 1):
            code = next(code_iter)
            rows.append({"rater_code": rater_codes[r], "position": pos,
                         "assignment_code": code, "blind_id": bid})
            map_rows.append({"assignment_code": code, "rater_code": rater_codes[r],
                             "rater_slot": r + 1, "position": pos, "blind_id": bid})
    rows.sort(key=lambda d: (d["rater_code"], d["position"]))

    # Independent verification of the public rows against every constraint.
    assert len(rows) == 192
    assert Counter(d["blind_id"] for d in rows).most_common(1)[0][1] == PER_ITEM
    assert all(v == PER_ITEM for v in Counter(d["blind_id"] for d in rows).values())
    assert all(v == 16 for v in Counter(d["rater_code"] for d in rows).values())
    assert len({d["assignment_code"] for d in rows}) == 192
    assert opt["max_pair_co_ratings"] <= PAIR_CAP and opt["pairs_over_cap"] == 0

    csv_path = HERE / "ortools-assignment-blind.csv"
    with csv_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["rater_code", "position",
                                               "assignment_code", "blind_id"])
        writer.writeheader()
        writer.writerows(rows)
    csv_sha = hashlib.sha256(csv_path.read_bytes()).hexdigest()
    csv_text = csv_path.read_text().lower()
    for forbidden in ("research", "persona", "prose", "generic",
                      "averitec", "freshqa"):
        assert forbidden not in csv_text, forbidden

    map_path.parent.mkdir(parents=True, exist_ok=True)
    map_doc = {
        "warning": "LOCAL ONLY. Links blind codes to internal rater slots. "
                   "Do not publish with the article. Contains no arm names; "
                   "the sealed arm/gold map was not read or reconstructed.",
        "code_seed": seed,
        "solver_seed": SOLVER_SEED,
        "blind_csv_sha256": csv_sha,
        "rater_code_to_slot": {rater_codes[r]: r + 1 for r in range(N_RATERS)},
        "assignments": sorted(map_rows, key=lambda d: d["assignment_code"]),
    }
    map_path.write_text(json.dumps(map_doc, indent=1))
    os.chmod(map_path, 0o600)

    raw = {"n_items": 64, "n_raters": N_RATERS, "per_item": PER_ITEM,
           "per_rater": 16, "total_ratings": 192, "pair_cap": PAIR_CAP,
           "proof": proof, "cpsat": opt,
           "greedy": g_stats, "greedy_completed": g_done,
           "greedy_pair_aware": gp_stats, "greedy_pair_aware_completed": gp_done,
           "blind_csv": csv_path.name, "blind_csv_sha256": csv_sha,
           "blind_csv_rows": len(rows)}
    (HERE / "ortools-assignment-raw.json").write_text(json.dumps(raw, indent=1))
    write_results(raw)
    print(json.dumps(raw, indent=1))
    print(f"map written outside article dir: {map_path}")


def write_results(raw):
    p, o, g, gp = raw["proof"], raw["cpsat"], raw["greedy"], raw["greedy_pair_aware"]
    gp_en = (f"| greedy, pair-cap aware | {gp['max_min_spread_chars']} | "
             f"{gp['max_dev_from_mean_chars']} | {gp['max_pair_co_ratings']} | "
             f"{gp['pairs_over_cap']} |" if gp else
             "| greedy, pair-cap aware | did not complete | - | - | - |")
    gp_pl = (f"| zachłanna, z limitem par | {gp['max_min_spread_chars']} | "
             f"{gp['max_dev_from_mean_chars']} | {gp['max_pair_co_ratings']} | "
             f"{gp['pairs_over_cap']} |" if gp else
             "| zachłanna, z limitem par | nie ukończyła przydziału | - | - | - |")
    en = f"""# OR-Tools CP-SAT rater assignment, blind human-eval v2 survey, 2026-12-31

Actual assignment, not only a design model: the 64 items of the v2 survey
(`human-eval-v2-app/items.json`, blind ids only) are assigned to 12 rater
slots, 16 items per rater, exactly 3 ratings per item, 192 ratings in
total, and any pair of raters co-rates at most 4 items. Reading load is
question plus answer characters, mean {o['mean_load_chars']} per rater.
Objective: minimise the largest deviation of a rater load from the mean.

## Proof

Solver OR-Tools 9.15.6755 CP-SAT, 8 workers, seed {p['seed']}, run as
`./ortools-venv/bin/python ortools-assignment.py`. Status **{p['status']}**:
scaled objective {p['objective_scaled_dev']:.0f} equals best objective bound
{p['best_objective_bound']:.0f}, so no assignment satisfying every constraint
has a smaller maximum load deviation. Wall time {p['wall_time_s']} s,
{p['branches']} branches, {p['conflicts']} conflicts. OPTIMAL is a statement
about this model, not about rating quality.

## Result and greedy comparison

| method | load spread, chars | max deviation, chars | max pair co-ratings | pairs over cap 4 |
|---|---:|---:|---:|---:|
| CP-SAT optimal | {o['max_min_spread_chars']} | {o['max_dev_from_mean_chars']} | {o['max_pair_co_ratings']} | {o['pairs_over_cap']} |
| greedy, longest first | {g['max_min_spread_chars']} | {g['max_dev_from_mean_chars']} | {g['max_pair_co_ratings']} | {g['pairs_over_cap']} |
{gp_en}

CP-SAT rater loads, sorted: {o['loads_sorted']}. Load standard deviation
{o['load_sd_chars']} chars against greedy {g['load_sd_chars']} chars.
Pair co-rating distribution over the 66 rater pairs, count of pairs by
shared items: {o['pair_count_distribution']}, mean
{o['mean_pair_co_ratings']} shared items per pair. Plain greedy balances
load almost as well but concentrates co-ratings far beyond the cap, so it
is not a feasible assignment under the stated constraints; the pair cap is
the constraint greedy cannot see.

## Blind codes and files

`ortools-assignment-blind.csv` is the public assignment file: 192 rows,
columns rater_code, position, assignment_code, blind_id. It contains no
arm names, no task ids and no dataset names, checked by assertion in the
script. Each rater gets one rater code and 16 assignment codes in shuffled
presentation order. SHA-256 of the CSV: `{raw['blind_csv_sha256']}`.
The map linking codes to internal rater slots and the code seed is kept in
a separate local file outside the article directory and is not published;
the script refuses to write it inside this directory.

## Limits, stated plainly

Arm balance per rater is not enforced and not verified: the arm and gold
maps stay sealed in deployment environment variables, were not read and
were not reconstructed for this assignment, so a rater's 16 items could in
principle skew towards one arm. Enforcing 4 items per arm per rater would
require unsealing that map into the solver. Reading load is a proxy, not
difficulty. Codes do not prove that 12 codes are 12 different people, and
this assignment has not been distributed: independent human ratings of
these items are still zero. No manuscript file was edited and nothing was
pushed by this tranche.
"""
    pl = f"""# Przydział oceniających CP-SAT, ślepa ankieta human-eval v2, 2026-12-31

Rzeczywisty przydział, nie tylko model projektowy: 64 pozycje ankiety v2
(`human-eval-v2-app/items.json`, tylko ślepe identyfikatory) są przydzielone
do 12 slotów oceniających, po 16 pozycji na osobę, dokładnie 3 oceny na
pozycję, 192 oceny razem, a każda para oceniających wspólnie ocenia
najwyżej 4 pozycje. Obciążenie czytania to znaki pytania i odpowiedzi,
średnio {o['mean_load_chars']} na osobę. Cel: minimalizacja największego
odchylenia obciążenia od średniej.

## Dowód

Solver OR-Tools 9.15.6755 CP-SAT, 8 wątków, ziarno {p['seed']}, uruchomiony
jako `./ortools-venv/bin/python ortools-assignment.py`. Status
**{p['status']}**: przeskalowana funkcja celu {p['objective_scaled_dev']:.0f}
równa się najlepszemu ograniczeniu {p['best_objective_bound']:.0f}, więc żaden
przydział spełniający wszystkie ograniczenia nie ma mniejszego maksymalnego
odchylenia obciążenia. Czas {p['wall_time_s']} s, {p['branches']} gałęzi,
{p['conflicts']} konfliktów. OPTIMAL jest twierdzeniem o tym modelu, nie
o jakości ocen.

## Wynik i porównanie z metodą zachłanną

| metoda | rozstęp obciążenia, znaki | maks. odchylenie, znaki | maks. wspólne oceny pary | pary ponad limit 4 |
|---|---:|---:|---:|---:|
| CP-SAT optimum | {o['max_min_spread_chars']} | {o['max_dev_from_mean_chars']} | {o['max_pair_co_ratings']} | {o['pairs_over_cap']} |
| zachłanna, najdłuższe najpierw | {g['max_min_spread_chars']} | {g['max_dev_from_mean_chars']} | {g['max_pair_co_ratings']} | {g['pairs_over_cap']} |
{gp_pl}

Obciążenia oceniających CP-SAT, posortowane: {o['loads_sorted']}.
Odchylenie standardowe obciążenia {o['load_sd_chars']} znaków wobec
{g['load_sd_chars']} znaków dla metody zachłannej. Rozkład wspólnych ocen
dla 66 par, liczba par według wspólnych pozycji:
{o['pair_count_distribution']}, średnio {o['mean_pair_co_ratings']} wspólnych
pozycji na parę. Zwykła metoda zachłanna równoważy obciążenie prawie tak
samo dobrze, ale koncentruje wspólne oceny daleko ponad limit, więc nie
jest dopuszczalnym przydziałem przy podanych ograniczeniach; limit par
jest ograniczeniem, którego metoda zachłanna nie widzi.

## Ślepe kody i pliki

`ortools-assignment-blind.csv` jest publicznym plikiem przydziału: 192
wiersze, kolumny rater_code, position, assignment_code, blind_id. Nie
zawiera nazw ramion, identyfikatorów zadań ani nazw zbiorów, co sprawdza
asercja w skrypcie. Każda osoba oceniająca dostaje jeden kod oceniającego
i 16 kodów przydziału w wymieszanej kolejności prezentacji. SHA-256 pliku
CSV: `{raw['blind_csv_sha256']}`. Mapa łącząca kody z wewnętrznymi slotami
oceniających oraz ziarno kodów jest trzymana w osobnym pliku lokalnym poza
katalogiem artykułu i nie jest publikowana; skrypt odmawia zapisania jej
w tym katalogu.

## Granice, wprost

Balans ramion na osobę nie jest wymuszony ani zweryfikowany: mapy ramion
i złota pozostają zapieczętowane w zmiennych środowiskowych wdrożenia, nie
zostały odczytane ani odtworzone na potrzeby tego przydziału, więc 16
pozycji jednej osoby mogłoby w zasadzie przechylać się ku jednemu ramieniu.
Wymuszenie 4 pozycji z każdego ramienia na osobę wymagałoby odpieczętowania
tej mapy do solvera. Obciążenie czytania jest przybliżeniem, nie trudnością.
Kody nie dowodzą, że 12 kodów to 12 różnych osób, a przydział nie został
jeszcze rozesłany: niezależnych ocen ludzkich tych pozycji nadal jest zero.
Ta transza nie edytowała żadnego manuskryptu i nic nie wypchnęła.
"""
    (HERE / "ortools-assignment-results.md").write_text(en)
    (HERE / "ortools-assignment-results-pl.md").write_text(pl)


if __name__ == "__main__":
    main()
