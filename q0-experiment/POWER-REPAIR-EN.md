# Q0 power repair, tranche B

Authors: Paulina Janowska and Gniewka (AI agent, co-author).
Status: repair design, not a protocol and not frozen. It changes
nothing in PROTOCOL-v12-EN.md, README.md or benchmark-plan-v12.json.
Adopting it requires a v13 protocol and plan written before any
confirmatory data, because it changes the task population, the arm
set, the repetition count, the confirmatory contrast set and the
labelling design. Code: power-repair.py. Output:
power-repair-results.json. Every number below is copied from that
output or from the v12 plan cells named beside it.

## Diagnosis: the minimum power cell is not a 10 pp effect

The v12 planning floor rests on 6 named BCa decision cells, 4000
trials per cell. Their powers are 0.0357, 0.0345, 0.0915, 0.0820,
0.2735 and 0.2410. The minimum is 0.0345, and the floor is that
minimum minus a 0.010 allowance, 0.024. The 4 lowest cells share
one construction: nominal delta 40, 0, 0, 0 pp across the 4
categories, a nominal mean of 10 pp concentrated in 1 category.
In the 2 analytic worst cells that category has baseline mean 0.90,
so clipping at 1.0 destroys the shift before any sampling noise:
the mean estimates in the plan are 1.493 pp and 1.398 pp, not
10 pp. The 2 interior concentrated cells realise 2.947 pp and
2.705 pp. No feasible n repairs a realised 1.4 pp effect: in the
repair simulation, which uses independent runs and is therefore an
upper bound against the v12 cell with run correlation 1.0, power
in the old worst cell is 0.0704 at 120 tasks and 0.1731 at
480 tasks, 20000 trials each, realised latent shift 1.49 pp.
Quadrupling the grid buys 0.10 of power. The defect is the
estimand population, a saturated category carrying the whole
nominal effect, and only secondarily the sample size. A repair
that only raises n inside the old box is a more expensive way to
stay underpowered, and a repair that narrows the population must
say so and must not quote power over the old box.

The second defect is cost shape. The v12 grid is 120 tasks,
4 arms, 3 repetitions, 1440 runs, every run double labelled:
2880 grid labels, plus 240 labels for the 120 run kappa pretest
double labelled, 3120 labels before adjudication, draft labelling,
calibration labelling and task authoring. The audit total given
for this tranche is 13056 human minutes. Its decomposition is not
stated in PROTOCOL-v12-EN.md, README.md or
benchmark-plan-v12.json, so this file does not recompute it. One
arithmetic identity is worth naming without claiming provenance:
3264 labels at 4 minutes per label is exactly 13056 minutes, and
3264 is the v12 label count above plus adjudication of
10 percent of 1440 double labelled runs. Whether the audit total
was built that way is not in the files read for this tranche.

## The repair design

1. Calibrated population, stated as a population change. Every
   category baseline mean in arm B is calibrated into 0.45 to
   0.75, target 0.50 to 0.70, verified on disjoint calibration
   tasks before freeze. A category at 0.90 is outside the repaired
   population by design. The claim after repair is about tasks of
   calibrated difficulty, never about the v12 box.
2. Paired design kept and used. The same tasks run in every arm,
   the estimand is the equal-category-weight mean of per-task
   paired differences over 4 categories, and the simulated decision
   is the lower bound of the two-sided 95 percent interval above 0.
3. One confirmatory contrast. A minus B at alpha 0.05 is the only
   confirmatory claim. A minus D, the gate consequence, is
   estimated on the same tasks and reported with its interval as
   exploratory, with no superiority, equivalence or harm label.
   Arm C is dropped from this stage, so the prose-first question
   is deferred, not answered. The price of refusing this cut is
   measured below: 3 confirmatory contrasts under Holm need
   232 tasks where 1 contrast needs 176 in the robust scenario at
   nominal 10 pp and 2 repetitions, and the binding scenarios
   would need more than 232, which was not simulated.
4. More tasks, fewer repetitions. 200 tasks, 50 per category,
   2 repetitions per task per arm, arms A, B and D: 1200 runs
   against 1440 in v12, on 200 tasks against 120. The n is
   complete tasks; the committed pool must overshoot it, because
   incomplete tasks do not count toward 200.
5. Smaller label sample with an audit, not blind trust. Every run
   gets 1 masked label. A stratified random 30 percent of runs,
   360 of 1200, gets a second masked label, disagreements inside
   the audit are adjudicated, and the 120 run kappa pretest stays
   double labelled. Labellers are randomised and balanced across
   arms and categories, masked as in v12. The fallback is frozen
   before unblinding: if the audit agreement or kappa gate fails,
   the remaining runs are double labelled before any arm is
   unmasked, at the double-all cost in the table below. Single
   labelling is priced into the power simulation as independent
   label flips with probability 0.02 per run, the label_error
   scenario, and that scenario is the binding one for n.

## Simulation method and denominators

