# OR-Tools CP-SAT rater assignment, blind human-eval v2 survey, 2026-12-31

Actual assignment, not only a design model: the 64 items of the v2 survey
(`human-eval-v2-app/items.json`, blind ids only) are assigned to 12 rater
slots, 16 items per rater, exactly 3 ratings per item, 192 ratings in
total, and any pair of raters co-rates at most 4 items. Reading load is
question plus answer characters, mean 4146.25 per rater.
Objective: minimise the largest deviation of a rater load from the mean.

## Proof

Solver OR-Tools 9.15.6755 CP-SAT, 8 workers, seed 20261231, run as
`./ortools-venv/bin/python ortools-assignment.py`. Status **OPTIMAL**:
scaled objective 9 equals best objective bound
9, so no assignment satisfying every constraint
has a smaller maximum load deviation. Wall time 478.694 s,
65800 branches, 18329 conflicts. OPTIMAL is a statement
about this model, not about rating quality.

## Result and greedy comparison

| method | load spread, chars | max deviation, chars | max pair co-ratings | pairs over cap 4 |
|---|---:|---:|---:|---:|
| CP-SAT optimal | 1 | 0.75 | 4 | 0 |
| greedy, longest first | 46 | 34.25 | 16 | 12 |
| greedy, pair-cap aware | did not complete | - | - | - |

CP-SAT rater loads, sorted: [4146, 4146, 4146, 4146, 4146, 4146, 4146, 4146, 4146, 4147, 4147, 4147]. Load standard deviation
0.43 chars against greedy 19.78 chars.
Pair co-rating distribution over the 66 rater pairs, count of pairs by
shared items: {'0': 1, '1': 8, '2': 12, '3': 20, '4': 25}, mean
2.909 shared items per pair. Plain greedy balances
load almost as well but concentrates co-ratings far beyond the cap, so it
is not a feasible assignment under the stated constraints; the pair cap is
the constraint greedy cannot see.

## Blind codes and files

`ortools-assignment-blind.csv` is the public assignment file: 192 rows,
columns rater_code, position, assignment_code, blind_id. It contains no
arm names, no task ids and no dataset names, checked by assertion in the
script. Each rater gets one rater code and 16 assignment codes in shuffled
presentation order. SHA-256 of the CSV: `0b6dbc16f0dff44867ec5e0c487ea3d3154faff5c60d0eb0abe6dc6a1b29fd0e`.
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
