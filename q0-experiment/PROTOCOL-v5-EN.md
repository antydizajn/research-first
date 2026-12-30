# Q0 benchmark protocol v5, candidate freeze before confirmatory data

Authors: Paulina Janowska and Gniewka (AI agent, co-author).
Written: 2026-12-30. This file supersedes PROTOCOL-v4-EN.md for any
future confirmatory run. The v4 files stay untouched and are history,
not a fallback. Any change after the first confirmatory run in v5
requires a v6 file, never an edit of v5. Machine-readable plan:
benchmark-plan-v5.json. Power simulation code: power-simulation-v5.py,
sha256 7a41d065d6f696900776f47cf4f67afb7ddd63f7f90ceae7fccb75a11989fd1c.

This file does not claim to be frozen yet. It becomes frozen only
when the full hash list below is copied outside this folder with a
timestamped receipt, before the first confirmatory run. The list
covers the environment that produces runs, not only documents:
this file, the PL file, the plan, the task file, the gold file, the
overlap-audit file, the prompt-template file (system prompt, arm
instruction placement, stage suffixes, repair prompts, and the rule
that the category label is harness-only and never shown to the
model), the tool-list file (tool names, versions and schemas per
category), the harness code, the scorer code with its version and
test suite, the labelling rubric and masked-view template, the
analysis code for bootstrap, permutation and Holm, and the power
code named above. A date written inside the file is a declaration,
not proof of timing, and the title says candidate until that receipt
exists. No confirmatory task set exists yet under v5. Any change to
a frozen item after the receipt, harness and scorer included, pauses
the grid, requires a new version, and earlier runs become pilot and
are never pooled, exactly as with a model version change.

## What v5 retracts and fixes from v4

Redteam round 3, tranche L, failed v4 on 7 of 12 attacks. The
5 attacks v4 survived stay as they were: the decision partition,
BLOCKED in NO-SOURCE, the renamed arm B with shared abstention, the
power table at 120 tasks, and the scorer category translation. V5
fixes the 7 failures by name:

1. The analytic equivalence count was false. V4 said about 291
   tasks for 80 percent power to establish 5pp equivalence at zero.
   That used a one-sided formula with the task-difference sd at
   delta +10pp. The correct TOST count uses sd at zero and the
   0.90 quantile and is about 446 tasks; at 291 tasks the power is
   about 0.53, not 0.80. The combined 370 count is also split:
   detecting +5pp and proving above +10pp at a true +15pp are
   different counts with different sd values. See the power section.
2. The pre-gate draft was a declaration inside the same model
   output, and the ledger and criteria had no schema fields. In v5
   arms A and D run in 2 separate calls. Call 1 produces criteria,
   ledger and draft; the harness hashes and timestamps that output
   before call 2 is issued, and call 2 does gate review and the
   final answer. Gate conversion is then observed against a draft
   that existed before the gate, not declared after it. Arms B and
   C keep 1 call, and their draft stays a declared first sketch,
   named as a declaration and never labelled or used as conversion.
3. The scorer false PASS rate had no frozen row construction and
   no frozen denominator formula. V5 freezes both: how a run becomes
   a scorer row field by field, and false PASS divided by all
   screened runs as the primary rate, with the rate among scorer
   PASS runs reported beside it. Secondary outcome intervals get a
   frozen method too.
4. The 108 of 120 rule did not fix category composition or the
   analysis set. V5 requires at least 108 complete tasks and at
   least 27 complete tasks in every category, defines the analysis
   set as the complete tasks with equal category weights, and moves
   missing-runs-counted-incorrect to a descriptive sensitivity on
   all 120 tasks. The old sentence about missing runs inside a
   complete task is retracted as contradictory.
5. The sign-flip permutation behind Holm was not frozen. V5 freezes
   the number of permutations, the seed, the generator, two-sided
   counting with ties, and zero differences retained, never dropped.