Per-task baseline correctness in arm B is Beta with the scenario
category mean and sd. Arm A probability is the baseline plus the
scenario delta, plus independent arm noise where named, clipped
to 0 to 1. Correct counts are binomial over the repetitions. The
decision standard error is built from the 4 within-category
variances of the paired differences. Search: 4000 trials per
candidate n, starting near a pilot-moment bracket. Verification:
20000 trials on a fresh stream at the reported n, bumped by
2 tasks per category until verification also reaches 0.80.
Seeds 20261231 for search, 20270101 for verification, 20270102
for the bootstrap check. Monte Carlo standard error at power
0.80 with 20000 trials is about 0.0028, printed per row in the
JSON. Delta is nominal before clipping; the realised latent shift
is printed beside every power so a clipped effect is never quoted
at its nominal size.

Scenarios. Base: means 0.65 in 4 of 4 categories, sd 0.18, arm
noise 0, homogeneous delta. Robust: means 0.55, 0.65, 0.60, 0.70,
sd 0.215, arm noise sd 0.10 per arm, homogeneous delta.
Heterogeneous calibrated: means 0.65, sd 0.18, arm noise 0.10,
delta split 2.5, 0.5, 0.5, 0.5 times the target mean, concentrated
but with no saturated category. Label error: the robust scenario
plus label flips at 0.02 per run in each arm.

## Required n for power at least 0.80

Tasks total, equal per category, 1 confirmatory contrast,
detection of a difference above 0. Power is the verification
power at that n, 20000 trials.

| Scenario | Nominal delta | Realised shift | Reps 1: n, power | Reps 2: n, power |
| --- | --- | --- | --- | --- |
| base | 10 pp | 9.78 pp | 296, 0.806 | 152, 0.811 |
| base | 15 pp | 14.27 pp | 136, 0.820 | 72, 0.846 |
| robust | 10 pp | 9.13 pp | 336, 0.808 | 176, 0.815 |
| robust | 15 pp | 13.31 pp | 152, 0.812 | 80, 0.815 |
| heterogeneous calibrated | 10 pp | 8.86 pp | 368, 0.811 | 192, 0.806 |
| heterogeneous calibrated | 15 pp | 12.31 pp | 184, 0.818 | 96, 0.811 |
| label error | 10 pp | 9.13 pp latent, 8.77 pp mean estimate | 376, 0.808 | 200, 0.814 |
| label error | 15 pp | 13.31 pp latent, 12.80 pp mean estimate | 176, 0.822 | 88, 0.804 |

Repetitions 3, for reference: robust 10 pp needs 128 tasks at
power 0.817, base 10 pp needs 104 tasks at 0.824, robust 15 pp
needs 56 tasks at 0.812, base 15 pp needs 48 tasks at 0.843.
Repetitions buy tasks back at a worse label rate: moving from
2 to 3 repetitions in the robust 10 pp case cuts tasks from 176
to 128 and raises labelled runs per arm pair from 704 to 768.
Moving from 2 repetitions to 1 cuts labelled runs slightly and
nearly doubles the task authoring load, 336 tasks against 176 in
the robust case and 376 against 200 in the binding case. Two
repetitions is the balance point under unknown task authoring
cost, and that judgement is named as a judgement, not a result.

For scale, the v12 size, 120 tasks and 3 repetitions, under the
repaired scenarios at nominal 10 pp has power 0.874 base, 0.801
robust and 0.764 heterogeneous calibrated, 20000 trials each.
The v12 grid was never underpowered for a homogeneous calibrated
10 pp effect. It was underpowered for the concentrated saturated
cells its own planning floor was built on. Both halves of that
sentence matter.

## Recommended design and its power

200 tasks, 50 per category, arms A, B, D, 2 repetitions, 1
confirmatory contrast A minus B. The n is the largest required n
across the 4 repaired scenarios at nominal 10 pp and
2 repetitions, binding scenario label error. At nominal 15 pp
the same rule needs 96 tasks, binding scenario heterogeneous
calibrated, so a 200 task grid is sized by the 10 pp target.

Power at 200 tasks, 2 repetitions, 20000 verification trials:
base 0.908 at nominal 10 pp and 0.999 at 15 pp; robust 0.855 and
0.995; heterogeneous calibrated 0.821 and 0.983; label error
0.808 and 0.987. Minimum over the 4 scenarios at 10 pp is 0.808,
against the v12 minimum of 0.0345 over its 6 cells. The two
minima are over different populations and the comparison is only
valid with that sentence attached.

Bootstrap check, because the v12 decision is BCa and the search
decision is a normal approximation: stratified percentile
bootstrap, 4000 trials, 1000 bootstrap replicates per trial, at
200 tasks and nominal 10 pp gives power 0.858 robust and 0.819
label error, against 0.857 and 0.816 for the normal approximation
on the same trials. Percentile is not BCa. The check shows the
normal approximation is not flattering the design by more than
Monte Carlo error in these scenarios; it does not replace a BCa
simulation of the frozen v13 decision before freeze.

