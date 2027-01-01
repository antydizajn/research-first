# OR-Tools CP-SAT optimisation for the research-first design, 2026-12-31

Solver: OR-Tools 9.15.6755, CP-SAT, 8 workers, seed 20261231,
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
characters as the only pre-run difficulty proxy (11339
characters total, mean load 2835 per arm). Each arm gets
exactly 16 tasks, 8 per dataset. Objective: minimise the largest deviation
of an arm load from the mean. Gold labels are deliberately not used; they
are not known before a run.

| method | arm loads, sorted | max-min spread | max deviation from mean |
|---|---|---:|---:|
| CP-SAT optimal | [2834, 2835, 2835, 2835] | 1 | 0.75 chars |
| greedy LPT | [2826, 2829, 2830, 2854] | 28 | 19.25 chars |
| naive round-robin | [2683, 2780, 2900, 2976] | 293 | 151.75 chars |

Proof: OPTIMAL, objective 3, best bound 3, 0.512 s, 579 branches, 1 conflicts. Sensitivity: 2 arms of 32 tasks give
spread 1 chars
(OPTIMAL, objective 1, best bound 1, 0.085 s, 367 branches, 30 conflicts); dropping the dataset strata at
4 arms gives spread 1
chars (OPTIMAL, objective 3, best bound 3, 1.587 s, 88 branches, 0 conflicts), so the strata cost
almost nothing in load balance. Honest bound: prompt length is a weak
difficulty proxy, and the paired design actually used (256 exchanges, every
arm on every task) removes task-mix confounding by construction, which no
unpaired allocation can match. The unpaired design would cut exchanges
from 256 to 64 and expected tool calls from 290 observed
(69+76+73+72) to about a quarter of that, at the price of the confounding
and the power loss quantified below. CP-SAT makes the unpaired option as
fair as prompt length allows; it does not make it equivalent.

## P2. v13 pipeline schedule

Denominator: 17 jobs. Durations are planning assumptions in
hours, not measurements, with one grounded exception: observed ready-set
arm wall time was 180-299 s for 64 tasks per arm, so machine time is not
the bottleneck; coordinator work and the rating window are. One
coordinator, 4 parallel arm or auditor sessions, recruitment and rating
external. Precedence: freeze, pool, seal, arms and auditors, scorer,
audit, rating after recruitment and scorer, kappa, redteam, manuscript,
package.

Optimal makespan 99 h, greedy list scheduling
99 h, fully sequential
166 h. Proof: OPTIMAL, objective 99, best bound 99, 0.076 s, 15 branches, 0 conflicts.
Greedy already reaches the optimum; the value here is the proof that no
schedule beats 99 h under these assumptions,
and the sensitivity: arm duration x0.5 gives
99 h, x2 gives
104 h, x4 gives
116 h; rating window 24 h
gives 75 h, 72 h gives
123 h; a second coordinator
gives 99 h. Sensitivity solve statuses in order: ['OPTIMAL', 'OPTIMAL', 'OPTIMAL', 'OPTIMAL', 'OPTIMAL', 'OPTIMAL'] (raw JSON has bounds).
Reading: the rating window and the serial coordinator chain after it set
the floor. Shortening arm runs buys nothing until they pass the rating
window; a second coordinator buys nothing here because kappa, redteam,
manuscript and package form a chain. Recruit raters during pool building,
not after arms finish, is the one scheduling decision that matters, and
the model has it starting right after freeze.

## P3. Rater assignment for the blind human-eval survey

Denominator: 64 survey items, 3 ratings per
item, 192 ratings, 12 raters,
16 items each, reading load in question plus answer
characters, mean 4146.25 per rater.

| method | max-min load spread | max deviation | max pair co-ratings |
|---|---:|---:|---:|
| CP-SAT optimal | 1 chars | 0.75 chars | 7 |
| greedy | 46 chars | 34.25 chars | 16 |
| naive round-robin | 1701 chars | 975.75 chars | 12 |

Proof: OPTIMAL, objective 9, best bound 9, 34.412 s, 10755 branches, 1239 conflicts. Adding a cap of 4 co-ratings for any
rater pair: OPTIMAL, objective 9, best bound 9, 53.489 s, 52884 branches, 4688 conflicts with spread
1 chars, so pair diversity
and max pair co-ratings 4.
That variant is OPTIMAL in this run, so pair diversity costs nothing in load balance here. Sensitivity, status per scenario because the parallel solver
is not deterministic across reruns: 8 raters x 3 ratings spread
1 chars (OPTIMAL);
16 raters x 3 spread 1
chars (OPTIMAL); 8 raters x 2 ratings spread
1 chars (OPTIMAL);
10 raters x 5 ratings spread
1 chars (OPTIMAL).
FEASIBLE means best found within the 180 s limit, not proven optimal. Bound: this
balances reading load and pair overlap only. It does not create raters,
independence or agreement; human labels of our answers are still zero
until independent people actually rate.

## P4. Stratified sample from the 468-claim AVeriTeC pool

Denominator: pool 468 claims, class counts {'Conflicting Evidence/Cherrypicking': 34, 'Not Enough Evidence': 31, 'Refuted': 289, 'Supported': 114},
select 124 with 31 per class,
matching pool mean claim length 105.16 chars and
the required_reannotation share (115 of 468 in the pool,
target 30 of 124).

| method | mean claim chars | deviation from pool mean | reannotation count |
|---|---:|---:|---:|
| CP-SAT optimal | 105.16 | 0.0 | 30 |
| naive first in file | 105.61 | 0.45 | 32 |
| seeded random stratified | 101.96 | 3.2 | 40 |

Proof: OPTIMAL, objective 0, best bound 0, 0.103 s, 480 branches, 0 conflicts. Sensitivity to the reannotation weight:
weight 0 gives mean deviation
0.0 chars and reannotation
43; weight 200 gives
0.0 chars and
30. The hard result is
feasibility: a quota of 40 per class, 160 total, is
INFEASIBLE because Not Enough
Evidence has only 31 claims in the pool and Conflicting only 34; no
sampling scheme fixes that, a bigger pool does. Bound: this pool is
burned for blind reuse after gold publication, so P4 is a design template
for a fresh pool, and matching claim length is cosmetic next to the class
quotas themselves.

## Sample size the null results actually need, analytic, not CP-SAT

n=(1.96+0.84)^2 * p_discordant / delta^2, McNemar normal approx, alpha .05, power .80. Pairs needed for a 10 pp paired difference: discordant
share 0.10 needs 79 pairs, 0.20 needs
157, 0.30 needs 236,
0.40 needs 314. At the current 64 pairs the
detectable difference is about 15.7 pp at
discordant share 0.20 and 19.2 pp at
0.30. So the ready-set null at 64 tasks and the night9 ceiling at 32 tasks
cannot separate a 10 pp order effect from zero; a v13 that wants that
claim needs on the order of 160-240 paired tasks at plausible discordance,
or a harder task set that raises discordance, before any scheduling
optimisation matters. This is a normal approximation, not an exact power
calculation, and discordance is assumed, not measured, because the arms
barely disagreed: paired discordants research against persona were
consistent with a 1 of 64 net difference.

## Limits

Four models, four denominators: 64 tasks, 17 jobs, 64 items and
192 ratings, 468 pool claims. OPTIMAL is a statement
about each model as written, not about the experiment. Prompt length and
reading load are proxies. Schedule durations are assumptions with
sensitivity, not measurements. This results file reports the
optimisation tranche only; whether a manuscript section uses these
numbers is stated in the manuscript, not here.