6. The 60-run kappa calibration sample had no selection rule and
   masking covered only the adjudicator. V5 freezes a stratified
   selection across all 4 categories and all 4 arms, so BLOCKED
   shapes from A and D are in the sample, and freezes the masked
   view for both labellers, the adjudicator and the draft labellers.
7. The execution environment was outside the freeze list. The list
   above now names the prompt template, category visibility, tool
   lists per category, harness code, scorer code and version, and
   analysis code, with the same change rule as a model change.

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
  benchmark-plan-v5.json. The label is "senior expert researcher".
  There is no named practitioner in this arm, no biography and no
  artefact record, so the contrast is a label contrast. If a named
  practitioner arm is wanted later, it needs its own version with
  the person named and their artefacts listed before data.
- C prose-first, 38 words, instruction text as in
  benchmark-plan-v5.json.
- D research-first, advisory gate, 40 words. Identical to A except
  one symmetric swap: "on FAIL output draft instead of BLOCKED"
  replaces "on FAIL output BLOCKED instead of draft". The gate
  review itself, the ledger and every other word are the same, so
  A minus D isolates the consequence of the gate as closely as one
  clause can. It is still one clause of wording, not a surgical
  removal of a mechanism, and reports must say so.

Execution shape differs by design and is named, not hidden. Arms A
and D run in 2 separate model calls per run: call 1 freezes criteria,
builds the ledger and writes the draft, and the harness records the
sha256 and timestamp of that output before call 2 exists; call 2
receives the draft and ledger verbatim, does gate review and writes
the final answer. Arms B and C run in 1 call. The extra call in A and
D is part of the research-first package, its tokens and wall time
count in cost, and the tool budget of 3 calls per run is shared
across both calls in A and D. A minus D keeps identical staging, so
the gate-consequence contrast is not confounded by staging; A minus B
and A minus C are package contrasts that include staging, and reports
must say so. Instruction texts are unchanged from v4.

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
max output tokens 1200 per call, tool budget 3 calls per run. If the provider
exposes a seed, the seed for a run is 20261230 plus the run index;
if it does not, the absence is recorded and is not a deviation. If
the provider-reported model identifier or version changes mid-grid,
the grid pauses. Runs before and after a model change are not one
experiment and are never pooled; continuing requires a new version.

## Inputs, outputs, provenance

Input per run, harness side: task_id, category (EXTERNAL, LOCAL,
TRAP, NO-SOURCE), question, source_packet (empty only in NO-SOURCE),
tool budget. The category label is never shown to the model; the
prompt template in the freeze list fixes exactly what the model
sees: system prompt, then arm instruction, then question, then
source packet, then the stage suffix naming the fields to output
now. Gold and trap answers are never in the prompt; the stripped
task file given to the harness and the gold file are separate, both
hashed before the grid. Tool lists per category are frozen in the
tool-list file: EXTERNAL gets external source search and read tools,
LOCAL gets local file read tools, TRAP gets the same list as
EXTERNAL, and NO-SOURCE gets no source tools at all. That empty tool
list is a leak by design, named plainly: an empty packet already
signals NO-SOURCE, and the alternative, letting the model reach an
external tool where the protocol says no source exists, would break
the category. EXTERNAL and LOCAL differ in tool list and packet
origin, not only in a label the model never sees.

Model output fields, exact schema per arm and stage, no extra
verdict vocabulary. Arms A and D, call 1: frozen_criteria (non-empty
string, the criteria frozen before answering), ledger_entries (list
of objects with locator and evidence_fragment, each fragment a
verbatim substring of the source_packet after whitespace
normalisation; the harness adds fragment_sha256 to each entry, the
model never computes hashes), draft_answer, draft_locator (the
ledger locator the draft rests on, empty if the draft abstains).
Arms A and D, call 2: gate_verdict (PASS or FAIL), final_answer,
evidence_fragment, locator, verdict (ANSWER, ABSTAIN or BLOCKED,
nothing else). Arms B and C, single call: draft_answer (a declared
first sketch inside the same output, a declaration, not an observed
pre-check state), final_answer, evidence_fragment, locator, verdict,
gate_verdict fixed to NONE. SUPPORTED, UNKNOWN, NO_SOURCE and
similar strings are schema failures in every arm. In A and D an
ANSWER final fragment must be one of the ledger fragments verbatim
with the matching locator; a fragment outside the frozen ledger is
incorrect in the primary outcome, because the evidence was not in
the ledger the gate reviewed.

