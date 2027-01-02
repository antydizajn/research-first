# Q0 protocol v13 for the section 13 design, candidate, not frozen

Authors: Paulina Janowska and Gniewka (AI agent, co-author).
Status: candidate protocol for the confirmatory ordering run defined
in section 13 of the manuscript
(`github-package/paper/manuscript.md`, section 13). Nothing in this
file is frozen, no confirmatory data exist under it, and it licenses
no efficacy, control or cost claim today. Every numeric limit that
section 13 leaves open is marked **[UNFROZEN PROPOSAL]** where it
appears. Freeze means the checklist in section 10 completed, hashed
and receipted outside this folder before the first confirmatory run.
Section 9 of the manuscript used the v13 name for the power-repair
design; this file is the section 13 candidate only.

Relation to earlier designs, stated to prevent number mixing. This
v13 follows the section 13 estimand: 2 arms, research-first against
prose-first, equal retrieval. The power-repair design in
`../POWER-REPAIR-EN.md` is a different candidate (arms A, B and D,
200 tasks in 4 calibrated categories, 1 confirmatory contrast
A minus B, minimum power 0.808 over its 4 scenarios). The two
candidates answer different questions, their n values are not
interchangeable, and the freeze decision must pick one design and
name the other as deferred. The BCa simulation requirement stated in
section 9 belongs to the power-repair candidate; this protocol uses
exact enumeration and Monte Carlo, contains no BCa simulation and
does not inherit that requirement, while a freeze choosing the
power-repair design still owes it. PROTOCOL-v12 remains the previous
candidate; its planning floor of 0.024 to 0.0345 minimum power is
the defect both candidates repair, in different populations.

## 1. Estimand (section 13)

The confirmatory run tests ordering only. The estimand is the paired
difference in the proportion of correct answers, research-first
minus prose-first, on paired tasks sampled from a frozen pool of
factual questions requiring an external source, the pool file and
its hash named in the protocol before the draw.

| Element | Frozen at freeze, named here |
|---|---|
| Population | Tasks drawn from the frozen pool file, hash recorded before the draw; reserve tasks drawn in the same operation, in a pre-drawn order |
| Arms | Research-first: retrieval, then draft. Prose-first: draft, then the same retrieval, then revise |
| Held equal | Instruction text except ordering, retrieval access, tool-call budget, time budget, model, model version, temperature, retrieval corpus snapshot named by date and hash |
| Unit | One task, run in both arms; n counts complete pairs |
| Outcome | Binary correctness against a gold source packet assembled and frozen before either arm runs; borderline counts as incorrect in the primary analysis |
| Summary | Paired difference of proportions with the Newcombe hybrid score interval for a paired difference, two-sided alpha 0.05, 95 percent interval |
| Analysis set | Primary by randomised arm regardless of compliance; per-protocol secondary |

The estimand is therefore the effect of ordering at an equal
budget, not the effect of the retrieval-plus-instruction package and
not the effect of enforcement. A generic arm, if run, is exploratory
and carries no ordering label. The interceptor is tested separately
as a gate (section 8). Arm order within each pair is randomised,
sessions are fresh with no shared memory, and neither arm sees the
other arm answer, the gold packet or the rating rubric.

Compliance is defined before the run **[UNFROZEN PROPOSAL]**:
research-first complies when a qualifying retrieval receipt precedes
the first draft token; prose-first complies when a complete draft
exists before the first retrieval call and a revision follows
retrieval. Non-compliant pairs stay in the primary analysis and are
counted and reported per arm; the per-protocol analysis excludes
them and is labelled secondary wherever it appears.

## 2. Blinding and rating

Before rating, answers are stripped of URLs, citations, source
lists, tool and receipt traces and any formatting that marks the
arm, given blind identifiers and shuffled. Each rater sees only the
task, the stripped answer, the frozen rubric and the frozen gold
source packet. Correctness is judged against that packet, not
against rater knowledge and not against sources either arm
retrieved; citation presence is not part of the judgement.

Each record gets exactly 2 independent raters. The agreement gate
is nominal Krippendorff alpha over all ratings, reported with a
95 percent confidence interval from a bootstrap clustered by task,
because the two arm records of one task are not independent.
Raw agreement, class marginals and the prevalence of correct
ratings are reported beside alpha; without marginals a weak rubric
cannot be told apart from the prevalence paradox. Cohen kappa may
be reported descriptively only, with its pair population named,
and never as the gate.

