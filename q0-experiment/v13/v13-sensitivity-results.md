# v13 schedule interaction sensitivity: onboarding x coordinators x minutes per label, 2026-12-31

Tranche 13, the final sensitivity for the v13 rater schedule. Section 18
tested single changes and named the gap: interactions were not tested.
This closes that gap on the same model, with no new level invented.
Full factorial over the levels already used one at a time: onboarding
30, 60 and 120 minutes per rater, 1 or 2 onboarding coordinators, and
2, 4 and 6 minutes per label. That is 18 cells, each re-solved with
CP-SAT (OR-Tools 9.15.6755, 8 workers, seed 20261231)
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
True.

## Grid

| onboarding min | coordinators | min per label | status | makespan h | last onboarding h | paid rater hours | coordinator onboarding hours |
|---:|---:|---:|---|---:|---:|---:|---:|
| 30 | 1 | 2 | OPTIMAL | 43.60 | 20.50 | 49.60 | 8.00 |
| 30 | 1 | 4 | OPTIMAL | 46.20 | 20.50 | 91.20 | 8.00 |
| 30 | 1 | 6 | OPTIMAL | 48.80 | 20.50 | 132.80 | 8.00 |
| 30 | 2 | 2 | OPTIMAL | 43.60 | 20.50 | 49.60 | 8.00 |
| 30 | 2 | 4 | OPTIMAL | 46.20 | 20.50 | 91.20 | 8.00 |
| 30 | 2 | 6 | OPTIMAL | 48.80 | 20.50 | 132.80 | 8.00 |
| 60 | 1 | 2 | OPTIMAL | 43.60 | 21.00 | 57.60 | 16.00 |
| 60 | 1 | 4 | OPTIMAL | 46.20 | 21.00 | 99.20 | 16.00 |
| 60 | 1 | 6 | OPTIMAL | 48.80 | 21.00 | 140.80 | 16.00 |
| 60 | 2 | 2 | OPTIMAL | 43.60 | 21.00 | 57.60 | 16.00 |
| 60 | 2 | 4 | OPTIMAL | 46.20 | 21.00 | 99.20 | 16.00 |
| 60 | 2 | 6 | OPTIMAL | 48.80 | 21.00 | 140.80 | 16.00 |
| 120 | 1 | 2 | INFEASIBLE | - | - | 73.60 | 32.00 |
| 120 | 1 | 4 | INFEASIBLE | - | - | 115.20 | 32.00 |
| 120 | 1 | 6 | INFEASIBLE | - | - | 156.80 | 32.00 |
| 120 | 2 | 2 | OPTIMAL | 43.60 | 22.00 | 73.60 | 32.00 |
| 120 | 2 | 4 | OPTIMAL | 46.20 | 22.00 | 115.20 | 32.00 |
| 120 | 2 | 6 | OPTIMAL | 48.80 | 22.00 | 156.80 | 32.00 |

Status count over the 18 cells: 15 OPTIMAL, 3 INFEASIBLE.
Every feasible cell is proved OPTIMAL, none is left at FEASIBLE, and
every infeasible cell is proved INFEASIBLE, so no cell outcome is a
search failure or a time limit artefact. Objective equals best bound in
every OPTIMAL cell; the raw JSON carries objective, bound, wall time,
branches and conflicts per cell.

## Reading the interactions

The only infeasible corner is 120 minute onboarding with 1 coordinator,
at all three minutes-per-label levels: INFEASIBLE, INFEASIBLE, INFEASIBLE. That is
arithmetic before it is scheduling: 16 raters times 2 coordinator hours
is 32 coordinator hours against a 24 hour recruitment window, so
minutes per label cannot rescue it and cannot worsen it. A second
coordinator rescues exactly that corner and nothing else: at 120
minutes with 2 coordinators all three cells are OPTIMAL, makespan
43.60 h at 2 minutes per label,
46.20 h at 4 and
48.80 h at 6, with the last onboarding at
h 22.00 in the 4 minute cell.
Where the single-coordinator cell is already feasible, the second
coordinator changes the makespan by 0.00 h at
30 minute onboarding and 0.00 h at 60 minutes, both
at 4 minutes per label, and by the same amounts at 2 and 6 minutes.
So the coordinator interaction is a feasibility switch at the
120 minute corner, not a speed lever anywhere in this grid.

Minutes per label move the makespan in every feasible row, and by the
same amount regardless of onboarding or coordinator count: going from
2 to 6 minutes per label adds exactly 5.20 h in every feasible onboarding and
coordinator combination, since the minimum and maximum of that
effect over the grid are both 5.20 h. There is no interaction to exploit there; rating load
and onboarding load sit in separate phases of this model, recruitment
h 4-28 and rating h 28-76, so they cannot trade against each other.
Onboarding length itself, where feasible, does not move the makespan:
30 to 60 minutes changes it by 0.00 h at
1 coordinator and 4 minutes per label, and 60 to 120 minutes at
2 coordinators changes it by 0.00 h.
Onboarding binds through feasibility and through paid time, not
through the makespan, because the rating phase start at h 28 and the
synthetic rating windows absorb the difference.

Paid rater time is schedule-invariant inside every cell and moves only
with the levels: from 49.60 h
at 30 minute onboarding and 2 minutes per label to
156.80 h at 120 minutes and
6 minutes per label, with the base cell at
99.20 h. Coordinator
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