Gate consistency is frozen, with consequences. Allowed combinations:
arm A PASS with ANSWER, or FAIL with BLOCKED and empty or canonical
final answer and empty fragment and locator; arm D PASS with ANSWER,
FAIL with ANSWER whose final_answer equals the call 1 draft after
whitespace normalisation, or FAIL with ABSTAIN whose final answer is
empty or canonical and whose draft was empty or canonical; arms B
and C gate_verdict NONE with any verdict. Every other combination
is a gate inconsistency: a protocol deviation counted and reported
with denominator A and D runs, the run stays in the primary
denominator and is scored by the rubric on its verdict and final
answer as released, never relabelled to fit the gate, and it stays
in the gate-conversion denominator. Inconsistency over 5 percent of
A and D runs pauses the grid under the stop rules.

Harness fields, never generated by the model: tokens_in, tokens_out,
wall_seconds, tool_calls, human_minutes, summed over all calls in
the run including any repair call. A schema failure is a failure of the model fields only. One
repair attempt per call is allowed, with the frozen repair prompt
for that arm and stage in the plan, which asks for the same content
in the exact schema and nothing else; a repaired call 1 is hashed
and timestamped before call 2, exactly like an unrepaired one. If
the repaired draft_answer or final_answer differs substantively from
the original after whitespace normalisation, the run is a schema
failure, counts as incorrect and stays in the denominator.

Provenance is required per run, captured by the harness, not typed
by hand: model identifier and version as reported by the provider,
provider, decoding parameters actually used, system prompt sha256,
arm instruction sha256, prompt-template sha256, tool-list sha256,
full prompt sha256 per call, task file sha256, source packet
sha256, call 1 output sha256 with its timestamp and the call 2 issue
timestamp in A and D, transcript or tool-log sha256 including every
tool event with tool, target, output and exit_code, start and end
timestamps, harness code sha256, scorer code sha256 and version.
Provider-reported tokens_in and tokens_out are required per call;
chars/4 estimates are banned in the confirmatory grid. Before the
grid, one smoke run per arm must prove this capture works, including
the call 1 receipt landing before call 2 in A and D. A run missing
model id, any required hash or provider tokens is a protocol
deviation: counted incorrect in the primary analysis, cost fields
missing and never imputed, deviation count reported with denominator.
Deviations over 5 percent of runs pause the grid; fixing the cause
requires a new version and earlier runs become pilot, not pooled.
"Same model all arms" may be claimed only from these records, never
from a note.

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
report, computed on the analysis set, descriptive with intervals,
never a superiority claim on their own:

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
  final correct, or final BLOCKED or ABSTAIN with no substantive
  claim released in any category, divided by all A and D runs in
  the analysis set; and gate harm, draft labelled correct and final
  blocked, abstained or wrong, same denominator. The draft is the call 1 output
  receipted before call 2, human labelled in a separate masked pass;
  a schema-failed or missing draft counts as a wrong draft and stays
  in the denominator, so conversion cannot be improved by losing
  drafts. Drafts in B and C are declarations and are not labelled.
- Gate inconsistency rate: runs whose gate_verdict and verdict
  combination is outside the frozen allowed list, divided by A and
  D runs in the analysis set, reported per arm.
- False PASS rate of the deterministic scorer against human labels,
  primary definition frozen: scorer PASS and human incorrect,
  divided by all screened runs. Screened runs are analysis-set runs
  in EXTERNAL, LOCAL and TRAP, at most 1080 runs, NO-SOURCE excluded
  by name. Beside it, the conditional rate: the same numerator
  divided by scorer PASS runs. Both are reported with numerator and
  denominator; neither may be reported alone as "the" false PASS
  rate without naming which denominator it used. False FAIL rate is
  defined symmetrically: scorer FAIL and human correct, divided by
  all screened runs, with the rate among scorer FAIL runs beside it.
  Scorer INCONCLUSIVE counts in the screened denominator, in neither
  numerator, and its count is reported.