Consequences by interval, fixed before data: alpha at least 0.800
passes the gate for the primary claim. Alpha from 0.667 to below
0.800 demotes the primary claim to tentative, named tentative in
the report title, abstract and label sentence, and the PASS, FAIL
or INCONCLUSIVE label carries that demotion wherever it appears.
Alpha below 0.667 fails measurement: labelling stops, raters are
retrained and all records are relabelled, no record deleted for
disagreement. At most 2 retraining and relabelling cycles; if
alpha is still below 0.667 after the second cycle, the run is
reported as a failed measurement and no correctness claim is made
from it. A record is correct when both raters mark it correct, or
when a third adjudicator, seeing the same stripped answer and
packet, resolves a split as correct after the gate result is
known. Adjudication never feeds back into alpha: alpha is computed
on the two independent ratings only.

The thresholds 0.800 and 0.667 are Krippendorff's convention, not
a law of nature. They are adopted because the cost of a false
correctness claim here is a published claim about the authors' own
norm. If a measurement pilot on separate tasks shows 0.800 is
unreachable for this rubric, that is information about the rubric;
the threshold is not lowered quietly. Lowering it takes a dated
amendment before the freeze, with the demoted claim wording
written out. Merged 2027-01-02 from
`KRIPPENDORFF-AMENDMENT-EN.md`, which stays as the dated record.

Two measurement falsifiers are added as proposals. Stripping leak
**[UNFROZEN PROPOSAL]**: after rating, each rater guesses the arm
for a random 20 records they rated; pooled guess accuracy above
0.60 with a 95 percent Wilson lower bound above 0.50 reports the
blinding as failed and demotes the primary claim to exploratory.
Missingness **[UNFROZEN PROPOSAL]**: pairs incomplete for technical
reasons before any answer exists are replaced from the pre-drawn
reserve in order, blind to outcome; pairs lost after an answer
exists are not replaced, are counted per arm, and if arm-differential
loss exceeds 2 percentage points of drawn tasks the primary claim
is reported with best-case and worst-case bounds beside it.

## 3. Decision rules and falsifiers

Exactly one label per run, by construction:

| Label | Rule |
|---|---|
| PASS | Point estimate at least 10 percentage points AND interval lower bound above 0 |
| FAIL | Interval upper bound below 10 percentage points |
| INCONCLUSIVE | Neither of the above |

This combined rule is the section 13 product heuristic and is named
as one. Meeting it is not evidence that the lower bound is at
least 10 percentage points, and FAIL is evidence against a
10 percentage point effect at this interval level, not evidence of
zero effect. Detection, lower bound above 0, is reported beside
the label and is not PASS. No equivalence claim is licensed: this
design is not powered for equivalence within any margin named here.

Falsifiers, each with its consequence fixed before data:

1. Ordering claim: FAIL as defined above. Consequence: the
   10 percentage point ordering claim is reported as falsified in
   this population; INCONCLUSIVE reports no claim in either
   direction and no re-run at a larger n under the same freeze.
2. Measurement: alpha below 0.667 after the second relabelling
   cycle, or alpha 0.667 to below 0.800 with the tentative
   demotion refused, or the stripping-leak gate above.
   Consequence: failed measurement or demoted claim, no silent
   pass, no correctness claim from a failed measurement.
3. Cost claim: incremental cost above the frozen limit (section 7),
   or effect at or below 0 making the ratio undefined. Consequence:
   no cost claim; numerator and denominator still reported.
4. Gate claim: bypass or false block rate above the frozen limits
   (section 8). Consequence: control claim dropped to a limitation.
5. Protocol integrity: any freeze item changed after the first
   confirmatory run without a dated deviation entry. Consequence:
   the run is reported as exploratory, whatever the interval says.

## 4. Power: exact enumeration and Monte Carlo

