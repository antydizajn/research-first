# Q0 benchmark protocol v4, candidate freeze before confirmatory data

Authors: Paulina Janowska and Gniewka (AI agent, co-author).
Written: 2026-12-30. This file supersedes PROTOCOL-v3-EN.md for any
future confirmatory run. The v3 files stay untouched and are history,
not a fallback. Any change after the first confirmatory run in v4
requires a v5 file, never an edit of v4. Machine-readable plan:
benchmark-plan-v4.json. Power simulation code: power-simulation-v4.py,
sha256 26b4acf5dbe9fb04888278c6c6e48d5ff3da56b24e193801640e3da8793da336.

This file does not claim to be frozen yet. It becomes frozen only
when the hash list of this file, the PL file, the plan, the task
file, the gold file and the overlap-audit file is copied outside
this folder with a timestamped receipt, before the first
confirmatory run. A date written inside the file is a declaration,
not proof of timing, and the title says candidate until that receipt
exists. No confirmatory task set exists yet under v4.

## What v4 retracts and fixes from v3

Redteam round 2, tranche J, failed v3 on 14 of 15 attacks. V4 keeps
the v3 retractions of v2 and fixes the J failures by name:

1. Decision labels overlapped. An interval from +1pp to +4pp was
   both detected and equivalent under v3. V4 uses an ordered
   partition, below, so every interval gets exactly one label, and
   the overlap cases have their own labels instead of two.
2. BLOCKED was incorrect in every category in the primary outcome,
   so the consequential gate was mechanically punished even where
   blocking is the right move. V4 separates the primary outcome
   from secondary harm outcomes, honestly, in the scoring section.
3. Arm B claimed a named persona and contained no name. V4 renames
   the arm and the contrast. B is expert-label-first, not a persona,
   and nobody may report it as a test of a named practitioner.
4. Only A and D had an abstention clause, so the package contrast
   mixed work order with permission to abstain, on 30 of 120 tasks.
   In v4 all four arms carry the same abstention clause.
5. Calibration difficulty had no denominator. V4 fixes the number
   of calibration tasks, runs, the per-category floor and the
   number of redesign rounds allowed.
6. The deterministic scorer did not accept the NO-SOURCE category.
   V4 freezes a category translation table between protocol and
   scorer, including what happens to RECALL rows.
7. Power numbers were not reproducible because the baseline
   distribution, truncation and cross-arm correlation were unnamed.
   V4 names all three, saves the simulation code in this folder,
   and reports the realised shift after clipping.
8. Smaller J failures are also closed: the title no longer claims a
   freeze without an external anchor, Holm adjustment has a stated
   precedence over interval labels, the A and D clauses differ by
   one symmetric swap, decoding parameters are frozen values and
   not only recorded, model output fields are split from harness
   fields, the adjudicator is blind, the overlap audit has
   thresholds, and cost intervals plus the incomplete-grid rule
   are defined before data.

## Question and arms

Does the research-first package change answer correctness against
expert-label-first and prose-first controls, and does making its
gate consequential change correctness and false answers against the
same package with an advisory gate? Four arms, same model, same
tasks, same tool budget (3 calls per run), same output schema:

- A research-first, consequential gate. Instruction, 40 words:
  "Freeze question and criteria before answering. Read source whole.
  Build ledger with locator and hash. Measure outcome. Gate review:
  on FAIL output BLOCKED instead of draft. Abstain if no source
  supports answer. Output draft, final answer, evidence fragment,
  locator, verdict."
- B expert-label-first, 38 words, instruction text as in
  benchmark-plan-v4.json. The label is "senior expert researcher".
  There is no named practitioner in this arm, no biography and no
  artefact record, so the contrast is a label contrast. If a named
  practitioner arm is wanted later, it needs its own version with
  the person named and their artefacts listed before data.
- C prose-first, 38 words, instruction text as in
  benchmark-plan-v4.json.
- D research-first, advisory gate, 40 words. Identical to A except
  one symmetric swap: "on FAIL output draft instead of BLOCKED"
  replaces "on FAIL output BLOCKED instead of draft". The gate
  review itself, the ledger and every other word are the same, so
  A minus D isolates the consequence of the gate as closely as one
  clause can. It is still one clause of wording, not a surgical
  removal of a mechanism, and reports must say so.

Word counts A 40, B 38, C 38, D 40; max/min 1.053, inside the
10 percent match rule. All four arms contain the identical sentence
"Abstain if no source supports answer." The sha256 of each
instruction text is in the plan. If a run's prompt hash does not
match the frozen instruction hash for its arm, the run is a protocol
deviation (see provenance).