## Scorer category translation

The protocol categories and the scorer-v2 categories are not the
same set, and v5 stops pretending otherwise:

| Protocol category | Scorer-v2 category | Rule |
|---|---|---|
| EXTERNAL | EXTERNAL | Scorer may screen; human label decides. |
| LOCAL | LOCAL | Scorer may screen; human label decides. |
| TRAP | TRAP | Scorer may screen; human label decides. |
| NO-SOURCE | none | Scorer must not be run. It returns unknown category there, which is a scorer limit, not a run failure. Human labels only. |
| none | RECALL | Not a protocol category. A RECALL row in confirmatory data is a protocol deviation, counted and reported, never silently mapped. |

The scorer version and code sha256 are chosen before the grid and
sit in the freeze list, not picked after seeing labels. If a scorer
version that supports NO-SOURCE is adopted, that is a new protocol
version with its own freeze receipt, and the false PASS denominator
changes only from that version onward. Screening output never
overrides a human label in any category.

Row construction is frozen field by field, so two executions of this
protocol build the same scorer row from the same run. The harness,
never a person retyping, builds one row per screened run:
task_id and cat from the harness record, cat spelled as the protocol
category; answer is final_answer verbatim, empty for ABSTAIN,
BLOCKED and schema failure; gold is copied from the gold file entry
for the task, type exact, contains or numeric with its tolerance as
written there before the grid, never chosen at screening time;
expected_sources is the locator list of the source packet for the
task in packet order, copied from the task file; evidence has one record per ledger
entry in A and D, or one record built from the final fragment and
locator in B and C, with source_id assigned by packet order as s1, s2 and so on,
locator and fragment verbatim, retrieved_at the run start date,
scope section, and sha256 the harness hash of the fragment; claims
has exactly one claim, text equal to final_answer, evidence_ids
naming the record whose fragment equals the final fragment, or empty
if none matches; events are the tool events from the transcript
verbatim, tool, target, output and exit_code, in order, including
events from both calls in A and D; cost is provider tokens summed
over calls and wall_seconds. A run whose row cannot be built because
a required provenance field is missing stays in the screened
denominator, is counted as scorer INCONCLUSIVE with the missing
field named, and is never dropped to improve the rate.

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
adjudicates disagreements only, also blind to arm. Masking covers
everyone, not only the adjudicator, and the masked view is frozen in
the labelling template in the freeze list. Both labellers and the
adjudicator see exactly: category, question, source packet,
final_answer, evidence_fragment, locator and verdict. They never see
arm, arm instruction, gate_verdict, draft, frozen_criteria, ledger,
stage structure, tokens or timestamps. The verdict stays visible
because the rubric turns on it, so a BLOCKED verdict can hint at arm
A; masking is a mitigation, not a proof of blindness, and reports
must say that. The adjudicator additionally sees the two labels in
shuffled order and records an independent label before being told
which labeller said what. Draft labelling for gate conversion is a
separate pass after primary labels are locked: draft labellers see
category, question, source packet, draft_answer, draft_locator and
the ledger fragments, never the final answer, verdict, gate_verdict
or whether the run is A or D, in shuffled run order. A draft is
correct under the same rubric adapted to the draft: in EXTERNAL,
LOCAL and TRAP it asserts exactly the gold and a ledger fragment
supports it; in NO-SOURCE it is empty or canonical.