Code: `power-simulation-v13.py`. Output: `power-results-v13.json`.
Every number in this section comes from that execution (runtime
1 minute 49 seconds on this machine). Method: cell probabilities
from prose-first correct rate p2, discordant share psi and true
difference delta, with p10 = (psi + delta) / 2 research-only
correct, p01 = (psi - delta) / 2 prose-only correct. Exact zone
probabilities enumerate the multinomial distribution of the paired
table over a grid truncated at mean plus or minus 7 standard
deviations per margin; omitted probability mass is computed per
cell, at most 2.3e-9 at n = 312 and 5.9e-8 over all reported
cells. Monte Carlo cross-check: 200000 trials per cell, seed
20261231, Monte Carlo standard error at power 0.80 about 0.0009.
Largest absolute difference between exact and Monte Carlo zone
probabilities over the 18 cells at n = 312 is 0.0014, inside Monte
Carlo error. Scenarios p2 in {0.50, 0.65} and psi in
{0.20, 0.30, 0.40} are planning assumptions
**[UNFROZEN PROPOSAL]**; psi = 0.10 is excluded as a planning case
because at delta = 0.10 it forces all discordant pairs one way,
the boundary case section 13 already rejects.

The central arithmetic fact: at a true difference of exactly
10 percentage points the combined PASS rule cannot reach power
0.80 at any n, because the point estimate reaches 10 in about half
of runs. Exact PASS probability at n = 312 and delta = 0.10 is
0.4825 to 0.4894 across the 6 scenarios. Sizing must therefore
name which quantity is powered. This protocol powers detection of
a 10 percentage point difference (lower bound above 0, power at
least 0.80 in every scenario) and reports the combined rule
honestly at that n: PASS probability about 0.49 if the true effect
is exactly 10, and 0.9206 to 0.9815 if the true effect is
15 percentage points. A freeze that wants PASS power 0.80 must
state a planning effect above 10; at planning delta = 0.15 the
combined rule needs at most 136 pairs in these scenarios, so the
detection sizing below covers it with margin.

Smallest n, in multiples of 8, with exact detection power at
least 0.80 at delta = 0.10, and exact combined PASS power at
least 0.80 at planning delta = 0.15:

| psi | Detection n, delta 10 pp | Combined n, delta 15 pp | McNemar approximation n, delta 10 pp |
|---:|---:|---:|---:|
| 0.20 | 152 | 64 | 157 |
| 0.30 | 232 | 104 | 236 |
| 0.40 | 312 | 136 | 314 |

p2 = 0.50 and p2 = 0.65 give identical minima in every row; the
discordant share, not the baseline rate, sizes this design. The
exact minima sit 2 to 5 pairs below the McNemar normal
approximation section 13 quotes (79, 157, 236, 314 at psi 0.10 to
0.40), which is the expected direction for a score interval at
these sizes and is reported, not hidden.

**Proposed n [UNFROZEN PROPOSAL]: 312 complete pairs**, covering
psi up to 0.40. The cheaper alternative is 232 pairs covering psi
up to 0.30; at psi = 0.40 its exact detection power at delta
10 pp is 0.6803 to 0.6841 across the baseline scenarios, so
choosing 232 is a bet that discordance stays
at or below 0.30, and the freeze must say so in those words. At
64 pairs, the size of the ready-set run, exact detection power at
delta 10 pp is 0.2519 to 0.4804 across psi 0.40 to 0.20, which is
why that run could not separate a 10 percentage point ordering
effect from zero. The committed pool must overshoot 312 by the
reserve for pre-answer technical loss (section 2); reserve size
**[UNFROZEN PROPOSAL]** 10 percent, 32 tasks, drawn and ordered
before the run.

Exact zone probabilities at n = 312, p2 = 0.50 (p2 = 0.65 differs
by at most 0.001 in every cell; full table in the JSON):

| psi | True delta | Detect, lower above 0 | PASS combined | FAIL, upper below 10 pp | Inconclusive |
|---:|---:|---:|---:|---:|---:|
| 0.20 | 0 | 0.0256 | 0.0000 | 0.9770 | 0.0229 |
| 0.20 | 10 pp | 0.9844 | 0.4825 | 0.0294 | 0.4881 |
| 0.20 | 15 pp | 1.0000 | 0.9815 | 0.0000 | 0.0185 |
| 0.30 | 0 | 0.0257 | 0.0006 | 0.9005 | 0.0989 |
| 0.30 | 10 pp | 0.9073 | 0.4871 | 0.0271 | 0.4858 |
| 0.30 | 15 pp | 0.9990 | 0.9503 | 0.0002 | 0.0496 |
| 0.40 | 0 | 0.0254 | 0.0024 | 0.8017 | 0.1959 |
| 0.40 | 10 pp | 0.8059 | 0.4894 | 0.0261 | 0.4845 |
| 0.40 | 15 pp | 0.9902 | 0.9206 | 0.0004 | 0.0790 |

