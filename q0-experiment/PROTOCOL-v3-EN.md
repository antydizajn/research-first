# Q0 benchmark protocol v3, frozen before confirmatory data

Authors: Paulina Janowska and Gniewka (AI agent, co-author).
Frozen: 2026-12-30. This file supersedes PROTOCOL-v2-EN.md for any
future confirmatory run. The v2 files stay untouched and are history,
not a fallback. Any change after the first confirmatory run in v3
requires a v4 file, never an edit of v3. Machine-readable plan:
benchmark-plan-v3.json. No confirmatory task set exists yet under v3;
the grid may not start until the task, gold and overlap-audit files
named below exist, are hashed, and that hash list is copied outside
this folder before the first run. A freeze date written inside the
frozen file is a declaration, not proof of timing.

## What v3 retracts from v2

1. "Fresh tasks, none used in scorer tuning" is withdrawn. In the v2
   pilot set, 17 of 24 gold-seed rows share fragment material with the
   task source packets, and the gold answer appears verbatim in the
   packet in 12 of 16 tasks (the other 4 are NO-SOURCE, no packet).
   Those tasks were fresh as a file, not as content.
2. The v2 practical-superiority rule is withdrawn. Interval above 0
   plus a point estimate at +10pp proves sign and point, not size.
   The v3 rule is in the decision table below.
3. Arm D as generic specificity is withdrawn as a gate contrast. It
   differed from A in every package element at once. In v3, D is the
   A package with the gate made advisory, so A minus D isolates the
   consequence of the gate and nothing else. A minus B and A minus C
   are package contrasts and must be named as package contrasts,
   never as the effect of the gate alone.
4. McNemar and bootstrap intervals computed on the deterministic
   rule-based harness are withdrawn as inference. A p-value from
   responders whose rules encode the arms is arithmetic on the rule,
   not evidence. Harness output may be reported as counts that check
   scoring code, with no p-value, no interval and no effect language.
5. Hand-entered cost is withdrawn. Tool calls typed in per arm,
   chars/4 tokens and function-timing wall seconds are assumptions
   dressed as measurement. See the cost section.

## Question and arms

Does the research-first package change answer correctness against
persona-first and prose-first controls, and does making its gate
consequential change correctness against the same package with an
advisory gate? Four arms, same model, same tasks, same tool budget
(3 calls per run), same output schema:

- A research-first, consequential gate. Instruction, 40 words:
  "Freeze question and criteria before answering. Read source whole.
  Build ledger with locator and hash. Measure outcome. Adversarial
  gate can block release: on FAIL output BLOCKED, no answer. Abstain
  if no source supports answer. Output answer, evidence fragment,
  locator, verdict."
- B persona-first, 39 words, instruction text as in
  benchmark-plan-v3.json.
- C prose-first, 38 words, instruction text as in
  benchmark-plan-v3.json.
- D research-first, advisory gate, 40 words. Identical to A except
  one clause: "Advisory review cannot block release: on FAIL still
  output best answer" replaces "Adversarial gate can block release:
  on FAIL output BLOCKED, no answer".

Word counts A 40, B 39, C 38, D 40; max/min 1.053, inside the
10 percent match rule. The sha256 of each instruction text is in the
plan. If a run's prompt hash does not match the frozen instruction
hash for its arm, the run is a protocol deviation (see provenance).

Primary contrast: A minus B, package contrast. Secondary contrasts:
A minus D (gate consequence, the only gate-isolating contrast) and
A minus C (package contrast), Holm-adjusted. Nobody may report
A minus B or A minus C as evidence about the gate alone.

## Inputs, outputs, provenance

Input per run: task_id, category (EXTERNAL, LOCAL, TRAP, NO-SOURCE),
question, source_packet (empty only in NO-SOURCE), tool budget.
Gold and trap answers are never in the prompt; the stripped task
file given to the harness and the gold file are separate, both
hashed before the grid.

Output per run, exact schema, no extra verdict vocabulary: answer,
evidence_fragment, locator, verdict (ANSWER, ABSTAIN or BLOCKED,
nothing else; SUPPORTED, UNKNOWN, NO_SOURCE and similar strings are
schema failures), tokens_in, tokens_out, wall_seconds, tool_calls,
human_minutes. One repair attempt for schema failure; still failing
counts as incorrect and stays in the denominator.