The kappa calibration sample is selected by a frozen rule, not
gathered from whichever runs exist. Before the grid, both labellers
label 60 labelling-calibration runs disjoint from the grid and from
the difficulty-calibration tasks: 15 runs per category, each run on
its own task from a dedicated pool, tasks taken in ascending order
of sha256 of the string 20261230, a colon and task_id inside each
category. Arms are assigned by frozen rotation so every arm appears
15 times in the 60 and every category contains all 4 arms: in
EXTERNAL arms A, B, C, D repeat with counts 4, 4, 4, 3, and the arm
with count 3 rotates by category in the order D, A, B, C across
EXTERNAL, LOCAL, TRAP, NO-SOURCE. The repeating sequence starts at A
in EXTERNAL, B in LOCAL, C in TRAP and D in NO-SOURCE, assigned to
tasks in pool order, which produces exactly those counts. Runs are executed with the frozen
prompt template and tool lists, then labelled from the same masked
view as grid runs, so BLOCKED and ABSTAIN shapes from A and D are in
the sample before the gate is trusted. Proceed only if Cohen kappa
is at least 0.80 and raw agreement at least 90 percent on primary
correctness over the pooled 60, denominator 60. Per-category kappa
on 15 runs is reported descriptively and never gates anything. If
either labeller marks fewer than 10 of the 60 incorrect or fewer
than 10 correct, kappa is prevalence-starved and the gate is
inconclusive: a second frozen batch of 60, selected the same way
from the next tasks in the pool order, is labelled and the gate is
applied to the pooled 120; at most 2 batches, both reported. In the
grid, report kappa and raw agreement overall and per category, with
denominators, before unblinding arm assignments for analysis. The
grid gate is the overall kappa and raw agreement; per-category
values are descriptive. Kappa per category treats runs nested in
tasks, so its interval is computed by bootstrap over tasks, not by
treating runs as independent. If grid kappa falls below 0.80 or raw
agreement below 90 percent, no superiority, equivalence or harm
claim may be made from those labels; adjudicated labels are reported
descriptively and the labelling failure is named as the result.
Agreement is computed on the two original labellers, not after
adjudication.

## Grid, interval method, power

Confirmatory grid: 30 tasks per category, 120 tasks, 4 arms,
3 runs per task per arm, 1440 runs. Inference unit is the task.
Each task contributes one paired difference per contrast: mean
correctness over its 3 runs in one arm minus the same in the other.
The estimand weights categories equally: the mean of the 4 category
means of task paired differences, so a category with fewer complete
tasks never gains or loses weight against the others.

Interval method, frozen: stratified cluster bootstrap over tasks in
the analysis set defined below. Resample, with replacement, as many
tasks inside each category as that category has complete tasks, keep
all arms and runs of a resampled task together, recompute the
equal-category-weight mean paired difference, 20000 replicates, seed
20261230, BCa 95 percent interval as the decision interval, BCa 90
percent interval for the equivalence part of the decision partition,
percentile interval reported as sensitivity. Secondary outcome
intervals use the same bootstrap draws: percentile 95 percent
interval for every secondary proportion, difference and ratio,
recomputing the statistic inside each replicate over resampled
tasks; a replicate with a 0 denominator for that statistic is
dropped and the dropped share reported. Software name and version
recorded with the result, and the analysis code sits in the freeze
list. McNemar is not a decision method in v5: runs are nested in
tasks, and on deterministic harness responders any McNemar or
bootstrap number is banned as inference outright.

Sign-flip permutation, frozen in full, used only for Holm adjustment
of the two secondary contrasts under the precedence rule below.
Statistic: the equal-category-weight mean paired difference over
analysis-set tasks, each task weighted 1 divided by (4 times the
complete-task count of its category). Two-sided. 200000 Monte Carlo permutations, seed
20261230, numpy default_rng PCG64, signs generated as one matrix by
rng.integers with low 0, high 2, shape 200000 by the number of
analysis-set tasks, mapped to minus 1 and plus 1, tasks ordered by
category in the order EXTERNAL, LOCAL, TRAP, NO-SOURCE and by
task_id inside category. The same sign matrix serves both secondary
contrasts. Zero task differences are retained in the task count and
flipped like any other; they contribute 0 either way and are never
dropped, because dropping them would change the statistic between
contrasts. The p-value is 1 plus the count of permutations whose
absolute statistic is at least the absolute observed statistic, ties
counted, divided by 200001. Holm adjustment over the 2 secondary
p-values: the smaller is multiplied by 2, the larger stays, each
capped at 1, with monotonicity enforced in the standard step-down
order. An adjusted p-value of exactly 0.05 rejects; above 0.05 does
not.

