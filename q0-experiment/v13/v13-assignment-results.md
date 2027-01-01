# OR-Tools CP-SAT rater assignment simulation, protocol v13, 2026-12-31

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
259.14 chars); simulated lengths have mean
254.59 chars, sd 167.6, range
42 to 582, mean load
19858.375 chars per rater. That length population is an
assumption: v13 records may be longer, and only the balance objective
depends on lengths, not the combinatorial constraints.

## Proof

Solver OR-Tools 9.15.6755 CP-SAT, 8 workers, seed 20261231,
time limit 300 s, run as
`../../ortools-venv/bin/python v13-assignment-simulation.py` from this
folder. Status **OPTIMAL**: scaled objective
10 equals best objective bound
10, a maximum load deviation of
0.625 chars and a load spread of
1 char. Wall time 19.078 s,
244223 branches, 0 conflicts. Construction and
proof are separate: the hint came from randomised constraint-aware
greedy plus swap local search, and the model carries the valid
redundant bound dev at least 10
because the largest load is at least the ceiling of the mean load.
Objective meeting that bound is the optimality proof: no assignment
satisfying every constraint balances load better, for these simulated
lengths. OPTIMAL is a statement about this model, not about rating
quality, and the bound argument does not show CP-SAT search alone
would find this assignment unaided.

## Result and greedy comparison

| method | feasible | load spread, chars | max deviation, chars | max pair co-ratings | pairs over cap 8 | both-arms violations |
|---|---|---:|---:|---:|---:|---:|
| CP-SAT, hinted | yes | 1 | 0.625 | 8 | 0 | 0 |
| greedy, longest first, quota only | no | 22 | 13.375 | 78 | 8 | 68 |
| greedy, constraint-aware, deterministic | no, dead end after 623 of 624 records | - | - | - | - | - |
| greedy, constraint-aware, best of 200 randomised restarts (120 completed) | yes | 80 | 41.375 | 8 | 0 | 0 |

CP-SAT rater loads, sorted: [19858, 19858, 19858, 19858, 19858, 19858, 19858, 19858, 19858, 19858, 19859, 19859, 19859, 19859, 19859, 19859]. Load sd
0.484 chars against 22.795 chars for the
best randomised greedy. Pair co-rating distribution over the 120
rater pairs, count of pairs by shared records:
{'1': 1, '2': 6, '3': 15, '4': 20, '5': 26, '6': 18, '7': 24, '8': 10}, mean 5.2 shared
records per pair. Arm counts per rater in the simulation, sorted, not
enforced in the solver: [31, 36, 36, 37, 38, 38, 39, 39, 39, 39, 40, 41, 41, 42, 43, 45] records of
one arm out of 78, against a balanced 39, so rater severity is partly confounded with arm for the paired-difference estimand until the frozen design bounds imbalance per rater or pre-specifies a rater-effect adjustment or sensitivity analysis; reporting counts after unblinding alone does not remove that confounding. Plain greedy balances load well only by collapsing
onto fixed rater pairs and breaking the both-arms ban; deterministic
constraint-aware greedy dead-ends; randomised restarts find feasible
assignments but balance load about 66 times worse than the
hinted CP-SAT result. The pair cap and the ban are the constraints
greedy cannot see ahead.

Sensitivity, greedy plus local search only, no CP-SAT: bootstrap with
a second seed completed 128 of 200
restarts and reached load spread
3 chars, max pair
8, ban violations
0; uniform lengths
200 to 2000 chars completed 139 of 200
restarts and reached load spread
3 chars, max pair
8, ban violations
0. Feasibility at
this scale is not an artefact of one length draw.

## Files and limits, stated plainly

`v13-assignment-simulated.csv` holds the simulated assignment: 1248
rows, rater slot, shuffled position, simulated blind record id,
simulated blind task-pair id and length. The task-pair id is what the
both-arms ban needs in the solver input; it does not reveal which
record is which arm. SHA-256: `8584511888c504a23f98e4b3fb5bced570820da7ee1c468300e6136f723b7bf3`.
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