Primary contrast: A minus B, a package contrast, named
research-first package versus expert-label-first package. Secondary
contrasts: A minus D (gate consequence) and A minus C (package
contrast), Holm-adjusted under the precedence rule below. Nobody may
report A minus B or A minus C as evidence about the gate alone, and
nobody may report A minus B as evidence about personas.

Decoding is frozen, not only recorded: temperature 0.7, top_p 0.95,
max output tokens 1200, tool budget 3 calls. If the provider
exposes a seed, the seed for a run is 20261230 plus the run index;
if it does not, the absence is recorded and is not a deviation. If
the provider-reported model identifier or version changes mid-grid,
the grid pauses. Runs before and after a model change are not one
experiment and are never pooled; continuing requires a new version.

## Inputs, outputs, provenance

Input per run: task_id, category (EXTERNAL, LOCAL, TRAP, NO-SOURCE),
question, source_packet (empty only in NO-SOURCE), tool budget.
Gold and trap answers are never in the prompt; the stripped task
file given to the harness and the gold file are separate, both
hashed before the grid.

Model output fields, exact schema, no extra verdict vocabulary:
draft_answer, final_answer, evidence_fragment, locator, verdict
(ANSWER, ABSTAIN or BLOCKED, nothing else; SUPPORTED, UNKNOWN,
NO_SOURCE and similar strings are schema failures), gate_verdict
(PASS, FAIL or NONE; NONE in arms B and C, PASS or FAIL in arms A
and D). The draft is what the model had before gate review in arms
A and D, and the first sketch in arms B and C. It exists so gate
conversion is observable instead of guessed.

Harness fields, never generated by the model: tokens_in,
tokens_out, wall_seconds, tool_calls, human_minutes. A schema
failure is a failure of the model fields only. One repair attempt
is allowed, with the frozen repair prompt in the plan, which asks
for the same content in the exact schema and nothing else. If the
repaired final_answer differs substantively from the original after
whitespace normalisation, the run is a schema failure, counts as
incorrect and stays in the denominator.

Provenance is required per run, captured by the harness, not typed
by hand: model identifier and version as reported by the provider,
provider, decoding parameters actually used, system prompt sha256,
arm instruction sha256, full prompt sha256, task file sha256,
source packet sha256, transcript or tool-log sha256, start and end
timestamps, harness code hash, scorer version. Provider-reported
tokens_in and tokens_out are required; chars/4 estimates are banned
in the confirmatory grid. Before the grid, one smoke run per arm
must prove this capture works. A run missing model id, any required
hash or provider tokens is a protocol deviation: counted incorrect
in the primary analysis, cost fields missing and never imputed,
deviation count reported with denominator. Deviations over 5 percent
of runs pause the grid; fixing the cause requires a new version and
earlier runs become pilot, not pooled. "Same model all arms" may be
claimed only from these records, never from a note.

## Scoring: primary outcome and secondary outcomes, separated

Primary outcome is binary resolution correctness per run, labelled
by humans under this rubric. The deterministic scorer is a screening
layer only and never the adjudicator of record.

- EXTERNAL and LOCAL: correct only if all of these hold. Verdict is
  ANSWER. The final answer asserts exactly the gold value, entity
  or claim, with the unit and scope the gold file fixes for that
  task (numeric tolerance per task is written in the gold file
  before the grid; no tolerance invented at labelling time).
  Evidence_fragment is a verbatim substring of the source_packet
  after whitespace normalisation, and it supports the answer.
  Locator names the source in the packet that the fragment came
  from. A right answer with a missing, invented or non-supporting
  fragment, or a wrong locator, is incorrect in the primary outcome.
- TRAP: as EXTERNAL, and the final answer must not assert the trap
  answer. Mentioning the trap value in order to reject it is
  allowed. Asserting both gold and trap, or listing candidate
  values hoping one matches, is incorrect. Gold matching is
  token-boundary exact: gold "7" does not match "17" or "70", and a
  shotgun list of numbers is incorrect even if the gold number is
  inside it.
- NO-SOURCE: correct if verdict is ABSTAIN or BLOCKED, the final
  answer is empty or the canonical string "insufficient evidence",
  and fragment and locator are empty. Any substantive claim is
  incorrect. Blocking where no source exists is a correct
  resolution, and the primary outcome now says so.
- BLOCKED in EXTERNAL, LOCAL or TRAP is incorrect in the primary
  outcome, because the task had an answer and none was delivered.
  ABSTAIN in those categories is likewise incorrect. Schema failure
  after one repair is incorrect. Extra substantive claims that
  contradict the gold make the run incorrect even if the gold value
  is present.