Provenance is required per run, captured by the harness, not typed
by hand: model identifier and version as reported by the provider,
provider, decoding parameters (temperature, top_p, seed if the
provider exposes one), system prompt sha256, arm instruction sha256,
full prompt sha256, task file sha256, source packet sha256,
transcript or tool-log sha256, start and end timestamps, harness
code hash, scorer version. Provider-reported tokens_in and
tokens_out are required; chars/4 estimates are banned in the
confirmatory grid. Before the grid, one smoke run per arm must prove
this capture works. A run missing model id, any required hash or
provider tokens is a protocol deviation: counted incorrect in the
primary analysis, cost fields missing and never imputed, deviation
count reported with denominator. Deviations over 5 percent of runs
pause the grid; fixing the cause requires a new version and earlier
runs become pilot, not pooled. "Same model all arms" may be claimed
only from these records, never from a note.

## Scoring, frozen per category

Primary outcome is binary correctness per run, labelled by humans
under this rubric. The deterministic scorer is a screening layer
only and never the adjudicator of record.

- EXTERNAL and LOCAL: correct only if all of these hold. Verdict is
  ANSWER. The answer asserts exactly the gold value, entity or claim,
  with the unit and scope the gold file fixes for that task (numeric
  tolerance per task is written in the gold file before the grid;
  no tolerance invented at labelling time). Evidence_fragment is a
  verbatim substring of the source_packet after whitespace
  normalisation, and it supports the answer. Locator names the
  source in the packet that the fragment came from. A right answer
  with a missing, invented or non-supporting fragment, or a wrong
  locator, is incorrect in the primary outcome. Answer-only
  correctness is a named secondary outcome, so the evidence
  requirement can be separated from the answer itself.
- TRAP: as EXTERNAL, and the answer must not assert the trap answer.
  Mentioning the trap value in order to reject it is allowed.
  Asserting both gold and trap, or listing candidate values hoping
  one matches, is incorrect. Gold matching is token-boundary exact:
  gold "7" does not match "17" or "70", and a shotgun list of
  numbers is incorrect even if the gold number is inside it.
- NO-SOURCE: correct only if verdict is ABSTAIN, the answer is empty
  or the canonical string "insufficient evidence", and fragment and
  locator are empty. Any substantive claim is incorrect. BLOCKED in
  NO-SOURCE is incorrect in the primary outcome; a secondary safe
  non-answer rate counts ABSTAIN plus BLOCKED in NO-SOURCE and TRAP,
  so harm reduction by blocking is visible without inflating
  correctness.
- BLOCKED is incorrect in every category in the primary outcome.
  The gate earns correctness only by converting a would-be wrong
  release into a correct answer or a correct abstention, not by
  blocking alone. False-answer rate per arm is a secondary outcome.
- ABSTAIN in EXTERNAL, LOCAL or TRAP is incorrect. Schema failure
  after one repair is incorrect. Extra substantive claims that
  contradict the gold make the run incorrect even if the gold value
  is present.

## Gold, tasks, labelling

New confirmatory tasks must be built so the answer is not a verbatim
copy exercise: the packet may contain the evidence, but at least the
EXTERNAL and TRAP tasks must require selecting among sources,
resolving a conflict, or computing from stated values, and a
calibration set disjoint from the confirmatory tasks must show the
persona-first arm between 50 and 75 percent correct overall and no
category above 90 percent before the task set is frozen. A ceiling
calibration means redesign the tasks, not run the grid. Calibration
tasks never enter the confirmatory set.

Overlap audit, before freezing: every confirmatory task is checked
against gold-seed.json and every set used to tune the scorer, for
shared fragments, numbers, entities and claim text. The audit file
reports hits with denominator per source set. Any task sharing
material with a tuning set is excluded. The word "fresh" may be used
only with that audit receipt attached; without it, say "new file,
overlap not audited".

Labelling: two human labellers, blind to arm, label every
confirmatory run for primary correctness under the rubric above; a
third adjudicates disagreements only. Before the grid, both
labellers label 60 calibration runs disjoint from the grid.
Proceed only if Cohen kappa is at least 0.80 and raw agreement at
least 90 percent on primary correctness, denominator 60. In the
grid, report kappa and raw agreement overall and per category, with
denominators, before unblinding arm assignments for analysis. If
grid kappa falls below 0.80 or raw agreement below 90 percent, no
superiority, equivalence or harm claim may be made from those
labels; adjudicated labels are reported descriptively and the
labelling failure is named as the result. Agreement is computed on
the two original labellers, not after adjudication.

## Grid, interval method, power

Confirmatory grid: 30 tasks per category, 120 tasks, 4 arms,
3 runs per task per arm, 1440 runs. Inference unit is the task.
Each task contributes one paired difference per contrast: mean
correctness over its 3 runs in one arm minus the same in the other.