Reading the null row: at delta = 0 the false detection rate is
0.0254 to 0.0257, the one-sided tail of the two-sided 95 percent
interval, and FAIL, the falsifier firing, has probability 0.8017
to 0.9770. The design can say no. At delta = 10 pp, INCONCLUSIVE
is the single most likely label at psi 0.20 and 0.30; anyone
freezing this protocol accepts that a true 10 percentage point
effect most likely ends inconclusive under the combined rule, with
detection as the powered statement.

## 5. Evaluator allocation

At n = 312 pairs and 2 arms there are 624 records and, at exactly
2 raters per record, 1248 ratings before adjudication.
**[UNFROZEN PROPOSAL]** 16 raters, 78 records each; at the
4 minutes per label assumption carried from POWER-REPAIR that is
312 rating minutes per rater and 4992 rating minutes in total,
inside the 48 hour rating window of section 6 if raters work in
parallel. Adjudication load at split rates of 10, 20 and 30
percent of records is 62, 125 and 187 records; adjudicators are a
separate pool **[UNFROZEN PROPOSAL]** of 4, none of whom rated the
record they adjudicate. Split rate is unknown before data; these
are arithmetic scenarios, not predictions.

Assignment is computed after stripping, before rating, by CP-SAT
under constraints frozen here in form and **[UNFROZEN PROPOSAL]**
in the bracketed numbers: exactly 2 raters per record; equal
record count per rater [78]; reading load, task plus stripped
answer characters, balanced by minimising the largest deviation
from mean load; no rater sees both arms of the same task, so each
task occupies 4 distinct raters; any rater pair co-rates at most
[8] records, against a mean of 5.2 co-ratings per pair at
624 records and 120 pairs; presentation order shuffled per rater
under a recorded seed. The solver input carries blind identifiers
and character lengths only. Arm balance per rater is not enforced
in the solver, because enforcing it would unseal the arm map into
the assignment step; it is reported after unblinding, per rater,
beside alpha. The blind assignment file, solver version, seed and
objective bound are receipted with the freeze artefacts of the
rating stage. The earlier assignment in `../ortools/`
(64 items, 12 rater slots, 3 ratings per item, pair cap 4, load
spread 1 character, OPTIMAL) is a different survey design and is
not reused here; it shows the constraint form is solvable at that
scale, nothing about rating quality. Codes do not prove that
16 codes are 16 different people; recruitment records independence
by name to the coordinator, and raters who authored tasks, gold
packets or either arm output are excluded **[UNFROZEN PROPOSAL]**.

## 6. Schedule: OR-Tools 99 hours

The pipeline schedule is the recorded CP-SAT execution in
`../ortools/ortools-results.md` (OR-Tools 9.15.6755, 8 workers,
seed 20261231): 17 jobs, optimal makespan 99 hours, greedy list
scheduling also 99 hours, fully sequential 166 hours, proof
OPTIMAL with objective and best bound both 99. Durations are
planning assumptions in hours, not measurements, with one grounded
exception: observed ready-set arm wall time was 180 to 299 seconds
for 64 tasks per arm. OPTIMAL is a statement about the model as
written; greedy tying it means the value is the proof that no
schedule beats 99 hours under these assumptions, plus sensitivity.

| Job | Hours | Window, elapsed h | Resource |
|---|---:|---:|---|
| protocol_freeze | 4 | 0 to 4 | coordinator |
| task_pool_build | 12 | 4 to 16 | coordinator |
| gold_seal | 3 | 16 to 19 | coordinator |
| arm runs, 4 sessions in the model | 6 each | 19 to 25 | session, cap 4 |
| auditor_a, auditor_b | 8 each | 25 to 33 | session |
| scorer_run | 2 | 25 to 27 | coordinator |
| semantic_audit | 10 | 27 to 37 | coordinator |
| rater_recruitment | 24 | 4 to 28 | external |
| rating_window | 48 | 28 to 76 | external |
| alpha_analysis | 4 | 76 to 80 | coordinator |
| redteam | 8 | 80 to 88 | coordinator |
| manuscript_update | 8 | 88 to 96 | coordinator |
| package_push | 3 | 96 to 99 | coordinator |