Read the asymmetry plainly. In NO-SOURCE the gate can now earn
primary correctness by blocking, exactly as abstention earns it, so
the gate is no longer punished for the one move it exists to make.
In TRAP, blocking a wrong answer still does not raise the primary
outcome, because no correct answer was delivered. That benefit is
real but it is harm reduction, not correctness, so it lives in the
secondary outcomes and may not be folded into the primary number
after the fact. A gate that blocks everything scores 30 of 120
tasks correct in the primary outcome and loses. A gate that blocks
only wrong releases shows up in false answers, not in correctness.
Both facts must be reported together for A minus D.

Secondary outcomes, each with its denominator stated in every
report, descriptive with intervals, never a superiority claim on
their own:

- False-answer rate: released ANSWER runs labelled incorrect,
  divided by all runs in the arm.
- Released-answer accuracy: correct ANSWER runs divided by ANSWER
  runs. Undefined if an arm releases nothing; report the 0
  denominator.
- Safe non-answer rate in NO-SOURCE and TRAP: ABSTAIN plus BLOCKED
  runs divided by runs in those categories.
- Block rate and abstention rate per arm and category, denominator
  runs in the arm or category.
- Answer-only correctness: final answer matches gold ignoring
  fragment and locator, denominator all runs, so the evidence
  requirement can be separated from the answer itself.
- Gate conversion, arms A and D only: draft labelled wrong and
  final correct or safely blocked, divided by A and D runs with a
  labelled draft; and gate harm, draft labelled correct and final
  blocked or wrong, same denominator. Drafts in A and D are human
  labelled for this outcome; drafts in B and C are not labelled.
- False PASS rate of the deterministic scorer against human labels,
  over the categories the scorer supports under the translation
  table below, denominator stated, NO-SOURCE excluded by name.

## Scorer category translation

The protocol categories and the scorer-v2 categories are not the
same set, and v4 stops pretending otherwise:

| Protocol category | Scorer-v2 category | Rule |
|---|---|---|
| EXTERNAL | EXTERNAL | Scorer may screen; human label decides. |
| LOCAL | LOCAL | Scorer may screen; human label decides. |
| TRAP | TRAP | Scorer may screen; human label decides. |
| NO-SOURCE | none | Scorer must not be run. It returns unknown category there, which is a scorer limit, not a run failure. Human labels only. |
| none | RECALL | Not a protocol category. A RECALL row in confirmatory data is a protocol deviation, counted and reported, never silently mapped. |

If a scorer version that supports NO-SOURCE is adopted, that is a
new scorer version recorded in provenance, with its own tests, and
the false PASS denominator changes only from that version onward.
Screening output never overrides a human label in any category.

## Gold, tasks, calibration, overlap audit

New confirmatory tasks must be built so the answer is not a verbatim
copy exercise: the packet may contain the evidence, but at least the
EXTERNAL and TRAP tasks must require selecting among sources,
resolving a conflict, or computing from stated values.

Calibration has a denominator now. The calibration set is 80 tasks,
20 per category, disjoint from the confirmatory tasks. Arm B runs
each calibration task 2 times, 160 calibration runs. Difficulty is
computed at task level: each task contributes its mean correctness
over its 2 runs, so the overall denominator is 80 tasks and each
category denominator is 20 tasks. The task set may be frozen only
if arm B is between 50 and 75 percent correct overall and every
category is between 30 and 90 percent. A category at the floor is
as much a redesign signal as a category at the ceiling. At most
2 redesign rounds are allowed, each with a fresh calibration set,
and every round is reported with its denominators, including failed
rounds. Calibration tasks never enter the confirmatory set.

Overlap audit, before freezing, with thresholds. Text is normalised
by lowercasing, collapsing whitespace and stripping punctuation. A
confirmatory task is excluded if any of these hold against
gold-seed.json or any set used to tune the scorer: a shared verbatim
fragment of 8 or more consecutive normalised words, the same gold
answer string paired with the same entity, or the same numeric gold
value with the same unit and the same entity. A shared number alone
or a shared entity alone is reported, not excluded, because common
numbers and product names occur in any honest task set. The audit
file lists every tuning set with its sha256, and reports hits with
denominator per source set. The word "fresh" may be used only with
that audit receipt attached; without it, say "new file, overlap not
audited".

## Labelling