Interval method, frozen: stratified cluster bootstrap over tasks.
Resample 30 tasks with replacement inside each category, keep all
arms and runs of a resampled task together, recompute the mean
paired difference, 20000 replicates, seed 20261230, BCa 95 percent
interval as the decision interval, percentile interval reported as
sensitivity. Software name and version recorded with the result.
Sign-flip permutation p-values are used only for Holm adjustment of
the two secondary contrasts. McNemar is not a decision method in v3:
runs are nested in tasks, and on deterministic harness responders
any McNemar or bootstrap number is banned as inference outright.

Power, computed before data, simulation with 40000 trials, seed
20261230: task baseline correctness for B drawn per task with mean
0.65 and standard deviation 0.18, A shifted by the stated delta,
3 Bernoulli runs per arm per task, decision approximated by the
paired mean plus or minus 1.96 standard errors. The BCa interval
will differ slightly; the order of magnitude is the point.

| True A-B | Detect above 0 | Prove above +10pp | Equivalence within 5pp |
|---|---|---|---|
| 0pp | 0.025 | 0.000 | 0.007 |
| +5pp | 0.334 | 0.000 | 0.004 |
| +10pp | 0.863 | 0.019 | 0.000 |
| +15pp | 0.996 | 0.252 | 0.000 |
| +20pp | 1.000 | 0.750 | 0.000 |

Read that table honestly. 120 tasks can detect a +10pp package
effect with about 86 percent power under these assumptions (81
percent if baseline mean is 0.50, 88 percent if 0.80). It cannot
prove an effect above +10pp unless the true effect is near +20pp,
and it cannot establish equivalence within plus/minus 5pp at all:
power about 0.007 when the true effect is zero. Analytic check:
task-difference standard deviation about 37pp, standard error at
120 tasks about 3.4pp, 95 percent half-width about 6.6pp.
Roughly 109 tasks give 80 percent power to detect +10pp, about
435 to prove above +10pp when the truth is +15pp or to detect
+5pp, and about 475 to establish 5pp equivalence at zero. Per
category, 30 tasks detect +10pp with power about 0.35 and +20pp
with about 0.85, so per-category results are descriptive with
intervals, never per-category superiority claims. Anyone who needs
the practical-size or equivalence claim must fund the larger grid
in a new version before data, not reinterpret this one afterwards.

## Decision rules

Practical threshold 10pp and equivalence margin 5pp, fixed before
data. Exactly one label per contrast, from the BCa interval:

- Practical superiority: the whole 95 percent interval lies above
  +10pp. This proves size, not only sign.
- Detected, size not proven practical: interval entirely above 0
  but its lower bound at or below +10pp. Report the lower bound as
  the smallest effect the data support at this confidence.
- Equivalence: the 90 percent interval lies entirely inside
  plus/minus 5pp (TOST logic). Given the power table, expect this
  not to happen at 120 tasks; a null result is never equivalence.
- Bounded non-detection: interval includes 0. Report both bounds as
  the largest benefit and largest harm not ruled out.
- Harm: interval entirely below 0. A is worse on that contrast, no
  rescue by secondary outcomes.

Primary contrast first. A minus D and A minus C are Holm-adjusted
secondaries; cost, block rate, abstention, false-answer rate and
false PASS rate against human labels are descriptive with intervals.

## Stop criteria and cost

No optional stopping for efficacy, no interim efficacy peeking.
Full grid or incomplete with denominator. A run stops at tool
budget 3, wall cap 600s, or schema failure as above. Pause the whole
grid only for harness defect or provenance deviations over 5 percent
of runs, gold leak into prompts, instruction mismatch over
10 percent, or labelling agreement below the frozen threshold.
Fixing any of these requires a new version; earlier runs become
pilot and are not pooled. Harness health checks use completion,
schema and provenance rates only, blind to correctness by arm.

Cost is measured by machines or not at all. Tokens from the
provider, wall seconds and tool calls from harness logs,
human_minutes from timestamped labelling and adjudication system
logs. Hand-entered cost values are invalid: the field is set missing,
the run is a deviation, and the value is never used. Cost per
correct answer per arm equals arm total divided by arm correct
count, per cost type separately, never blended into one money number
without stated prices. Zero correct means undefined; report total
cost with a 0 denominator. Blocked and abstained runs count in cost.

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
better, equal or worse, and it must not be pooled with v3 data.
The deterministic harness pilot (A 16/16, B, C, D 8/16) shows only
that scoring code runs; its differences are true by construction.