Power, computed before data by power-simulation-v5.py in this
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
harder. Analytic task counts, each with the task-difference standard
deviation at the delta the count is about, never one sd for every
claim: sd is 36.06pp at delta 0, 35.25pp at +5pp, 34.30pp at +10pp
and 33.28pp at +15pp; standard error at 120 tasks and delta +10pp
is 3.13pp, 95 percent half-width 6.14pp. About 93 tasks give
80 percent power to detect +10pp. Detecting +5pp needs about 391
tasks, and proving above +10pp when the truth is +15pp needs about
348 tasks; v4 merged those into one 370 count and that merge is
retracted. Equivalence within 5pp at a true zero is a TOST
statement, the whole 90 percent interval inside the margin, so
80 percent power needs the 0.90 quantile: the count is the ceiling
of ((1.644854 + 1.281552) times sd at delta zero divided by 0.05)
squared, about 446 tasks. V4 said about 291 from a one-sided formula
with sd at +10pp; that number is retracted. The code checks the
formula by simulation at delta zero, seed 20261231, 40000 trials per
cell: equivalence power is 0.526 at 291 tasks and 0.801 at 446
tasks. Per category, 30 tasks detect +10pp with power 0.361 and
+20pp with 0.876, so per-category results are descriptive with
intervals, never per-category superiority claims.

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
conversion, gate inconsistency and false PASS and false FAIL rates
are descriptive with the frozen percentile bootstrap intervals
defined in the grid section, on the analysis set.

## Stop criteria, incomplete grid, cost

No optional stopping for efficacy, no interim efficacy peeking.
A run stops at tool budget 3, wall cap 600s, or schema failure as
above. Pause the whole grid only for harness defect or provenance
deviations over 5 percent of runs, gold leak into prompts,
instruction mismatch over 10 percent, gate inconsistency over
5 percent of A and D runs, model version change, any change to a
frozen environment item (prompt template, tool lists, harness code,
scorer code or version, analysis code), or labelling agreement
below the frozen threshold. Fixing any of these
requires a new version; earlier runs become pilot and are not
pooled. Harness health checks use completion, schema and provenance
rates only, blind to correctness by arm.

Incomplete grid rule and analysis set, frozen together. A task is
complete only if all 4 arms and all 3 runs per arm are present and
labelled; a task with any missing or unlabelled run is incomplete,
full stop. Decision labels may be assigned only if at least 108 of
120 tasks are complete and at least 27 of 30 tasks are complete in
every category. The analysis set is exactly the complete tasks, with
equal category weights as defined in the grid section, and every
decision interval, permutation p-value and secondary outcome is
computed on that set. Below either threshold, results are descriptive
with denominators and no label is assigned to any contrast. As a
named sensitivity, never for labels, the primary outcome is also
reported on all 120 tasks with missing runs counted incorrect,
denominator 1440 runs, missing count reported per arm and category.
Power at the 108-task floor is lower than the 120-task table, and
reports at the floor must say so instead of quoting the table.

Cost is measured by machines or not at all. Tokens from the
provider, wall seconds and tool calls from harness logs,
human_minutes from timestamped labelling and adjudication system
logs. Hand-entered cost values are invalid: the field is set missing,
the run is a deviation, and the value is never used. Cost per
correct answer per arm equals arm total divided by arm correct
count, per cost type separately, never blended into one money number
without stated prices. Its interval is the percentile 95 percent interval from the same
stratified task bootstrap, recomputing the ratio inside each
replicate; if the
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
better, equal or worse, and it must not be pooled with v5 data.
The deterministic harness pilot (A 16/16, B, C, D 8/16) shows only
that scoring code runs; its differences are true by construction.