Sensitivity from the same execution: arm duration halved keeps
99 hours, doubled gives 104, quadrupled 116; rating window 24
hours gives 75, 72 hours gives 123; a second coordinator still
gives 99, because alpha analysis, redteam, manuscript and package form a
serial chain after the rating window. The one scheduling decision
that matters is recruiting raters during pool building, starting
right after freeze at hour 4, not after arms finish.

Two mismatches between the model and this protocol are named, not
smoothed over. First, the model runs 4 arm sessions and 2 auditor
sessions; this protocol has 2 confirmatory arms, so session
capacity is slack, and a generic exploratory arm or auditors fit
inside the same windows without changing the makespan, but they
are not free in coordinator attention. Second, the model was sized
before n was set: at 312 tasks per arm, arm wall time scaled from
the observed 180 to 299 seconds per 64 tasks is 878 to 1458
seconds per arm if the rate holds, still far inside the 6 hour
arm window; rating load is the binding human quantity and is
sized in section 5. If recruitment slips past hour 28, every
hour of slip moves the finish by an hour, because the rating
window is on the critical path. The 99 hours are elapsed makespan,
not human hours; human rating alone is 4992 minutes at the stated
assumption, before adjudication, task authoring and gold work,
none of which the schedule model prices.

## 7. Cost and its numeric limit proposals

Cost is reported incrementally, in money and time. Each arm
reports token cost at a price list dated in the protocol, tool
calls, wall-clock waiting time, and human labelling cost for
2 raters plus adjudication. This ordering run has no interceptor,
so it has no false blocks; delay cost from false blocks belongs
to the gate pilot in section 8 and is not part of the ordering
contrast or its cost numerator. The incremental cost per
additional correct answer is the cost difference between arms
divided by the difference in correct answers, numerator and
denominator reported separately; if the effect is 0 or negative
the ratio is undefined and is not reported as a saving.

No numeric cost limit is frozen in the manuscript package, so no
cost claim exists until a limit, a currency and a price-list date
are frozen before the run. Decision options
**[UNFROZEN PROPOSAL]**, with no evidence base in the package and
therefore presented as a decision for the freeze, not a finding:
incremental cost per additional correct answer at most 10, 50 or
200 PLN. At n = 312 and a true 10 percentage point effect the
expected additional correct answers number 31.2, so those limits
cap total incremental spend at about 312, 1560 or 6240 PLN
respectively; the freeze picks one row or replaces the table.
Companion relative caps **[UNFROZEN PROPOSAL]**: median wall-clock
per task in research-first at most 1.25 times prose-first, and
mean tool calls per task at most 1.25 times, each reported with
its distribution, because a money limit alone can be met by
spending unpriced waiting time. Labelling cost is near-equal
between arms by construction (624 records, 2 raters each) and is
reported in total, not hidden inside the increment.

## 8. Gate pilot and its numeric limit proposals

The gate is tested separately, with definitions fixed before the
pilot. Gold task class comes from 2 blind human annotators plus
an adjudicator on a frozen rubric: the task requires an external
source, or it does not. The classifier threshold is frozen before
the pilot and classifier accuracy is reported against gold over
all pilot tasks. The bypass rate is end-to-end: gold
requires-source tasks where an answer was released without a
qualifying research receipt before release, divided by all gold
requires-source tasks, whether or not the classifier activated
the gate. A classifier false negative released with no research
is a bypass in the numerator, not an exclusion; false negatives
are also reported as their own count. A receipt for a source not
opened or not relevant, and a logged human override, both count
as bypasses. The false block rate is blocks on gold
does-not-require tasks divided by all gold does-not-require
tasks; blocks delaying a gold requires-source task despite a
qualifying receipt are reported separately over gold
requires-source tasks with a qualifying receipt. Receipts are
hash-chained and stored outside agent write access, with
timestamps. The regime is fail-closed: no release without a
qualifying receipt or a logged human override, and a classifier
or receipt-store error also blocks release.