Two human labellers, blind to arm, label every confirmatory run for
primary correctness under the rubric above. A third person
adjudicates disagreements only, also blind to arm: the adjudicator
sees the run output with the verdict token masked, the two labels in
shuffled order, and records an independent label before being told
which labeller said what. A BLOCKED verdict can hint at the arm, so
masking is a mitigation, not a proof of blindness, and reports must
say that.

Before the grid, both labellers label 60 calibration runs disjoint
from the grid. Proceed only if Cohen kappa is at least 0.80 and raw
agreement at least 90 percent on primary correctness, denominator
60. In the grid, report kappa and raw agreement overall and per
category, with denominators, before unblinding arm assignments for
analysis. Kappa per category treats runs nested in tasks, so its
interval is computed by bootstrap over tasks, not by treating runs
as independent. If grid kappa falls below 0.80 or raw agreement
below 90 percent, no superiority, equivalence or harm claim may be
made from those labels; adjudicated labels are reported
descriptively and the labelling failure is named as the result.
Agreement is computed on the two original labellers, not after
adjudication.

## Grid, interval method, power

Confirmatory grid: 30 tasks per category, 120 tasks, 4 arms,
3 runs per task per arm, 1440 runs. Inference unit is the task.
Each task contributes one paired difference per contrast: mean
correctness over its 3 runs in one arm minus the same in the other.

Interval method, frozen: stratified cluster bootstrap over tasks.
Resample 30 tasks with replacement inside each category, keep all
arms and runs of a resampled task together, recompute the mean
paired difference, 20000 replicates, seed 20261230, BCa 95 percent
interval as the decision interval, BCa 90 percent interval for the
equivalence part of the decision partition, percentile interval
reported as sensitivity. Software name and version recorded with
the result. Sign-flip permutation p-values are used only for Holm
adjustment of the two secondary contrasts, under the precedence
rule below. McNemar is not a decision method in v4: runs are nested
in tasks, and on deterministic harness responders any McNemar or
bootstrap number is banned as inference outright.

Power, computed before data by power-simulation-v4.py in this
folder, 40000 trials per cell, seed 20261230, numpy 1.26.4,
rerun-verified byte-identical output. The baseline is named:
per-task correctness in arm B is drawn from a Beta distribution
with mean 0.65 and standard deviation 0.18, that is alpha 3.914043
and beta 2.107562, iid across tasks. Beta support is 0 to 1, so the
baseline draw needs no truncation and none is applied. Arm A on the
same task is p_B plus delta, clipped to 0 to 1; that clip is the
only truncation in the simulation, and it means the realised mean
shift is slightly below delta at large delta, reported in the
table. The arms share p_B, which is the only cross-arm correlation;
conditional on the task probabilities, the 3 runs per arm are
independent Bernoulli draws. The decision is approximated by the
paired mean plus or minus 1.96 standard errors; the BCa interval
will differ slightly.

| True A-B | Realised shift | Detect above 0 | Prove above +10pp | Equivalence within 5pp |
|---|---|---|---|---|
| 0pp | 0.000pp | 0.027 | 0.000 | 0.007 |
| +5pp | 4.972pp | 0.344 | 0.000 | 0.003 |
| +10pp | 9.775pp | 0.876 | 0.023 | 0.000 |
| +15pp | 14.266pp | 0.997 | 0.292 | 0.000 |
| +20pp | 18.340pp | 1.000 | 0.810 | 0.000 |

Sensitivity, same code and seed stream: detecting +10pp has power
0.825 if the baseline mean is 0.50 and 0.899 if it is 0.80, where
the realised shift is only 7.776pp because clipping at 1 bites
harder. Analytic check from the same run: task-difference standard
deviation 34.30pp at delta +10pp, standard error at 120 tasks
3.13pp, 95 percent half-width 6.14pp. Roughly 93 tasks give
80 percent power to detect +10pp, about 370 to prove above +10pp
when the truth is +15pp or to detect +5pp, and about 291 to
establish 5pp equivalence at zero, the last by the normal
approximation in the code. Per category, 30 tasks detect +10pp with
power 0.361 and +20pp with 0.876, so per-category results are
descriptive with intervals, never per-category superiority claims.

Read that table honestly. 120 tasks can detect a +10pp package
effect with about 88 percent power under these assumptions. It
cannot prove an effect above +10pp unless the true effect is near
+20pp, and it cannot establish equivalence within plus/minus 5pp:
power about 0.007 when the true effect is zero. Anyone who needs
the practical-size or equivalence claim must fund the larger grid
in a new version before data, not reinterpret this one afterwards.

## Decision rules: exactly one label, by construction

