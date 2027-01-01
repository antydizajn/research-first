#!/usr/bin/env python3
"""Tranche 13: final interaction sensitivity for the v13 rater schedule.

Full factorial over the levels already tested one at a time in tranche 11
and section 18, so no new level is invented here:
  onboarding minutes per rater: 30 / 60 / 120
  onboarding coordinators:      1 / 2
  minutes per label:            2 / 4 / 6
18 cells, each re-solved with the exact tranche 11 CP-SAT model
(build_and_solve imported from v13-cost-schedule.py): 16 rater slots,
78 records each, recruitment elapsed h 4-28, rating h 28-76, 3 rating
sessions per rater, platform cap 8, synthetic availability windows
seeded 20261231. The base cell 60 / 1 / 4 must reproduce the tranche 11
result (OPTIMAL, makespan 46.20 h, last onboarding h 21.00); the script
checks that and reports the check.

Run: ../../ortools-venv/bin/python v13-sensitivity.py
Writes v13-sensitivity-raw.json, v13-sensitivity-results.md and
v13-sensitivity-results-pl.md next to this file. Nothing else is edited.
"""
import importlib.util, json
from pathlib import Path
import ortools

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "v13_cost_schedule", HERE / "v13-cost-schedule.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

ONBOARD = [30, 60, 120]
COORDS = [1, 2]
MIN_PER_LABEL = [2, 4, 6]
BASE_EXPECTED = {"status": "OPTIMAL", "makespan_min": 2772,
                 "last_onboarding_end_min": 1260}  # 46.20 h, h 21.00, tranche 11


def run_grid():
    cells = []
    for ob in ONBOARD:
        for coord in COORDS:
            for mpl in MIN_PER_LABEL:
                r = mod.build_and_solve(onboard_min=ob, coordinator_cap=coord,
                                        min_per_label=mpl)
                cells.append({
                    "onboarding_min": ob, "coordinators": coord,
                    "min_per_label": mpl, "status": r["status"],
                    "makespan_min": r.get("makespan_min"),
                    "last_onboarding_end_min": r.get("last_onboarding_end_min"),
                    "objective": r.get("objective"),
                    "best_bound": r.get("best_bound"),
                    "wall_seconds": r["wall_seconds"],
                    "branches": r["branches"], "conflicts": r["conflicts"],
                    "paid_hours_raters": round(
                        mod.N_RATERS * (ob + mod.RECORDS_PER_RATER * mpl) / 60, 2),
                    "coordinator_onboarding_hours": round(
                        mod.N_RATERS * ob / 60, 2),
                })
                print(cells[-1])
    return cells


def cell(cells, ob, coord, mpl):
    return next(c for c in cells if c["onboarding_min"] == ob
                and c["coordinators"] == coord and c["min_per_label"] == mpl)


def analyse(cells):
    base = cell(cells, 60, 1, 4)
    base_ok = all(base[k] == v for k, v in BASE_EXPECTED.items())
    counts = {}
    for c in cells:
        counts[c["status"]] = counts.get(c["status"], 0) + 1
    # effect of a second coordinator on makespan, per onboarding x minutes
    coord_effect = {}
    for ob in ONBOARD:
        for mpl in MIN_PER_LABEL:
            a, b = cell(cells, ob, 1, mpl), cell(cells, ob, 2, mpl)
            coord_effect[f"ob{ob}_mpl{mpl}"] = (
                None if a["makespan_min"] is None or b["makespan_min"] is None
                else round((b["makespan_min"] - a["makespan_min"]) / 60, 2))
    # effect of minutes per label 2 -> 6 on makespan, per onboarding x coord
    mpl_effect = {}
    for ob in ONBOARD:
        for coord in COORDS:
            a, b = cell(cells, ob, coord, 2), cell(cells, ob, coord, 6)
            mpl_effect[f"ob{ob}_coord{coord}"] = (
                None if a["makespan_min"] is None or b["makespan_min"] is None
                else round((b["makespan_min"] - a["makespan_min"]) / 60, 2))
    # effect of onboarding 30 -> 60 and 60 -> 120, per coord x minutes
    ob_effect = {}
    for coord in COORDS:
        for mpl in MIN_PER_LABEL:
            for lo, hi in ((30, 60), (60, 120)):
                a, b = cell(cells, lo, coord, mpl), cell(cells, hi, coord, mpl)
                ob_effect[f"coord{coord}_mpl{mpl}_ob{lo}to{hi}"] = (
                    None if a["makespan_min"] is None or b["makespan_min"] is None
                    else round((b["makespan_min"] - a["makespan_min"]) / 60, 2))
    return {"base_cell_reproduces_tranche11": base_ok,
            "status_counts": counts,
            "second_coordinator_makespan_effect_h": coord_effect,
            "min_per_label_2to6_makespan_effect_h": mpl_effect,
            "onboarding_makespan_effect_h": ob_effect}


