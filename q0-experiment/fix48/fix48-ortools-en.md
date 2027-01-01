# fix48, tranche H: OR-Tools, mission schedule and evaluator assignment

Date: 2027-01-01, solver run at 03:36 CET. OR-Tools 9.15.6755 from
`ortools-venv/`, CP-SAT, 8 workers, seed 20270101. Script
`fix48-ortools.py`, sha256
`8bd75257519016640cb082cd569b259ec418e43786c0b94f021a094cbd3c0898`.
Raw results `fix48-ortools-results.json`, sha256
`d4e1bab88f9d301e261ae84cd09b824aa9d51bac9fcd78fc4441ea6160c5eb9d`.
Command: `./ortools-venv/bin/python fix48-ortools.py`, exit 0. The `ortools-venv/` environment is not in this repository; rerunning needs OR-Tools 9.15.6755 installed by the reader.
Independent validation of both models' constraints, checked
separately: PASS.

## Assumptions, stated plainly

Task durations are planning assumptions in minutes, not
measurements. Start anchor 03:35 CET, deadline 11:00 CET, horizon
445 minutes, 4 parallel tranche lanes, integration-class tasks by
one hand with no overlap. Assignment parameters are a planning
template, because the confirmatory design numbers belong to the
protocol tranche: 40 tasks times 2 arms is 80 masked items,
4 categories, 10 rater slots, 2 raters per item, 16 items per
rater, arm balance 8/8, category balance 4 each, no rater sees both
arms of one task. Assignment costs are deterministic and synthetic,
seed 20270101, and concern no real people. OPTIMAL proves
optimality w.r.t. these models and assumptions, nothing more.

## Schedule to 11:00, OPTIMAL

Status **OPTIMAL**: makespan 440 minutes equal to the best bound
440, so no schedule satisfying the constraints finishes earlier.
Finish 10:55 CET, slack to 11:00 only 5 minutes. That is the main
result: under these assumptions the plan fits the deadline with no
reserve for a second redteam iteration beyond the budgeted
45 minutes of fixes.

| Start | End | Min | Task |
|---|---|---:|---|
| 03:35 | 04:20 | 45 | MCP thinking and OR-Tools |
| 03:35 | 04:35 | 60 | measured cost and demand signals |
| 03:35 | 04:50 | 75 | ready-made label sets, calibration |
| 03:35 | 04:50 | 75 | interceptor, independent data |
| 04:20 | 05:50 | 90 | confirmatory protocol, freeze |
| 04:35 | 05:35 | 60 | scorer narrowed, tests |
| 04:50 | 05:50 | 60 | gate and registers, cited evidence |
| 05:50 | 06:20 | 30 | anchor outside the repo, live receipt |
| 05:50 | 06:35 | 45 | README EN/PL, integrator hand |
| 06:35 | 08:05 | 90 | repair section EN/PL, parity |
| 08:05 | 08:35 | 30 | mimicry-lab at the end of the text |
| 08:35 | 09:35 | 60 | redteam, independent lenses |
| 09:35 | 10:20 | 45 | fixes after redteam, new hash |
| 10:20 | 10:40 | 20 | hash gate and push after PASS |
| 10:40 | 10:55 | 15 | bridge PR, GPT re-review |

The critical path runs through the protocol, integration,
mimicry-lab, redteam and fixes. A delay in the protocol or
integration moves the finish minute for minute. Recommendation to
the parent: either shorten integration, or take the GPT re-review
outside the 11:00 deadline, since its trigger depends on Paulina's
configuration anyway, or name a partial report in advance as an
acceptable outcome.

## Schedule, greedy comparison

Greedy serial scheduling in listed order, earliest feasible start
under the same constraints: makespan 440 minutes, finish 10:55 CET,
delta against the optimum 0 minutes. Honestly: with this task
order the greedy layout is just as good, because the list order
already puts critical tasks early. The solver's value here is the
proof that 440 is a floor and the 5 minutes of slack do not grow
from better layout, only from shorter tasks or looser constraints.

## Evaluator assignment, OPTIMAL

Status **OPTIMAL**: cost 3216 equal to the best bound 3216, solver
time 1.067 s. The assignment of 80 items to 10 slots is in the
results file, 2 slots per item, each slot 16 items, arm and
category balance exact, no rater sees both arms of one task, all
confirmed by the independent validation.

Greedy comparison: items in order, cheapest feasible raters first.
The greedy assignment **did not complete**: it stopped at 67 of 80
items, partial cost 2871, because early picks exhausted the arm and
category balances for late items. That is the constraint the greedy
method cannot see; CP-SAT sees all constraints at once and proves
the template optimum.

## Limits

The assignment template is not an assignment of people: slots are
places in a model, costs are synthetic, and the numbers 40 tasks,
10 slots and 2 raters per item must be confirmed or replaced by the
frozen protocol. The schedule does not prove the tranches will fit
the assumed durations. It proves that under those durations and
constraints, finishing before 10:55 CET is impossible, and slack to
11:00 is 5 minutes.