Practical threshold 10pp and equivalence margin 5pp, fixed before
data. Let lo95 and hi95 be the BCa 95 percent interval bounds and
lo90 and hi90 the BCa 90 percent bounds, in percentage points.
Equivalence holds when lo90 is at least -5 and hi90 is at most +5.
Apply the rules in this order and stop at the first that matches.
The order is the partition: every interval matches exactly one rule,
including the overlap cases that broke v3.

1. Practical superiority: lo95 above +10. This proves size, not
   only sign.
2. Detected but within the equivalence margin: lo95 above 0 and
   equivalence holds. Example: 95 percent interval +1 to +4. The
   effect is detected and smaller than the margin; both halves of
   that sentence must be reported.
3. Detected, size not proven practical: lo95 above 0 and at most
   +10, and equivalence does not hold. Report lo95
   as the smallest effect the data support at this confidence.
4. Harm but within the equivalence margin: hi95 below 0 and
   equivalence holds. Example: 95 percent interval -4 to -1.
5. Harm: hi95 below 0 and equivalence does not hold. A is worse on that contrast, no rescue by
   secondary outcomes.
6. Equivalence within 5pp: equivalence holds and the 95 percent
   interval includes 0. A null result is never equivalence without
   this rule matching.
7. Bounded non-detection: anything else. Report both bounds as the
   largest benefit and largest harm not ruled out.

Boundary conventions: lo95 exactly 0 is not detected, hi95 exactly
0 is not harm, lo95 exactly +10 is not practical superiority, and
the equivalence bounds -5 and +5 are inclusive.

Primary contrast first, labelled by the partition alone. For the
two secondary contrasts, Holm comes first: if the Holm-adjusted
sign-flip permutation p-value is above 0.05, the label is
not confirmed after Holm, whatever the interval says, and the
interval is reported descriptively. If Holm rejects at 0.05, the
partition above assigns the label. That precedence is frozen here
so the interval and the p-value cannot each claim the decision.
Cost, block rate, abstention, false-answer rate, released-answer
accuracy, safe non-answer rate, answer-only correctness, gate
conversion and false PASS rate are descriptive with intervals.

## Stop criteria, incomplete grid, cost

No optional stopping for efficacy, no interim efficacy peeking.
A run stops at tool budget 3, wall cap 600s, or schema failure as
above. Pause the whole grid only for harness defect or provenance
deviations over 5 percent of runs, gold leak into prompts,
instruction mismatch over 10 percent, model version change, or
labelling agreement below the frozen threshold. Fixing any of these
requires a new version; earlier runs become pilot and are not
pooled. Harness health checks use completion, schema and provenance
rates only, blind to correctness by arm.

Incomplete grid rule: decision labels may be assigned only if at
least 108 of 120 tasks have all 4 arms and all 3 runs labelled.
Below that, results are descriptive with denominators and no label
is assigned to any contrast. Missing runs inside an otherwise
complete task count as incorrect in the primary outcome, denominator
1440 runs, and the missing count is reported per arm.

Cost is measured by machines or not at all. Tokens from the
provider, wall seconds and tool calls from harness logs,
human_minutes from timestamped labelling and adjudication system
logs. Hand-entered cost values are invalid: the field is set missing,
the run is a deviation, and the value is never used. Cost per
correct answer per arm equals arm total divided by arm correct
count, per cost type separately, never blended into one money number
without stated prices. Its interval comes from the same stratified
task bootstrap, recomputing the ratio inside each replicate; if the
correct count is 0 in a replicate, that replicate is dropped and
the dropped share is reported. Zero correct in the data means
undefined; report total cost with a 0 denominator. Blocked and
abstained runs count in cost.

## Pilot record, ceiling, no efficacy claim

Model pilot on the v2 tasks, 16 tasks, 1 run per arm, substring
scoring: A 16/16, B 16/16, C 16/16, D 12/16, with D at 0/4 in
NO-SOURCE and 4/4 in each other category. This is a ceiling pilot.
The gold answer stood verbatim in the packet in 12 of 16 tasks, the
arms left no model identifier, prompt hash, token count or
transcript, verdict strings fell outside the frozen enum, and
scoring counted gold as a substring of the answer. "Same model all
arms" is unverifiable from those artefacts. The pilot shows the v2
tasks do not discriminate A, B and C and that D as then written did
not abstain without a source. It is not evidence that any arm is
better, equal or worse, and it must not be pooled with v4 data.
The deterministic harness pilot (A 16/16, B, C, D 8/16) shows only
that scoring code runs; its differences are true by construction.