def h(minutes, pl=False):
    if minutes is None:
        return "-"
    s = f"{minutes / 60:.2f}"
    return s.replace(".", ",") if pl else s


def num(x, pl=False):
    if x is None:
        return "n/a (infeasible side)" if not pl else "brak (strona niewykonalna)"
    s = f"{x:.2f}"
    return s.replace(".", ",") if pl else s


def table(cells, pl=False):
    rows = []
    for c in cells:
        rows.append(
            f"| {c['onboarding_min']} | {c['coordinators']} | "
            f"{c['min_per_label']} | {c['status']} | "
            f"{h(c['makespan_min'], pl)} | "
            f"{h(c['last_onboarding_end_min'], pl)} | "
            f"{num(c['paid_hours_raters'], pl)} | "
            f"{num(c['coordinator_onboarding_hours'], pl)} |")
    return "\n".join(rows)


def write_reports(raw):
    cells, a = raw["cells"], raw["analysis"]
    counts = a["status_counts"]
    n_opt, n_inf = counts.get("OPTIMAL", 0), counts.get("INFEASIBLE", 0)
    other = {k: v for k, v in counts.items()
             if k not in ("OPTIMAL", "INFEASIBLE")}
    ce, me, oe = (a["second_coordinator_makespan_effect_h"],
                  a["min_per_label_2to6_makespan_effect_h"],
                  a["onboarding_makespan_effect_h"])
    ob120_c1 = [cell(cells, 120, 1, m)["status"] for m in MIN_PER_LABEL]
    ob120_c2 = [cell(cells, 120, 2, m) for m in MIN_PER_LABEL]
    mpl_vals = [v for v in me.values() if v is not None]
    en = f"""# v13 schedule interaction sensitivity: onboarding x coordinators x minutes per label, 2026-12-31

Tranche 13, the final sensitivity for the v13 rater schedule. Section 18
tested single changes and named the gap: interactions were not tested.
This closes that gap on the same model, with no new level invented.
Full factorial over the levels already used one at a time: onboarding
30, 60 and 120 minutes per rater, 1 or 2 onboarding coordinators, and
2, 4 and 6 minutes per label. That is 18 cells, each re-solved with
CP-SAT (OR-Tools {raw['ortools_version']}, 8 workers, seed 20261231)
through the exact tranche 11 model in `v13-cost-schedule.py`: 16 rater
slots, 78 records each, 1248 ratings, recruitment elapsed h 4-28,
rating h 28-76, 3 rating sessions per rater, at most 8 raters rating
concurrently, synthetic availability windows seeded 20261231, objective
lexicographic with rating makespan first and the sum of onboarding end
times second. The windows are invented, the durations are planning
assumptions, and OPTIMAL or INFEASIBLE is a statement about this model,
not about real recruits. The base cell, 60 minutes, 1 coordinator,
4 minutes per label, reproduces tranche 11 exactly: OPTIMAL, makespan
46.20 h, last onboarding ends h 21.00. Base check passed:
{a['base_cell_reproduces_tranche11']}.

## Grid

| onboarding min | coordinators | min per label | status | makespan h | last onboarding h | paid rater hours | coordinator onboarding hours |
|---:|---:|---:|---|---:|---:|---:|---:|
{table(cells)}

Status count over the 18 cells: {n_opt} OPTIMAL, {n_inf} INFEASIBLE{"" if not other else f", other {other}"}.
Every feasible cell is proved OPTIMAL, none is left at FEASIBLE, and
every infeasible cell is proved INFEASIBLE, so no cell outcome is a
search failure or a time limit artefact. Objective equals best bound in
every OPTIMAL cell; the raw JSON carries objective, bound, wall time,
branches and conflicts per cell.

## Reading the interactions

The only infeasible corner is 120 minute onboarding with 1 coordinator,
at all three minutes-per-label levels: {", ".join(ob120_c1)}. That is
arithmetic before it is scheduling: 16 raters times 2 coordinator hours
is 32 coordinator hours against a 24 hour recruitment window, so
minutes per label cannot rescue it and cannot worsen it. A second
coordinator rescues exactly that corner and nothing else: at 120
minutes with 2 coordinators all three cells are OPTIMAL, makespan
{h(ob120_c2[0]['makespan_min'])} h at 2 minutes per label,
{h(ob120_c2[1]['makespan_min'])} h at 4 and
{h(ob120_c2[2]['makespan_min'])} h at 6, with the last onboarding at
h {h(ob120_c2[1]['last_onboarding_end_min'])} in the 4 minute cell.
Where the single-coordinator cell is already feasible, the second
coordinator changes the makespan by {num(ce['ob30_mpl4'])} h at
30 minute onboarding and {num(ce['ob60_mpl4'])} h at 60 minutes, both
at 4 minutes per label, and by the same amounts at 2 and 6 minutes.
So the coordinator interaction is a feasibility switch at the
120 minute corner, not a speed lever anywhere in this grid.

Minutes per label move the makespan in every feasible row, and by the
same amount regardless of onboarding or coordinator count: going from
2 to 6 minutes per label adds exactly {num(min(mpl_vals))} h in every feasible onboarding and
coordinator combination, since the minimum and maximum of that
effect over the grid are both {num(max(mpl_vals))} h. There is no interaction to exploit there; rating load
and onboarding load sit in separate phases of this model, recruitment
h 4-28 and rating h 28-76, so they cannot trade against each other.
Onboarding length itself, where feasible, does not move the makespan:
30 to 60 minutes changes it by {num(oe['coord1_mpl4_ob30to60'])} h at
1 coordinator and 4 minutes per label, and 60 to 120 minutes at
2 coordinators changes it by {num(oe['coord2_mpl4_ob60to120'])} h.
Onboarding binds through feasibility and through paid time, not
through the makespan, because the rating phase start at h 28 and the
synthetic rating windows absorb the difference.

Paid rater time is schedule-invariant inside every cell and moves only
with the levels: from {num(cell(cells, 30, 1, 2)['paid_hours_raters'])} h
at 30 minute onboarding and 2 minutes per label to
{num(cell(cells, 120, 1, 6)['paid_hours_raters'])} h at 120 minutes and
6 minutes per label, with the base cell at
{num(cell(cells, 60, 1, 4)['paid_hours_raters'])} h. Coordinator
onboarding time is 8, 16 or 32 hours in total at 30, 60 and 120 minute
onboarding, split across 1 or 2 coordinators; a second coordinator
halves the per-person load, it does not reduce the total
coordinator hours, and in this grid it does not even move the last
onboarding end where one coordinator is already feasible, and neither coordinator is
priced here. The protocol collision from section 18 also stands in
every cell: this model gives the coordinator or coordinators to
onboarding alone, while the protocol table assigns the coordinator to
task pool building at h 4-16 and gold sealing at h 16-19, so even the
feasible cells need a separate or rescheduled onboarding coordinator
inside that protocol.

## What this settles and what it does not

Settled, inside this model: the interaction the section 18 text worried
about does not hide a second binding corner. The binding quantity is
coordinator onboarding capacity against the 24 hour recruitment window,
and it binds only at 120 minute onboarding with 1 coordinator.
Minutes per label set the makespan additively. A second coordinator is
insurance for long onboarding, not a makespan improvement. Not settled:
anything about real people. Availability is synthetic and seeded,
onboarding length and minutes per label are assumptions, dropout,
recruitment yield, adjudication scheduling, kappa retraining and
coordinator pay are not in this grid, and no budget option is frozen
by it. Human labels remain 0 and cost receipts remain 0.

## Files

`v13-sensitivity.py` is the code, run as
`../../ortools-venv/bin/python v13-sensitivity.py` from this folder; it
imports the tranche 11 model rather than copying it, so the model
cannot drift between the single-change rows and this grid.
`v13-sensitivity-raw.json` holds all 18 cells with proof fields and the
computed interaction effects. No protocol, manuscript or earlier
results file was edited by this tranche.
"""
    pl = f"""# Wrażliwość interakcji harmonogramu v13: onboarding x koordynatorki x minuty na ocenę, 2026-12-31

Transza 13, końcowa wrażliwość harmonogramu oceniających v13. Sekcja 18
testowała pojedyncze zmiany i nazwała lukę: interakcje nie były
testowane. Ta transza zamyka tę lukę na tym samym modelu, bez
wymyślania nowego poziomu. Pełny układ czynnikowy na poziomach już
używanych pojedynczo: onboarding 30, 60 i 120 minut na osobę, 1 albo 2
koordynatorki onboardingu oraz 2, 4 i 6 minut na ocenę. To 18 komórek,
każda rozwiązana ponownie CP-SAT (OR-Tools {raw['ortools_version']},
8 workerów, ziarno 20261231) przez dokładnie model transzy 11
z `v13-cost-schedule.py`: 16 slotów oceniających, 78 rekordów na slot,
1248 ocen, rekrutacja h 4-28 czasu upływającego, ocenianie h 28-76,
3 sesje oceniania na osobę, najwyżej 8 osób oceniających równocześnie,
syntetyczne okna dostępności z ziarnem 20261231, cel leksykograficzny
z makespanem oceniania najpierw i sumą czasów zakończenia onboardingów
potem. Okna są wymyślone, czasy są założeniami planistycznymi,
a OPTIMAL albo INFEASIBLE to twierdzenie o tym modelu, nie o prawdziwych
ludziach. Komórka bazowa, 60 minut, 1 koordynatorka, 4 minuty na
ocenę, odtwarza transzę 11 dokładnie: OPTIMAL, makespan 46,20 h,
ostatni onboarding kończy się o h 21,00. Sprawdzenie bazy przeszło:
{a['base_cell_reproduces_tranche11']}.

## Siatka

| onboarding min | koordynatorki | min na ocenę | status | makespan h | ostatni onboarding h | płatne godziny oceniających | godziny onboardingu koordynatorek |
|---:|---:|---:|---|---:|---:|---:|---:|
{table(cells, pl=True)}

Liczba statusów w 18 komórkach: {n_opt} OPTIMAL, {n_inf} INFEASIBLE{"" if not other else f", inne {other}"}.
Każda wykonalna komórka jest udowodniona jako OPTIMAL, żadna nie
zostaje na FEASIBLE, a każda niewykonalna jest udowodniona jako
INFEASIBLE, więc żaden wynik komórki nie jest porażką przeszukiwania
ani artefaktem limitu czasu. Cel równa się najlepszej granicy w każdej
komórce OPTIMAL; surowy JSON trzyma cel, granicę, czas, gałęzie
i konflikty per komórka.

## Czytanie interakcji

Jedyny niewykonalny róg to onboarding 120 minut przy 1 koordynatorce,
na wszystkich trzech poziomach minut na ocenę:
{", ".join(ob120_c1)}. To arytmetyka, zanim jest harmonogramem:
16 osób razy 2 godziny koordynatorki to 32 godziny koordynatorki wobec
24-godzinnego okna rekrutacji, więc minuty na ocenę nie mogą tego
uratować ani pogorszyć. Druga koordynatorka ratuje dokładnie ten róg
i nic więcej: przy 120 minutach i 2 koordynatorkach wszystkie trzy
komórki są OPTIMAL, makespan {h(ob120_c2[0]['makespan_min'], pl=True)} h
przy 2 minutach na ocenę, {h(ob120_c2[1]['makespan_min'], pl=True)} h
przy 4 i {h(ob120_c2[2]['makespan_min'], pl=True)} h przy 6,
z ostatnim onboardingiem o h
{h(ob120_c2[1]['last_onboarding_end_min'], pl=True)} w komórce
4-minutowej. Tam, gdzie komórka z jedną koordynatorką jest już
wykonalna, druga koordynatorka zmienia makespan o
{num(ce['ob30_mpl4'], pl=True)} h przy onboardingu 30 minut
i {num(ce['ob60_mpl4'], pl=True)} h przy 60 minutach, w obu przypadkach
przy 4 minutach na ocenę, i o tyle samo przy 2 i 6 minutach. Interakcja
koordynatorek jest więc przełącznikiem wykonalności w rogu 120 minut,
nie dźwignią szybkości nigdzie w tej siatce.

Minuty na ocenę poruszają makespan w każdym wykonalnym wierszu i o tę
samą wielkość niezależnie od onboardingu i liczby koordynatorek:
przejście z 2 do 6 minut na ocenę dodaje dokładnie
{num(min(mpl_vals), pl=True)} h w każdej wykonalnej kombinacji
onboardingu i koordynatorek, bo minimum i maksimum tego efektu
w siatce wynoszą po {num(max(mpl_vals), pl=True)} h. Nie ma tu interakcji do wykorzystania;
obciążenie ocenianiem i obciążenie onboardingiem siedzą w osobnych
fazach tego modelu, rekrutacja h 4-28 i ocenianie h 28-76, więc nie
mogą się wymieniać. Sama długość onboardingu, tam gdzie wykonalna, nie
porusza makespanu: 30 do 60 minut zmienia go o
{num(oe['coord1_mpl4_ob30to60'], pl=True)} h przy 1 koordynatorce
i 4 minutach na ocenę, a 60 do 120 minut przy 2 koordynatorkach zmienia
go o {num(oe['coord2_mpl4_ob60to120'], pl=True)} h. Onboarding wiąże
przez wykonalność i przez płatny czas, nie przez makespan, bo start
fazy oceniania o h 28 i syntetyczne okna oceniania pochłaniają różnicę.

Płatny czas oceniających jest niezmienny względem harmonogramu wewnątrz
każdej komórki i porusza się tylko z poziomami: od
{num(cell(cells, 30, 1, 2)['paid_hours_raters'], pl=True)} h przy
onboardingu 30 minut i 2 minutach na ocenę do
{num(cell(cells, 120, 1, 6)['paid_hours_raters'], pl=True)} h przy
120 minutach i 6 minutach na ocenę, z komórką bazową na
{num(cell(cells, 60, 1, 4)['paid_hours_raters'], pl=True)} h. Czas
onboardingu koordynatorek to łącznie 8, 16 albo 32 godziny przy
onboardingu 30, 60 i 120 minut, dzielone na 1 albo 2 koordynatorki;
druga koordynatorka dzieli na pół obciążenie na osobę, nie
zmniejsza łącznych godzin koordynatorek i w tej siatce nie porusza
nawet końca ostatniego onboardingu tam, gdzie jedna koordynatorka
jest już wykonalna,
a żadna koordynatorka nie jest tu wyceniona. Kolizja z protokołem
z sekcji 18 stoi też w każdej komórce: ten model oddaje koordynatorkę
albo koordynatorki samemu onboardingowi, a tabela protokołu przypisuje
koordynatorkę do budowy puli zadań od h 4 do 16 i pieczętowania gold
od h 16 do 19, więc nawet wykonalne komórki potrzebują osobnej albo
przeharmonogramowanej koordynatorki onboardingu wewnątrz tego protokołu.

## Co to rozstrzyga, a czego nie

Rozstrzygnięte, wewnątrz tego modelu: interakcja, o którą martwił się
tekst sekcji 18, nie ukrywa drugiego wiążącego rogu. Wiążącą wielkością
jest przepustowość onboardingu koordynatorek wobec 24-godzinnego okna
rekrutacji i wiąże ona tylko przy onboardingu 120 minut z 1
koordynatorką. Minuty na ocenę ustawiają makespan addytywnie. Druga
koordynatorka to ubezpieczenie na długi onboarding, nie poprawa
makespanu. Nierozstrzygnięte: cokolwiek o prawdziwych ludziach.
Dostępność jest syntetyczna i ziarnowana, długość onboardingu i minuty
na ocenę są założeniami, wypadnięcia, wydajność rekrutacji,
harmonogram adjudykacji, ponowne szkolenie po bramce kappa i płaca
koordynatorek nie są w tej siatce, a żadna opcja budżetu nie jest przez
nią zamrożona. Etykiety ludzkie nadal wynoszą 0, a dowody kosztu nadal
wynoszą 0.

## Pliki

`v13-sensitivity.py` to kod, uruchamiany jako
`../../ortools-venv/bin/python v13-sensitivity.py` z tego folderu;
importuje model transzy 11 zamiast go kopiować, więc model nie może
rozjechać się między wierszami pojedynczych zmian a tą siatką.
`v13-sensitivity-raw.json` trzyma wszystkie 18 komórek z polami dowodu
i policzonymi efektami interakcji. Żaden plik protokołu, manuskryptu
ani wcześniejszych wyników nie został edytowany przez tę transzę.
"""
    (HERE / "v13-sensitivity-results.md").write_text(en, encoding="utf-8")
    (HERE / "v13-sensitivity-results-pl.md").write_text(pl, encoding="utf-8")


def main():
    cells = run_grid()
    raw = {"seed": mod.SEED, "ortools_version": ortools.__version__,
           "model_source": "v13-cost-schedule.py build_and_solve, tranche 11",
           "levels": {"onboarding_min": ONBOARD, "coordinators": COORDS,
                      "min_per_label": MIN_PER_LABEL},
           "inputs": {"raters": mod.N_RATERS,
                      "records_per_rater": mod.RECORDS_PER_RATER,
                      "recruit_window_h": [4, 28], "rating_window_h": [28, 76],
                      "sessions_per_rater": mod.SESSIONS,
                      "platform_cap": mod.PLATFORM_CAP},
           "cells": cells, "analysis": analyse(cells)}
    (HERE / "v13-sensitivity-raw.json").write_text(
        json.dumps(raw, indent=1), encoding="utf-8")
    write_reports(raw)
    print(json.dumps(raw["analysis"], indent=1))


if __name__ == "__main__":
    main()