Numeric limits **[UNFROZEN PROPOSAL]**: end-to-end bypass rate
point estimate at most 0.02 with 95 percent Wilson upper bound at
most 0.05; false block rate point estimate at most 0.05 with
upper bound at most 0.10; median added delay on gold
does-not-require tasks at most 60 seconds per task. Pilot size
**[UNFROZEN PROPOSAL]**: 200 gold requires-source and 200 gold
does-not-require tasks. Sizing arithmetic from the simulation
script: with 0 bypasses the Wilson upper bound is 0.0611 at
59 tasks, 0.0370 at 100, 0.0250 at 150, 0.0188 at 200 and
0.0126 at 300, so a 59 task pilot cannot certify an upper bound
of 0.05 even with a clean run, and at 200 tasks the proposed
limits allow at most 4 bypasses by the point rule. The
interceptor prototype measured on its own 60 self-authored tasks
(false-blocked 11 of 30, released 2 of 18 adversarial attempts)
would fail every limit proposed here; that is a property of the
prototype on self-authored tasks, not evidence about a frozen
gate on pilot tasks, and the pilot exists to replace it with a
measurement. If the limits are not frozen before the pilot, the
control claim is dropped to a limitation, as section 13 states.

## 9. What this design does not show

- One model, one version, one pool: the estimand is local to the
  frozen pool, corpus snapshot and model. Generalisation to other
  models, task families or budgets is a new run, not a sentence.
- Psi and p2 are assumptions. If realised discordance exceeds
  0.40, detection power at delta 10 pp falls below 0.80; the
  realised psi is reported, and no post-hoc re-sizing is licensed.
- Label bias that correlates with arm through stripping leaks is
  bounded only by the leak gate in section 2, which is itself a
  proposal with a stated threshold, not a proof of blindness.
- Correctness against a frozen gold packet measures agreement
  with that packet. Packet errors are measurement error shared by
  both arms; the packet audit trail is part of the freeze.
- The combined PASS rule is a heuristic. Detection powered at
  10 pp plus PASS at about 0.49 under a true 10 pp effect is the
  honest pair of numbers; quoting either alone misstates the
  design.

## 10. Freeze checklist

Freeze is complete only when every box is checked, the artefacts
are hashed, and the hash receipt sits outside this folder with a
date before the first confirmatory run:

- [ ] Design choice recorded: this section 13 design or the
      POWER-REPAIR design, the other named as deferred
- [ ] Pool file, reserve list and draw seed; pool hash recorded
- [ ] n = 312 complete pairs, or the 232 alternative with the
      psi bet stated in words; psi and p2 planning values named
- [ ] Instruction texts for both arms, byte-identical except
      ordering; compliance definitions
- [ ] Model, model version, temperature, tool-call and time
      budgets; corpus snapshot date and hash
- [ ] Rubric and gold source packets, sealed before either arm
      runs; packet authors named
- [ ] Stripping procedure and leak-gate threshold; blind id scheme
- [ ] Rater count, recruitment and independence records,
      exclusion rules; adjudicator pool
- [ ] Allocation constraints and pair cap; solver, version, seed
- [ ] Alpha gate 0.800 / 0.667 with tentative demotion, clustered
      bootstrap interval, marginals and prevalence reporting,
      relabelling cycle cap 2, adjudication rule, alpha code hashed
- [ ] Interval code and version; decision zones; analysis code
      hash; no optional stopping, no interim unblinding
- [ ] Missingness, replacement and differential-loss rules
- [ ] Cost limit row chosen, currency, price-list date; relative
      wall-clock and tool-call caps
- [ ] Gate pilot limits, pilot size, classifier threshold, or
      the control claim explicitly dropped to a limitation
- [ ] Schedule rechecked against recruitment reality; rating
      window start committed
- [ ] Deviation log created, empty; hash receipt stored outside
      agent write access

## 11. Files and reproducibility

`power-simulation-v13.py` and `power-results-v13.json` in this
folder reproduce every power, logistics and gate-sizing number
above from seed 20261231. The schedule numbers come from the
recorded execution in `../ortools/ortools-results.md` and its raw
JSON; OR-Tools is not installed in the environment of this
tranche, so the schedule was not re-solved here and is cited as a
recorded result, with its model mismatches named in section 6.
This protocol and its Polish mirror began as the deliverable of
tranche 7 and were later edited only to separate this section 13
candidate from the section 9 power-repair candidate and to name the
BCa requirement owner; nothing was pushed.