## Human cost at the smaller label sample

Labels counted: 1 per run, a second label on the audit share,
adjudication of disagreements inside the audit at 5 and
10 percent of the audit, and the 120 run kappa pretest double
labelled, 240 labels, in every design including v12. Excluded by
name in every row: draft labelling, task authoring, difficulty
calibration labelling, kappa enrichment scan labelling and
adjudication outside the audit. Minutes are shown at 4 minutes
per label; the JSON carries 2 and 6 minutes per label for every
row. The scaled column multiplies the given 13056 minutes by the
label ratio against the v12 denominator of 3120 labels before
adjudication. It is a scenario that holds only if minutes per
label and the excluded components scale the same way.

| Design | Tasks | Runs | Audit runs | Labels at 5 pct disagreement | Minutes at 4 per label | Scaled from 13056 | Labels at 10 pct | Scaled from 13056 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| v12 grid, double label all | 120 | 1440 | 1440 | 3192 | 12768 | 13357 | 3264 | 13659 |
| Recommended A, B, D, reps 2, audit 30 pct | 200 | 1200 | 360 | 1818 | 7272 | 7608 | 1836 | 7683 |
| Recommended A, B only, reps 2, audit 30 pct | 200 | 800 | 240 | 1292 | 5168 | 5407 | 1304 | 5457 |
| Recommended A, B, D, reps 2, double label all | 200 | 1200 | 1200 | 2700 | 10800 | 11298 | 2760 | 11550 |
| Variant A, B, D, reps 1, audit 30 pct | 376 | 1128 | 339 | 1724 | 6896 | 7214 | 1741 | 7285 |
| Variant A, B, D, reps 1, double label all | 376 | 1128 | 1128 | 2553 | 10212 | 10683 | 2609 | 10918 |

Reading the table honestly: the recommended design labels 1818
to 1836 times against 3192 to 3264 in v12, a cut of about
43 percent of labels, and 7272 to 7344 minutes at 4 minutes per
label against the given 13056, or 7608 to 7683 minutes on the
scaled scenario. Dropping arm D as well, A and B only, cuts to
1292 to 1304 labels and 5168 to 5216 minutes at 4 per label, at
the price of deferring the gate question entirely. Keeping the
v12 double-label-everything rule inside the repaired design
costs 2700 to 2760 labels, so most of the saving comes from the
audit design and the dropped arm and repetition, not from the
power repair itself. Task authoring moves the other way: 200
tasks against 120, plus calibration and reserve tasks, none of
it in the minutes above. If task authoring is the binding human
cost, the reps 3 rows are the relevant frontier and this
recommendation is wrong for that budget; the numbers to re-decide
are in the required-n table.

## Boundaries

- Detection above 0 is powered. Proving an effect above the
  10 pp practical threshold is not: at a true nominal 10 pp the
  interval lower bound clears 10 pp with probability near 0, and
  equivalence within 5 pp is not powered at 200 tasks either.
  The repair buys a sign claim at 10 pp, not a size claim and not
  an equivalence claim.
- Power is over the 4 named repaired scenarios, not over the v12
  analytic box and not over the old worst cells. A concentrated
  effect in a saturated category stays undetectable at any
  feasible n, by the arithmetic in the diagnosis.
- Calibration into 0.45 to 0.75 per category is a load-bearing
  assumption. If calibration cannot hold those bands on disjoint
  tasks, the power table does not apply to the grid that runs,
  exactly as the v12 grid difficulty rule already states.
- Label flips are modelled independent and equal in both arms.
  Differential label bias, a labeller who can guess the arm from
  a BLOCKED verdict and labels it harder, is not bounded by this
  simulation. Masking, randomisation and balance mitigate it; the
  audit measures agreement, not differential bias. The frozen
  fallback to double labelling is the protection, and its cost is
  in the table.
- A minus D is exploratory at this n. Its interval will be
  reported, and no gate claim of any sign is licensed by this
  design. A confirmatory gate stage needs its own power
  simulation on the A minus D difference distribution, which is
  not the A minus B distribution simulated here.
- Missingness is not simulated. The 200 is complete tasks. Arm
  dependent missingness and its bounds remain v12 machinery that
  v13 must carry over or replace by name.
- Run correlation enters only through arm noise. A provider or
  decoding change that correlates repetitions beyond arm noise
  widens the difference variance against this simulation.
- Nothing here is frozen, and no confirmatory data exist under
  this design. Freeze requires the v13 protocol, plan, calibration
  bands, audit and fallback rules, labelling gates and the BCa
  decision simulation, hashed and receipted outside the folder
  before the first confirmatory run, under the same discipline
  v12 already states.

Note on seed streams: the label-error cell at 200 tasks and 2 repetitions appears as 0.814 in the search table, 0.808 in the recommendation verification and 0.816 in the normal approximation check. These are independent seed streams and estimators of the same quantity, not three different designs. The manuscript cites the lowest, 0.808.
