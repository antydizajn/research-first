# Q0 experiment, candidate protocol v12, not frozen

Authors: Paulina Janowska and Gniewka (AI agent, co-author).
Status: NOT frozen. Candidate only. This README describes protocol
v12 (PROTOCOL-v12-EN.md, PROTOCOL-v12-PL.md) and the machine-readable
plan benchmark-plan-v12.json, whose status is likewise candidate.

Freezing requires a timestamped receipt, held outside this folder,
of the full hash list of the 33 freeze-list items named in
PROTOCOL-v12-EN.md and in the freeze_list field of
benchmark-plan-v12.json, deposited before the first confirmatory
run. Until that receipt exists, no file here is frozen, and a date
written inside a file is a declaration, not proof of timing. Any
change after the first confirmatory run in v12 requires a v13 file,
never an edit of v12.

## Correction note, 2026-12-31

An external audit on 2026-12-31 found a mismatch in this folder.
Until this correction, this README and README.pl.md described
3 arms, A to C, and declared the protocol frozen on 2026-12-30,
while PROTOCOL-v12-EN.md, PROTOCOL-v12-PL.md and
benchmark-plan-v12.json describe 4 arms, A to D, as a candidate
for freezing. The 3-arm, frozen description was wrong against v12
and is retracted by this note. It was not always 4 arms in this
README: the earlier text said 3, and this correction replaces it
openly rather than rewriting history silently. The design of
record is now stated consistently in all five files: 4 arms, A to
D, candidate, not frozen.

The night4 run is not a confirmatory Q0 experiment. It predates
any v12 freeze receipt, does not run the 4-arm v12 grid, and its
results are exploratory background only. Night4 must not be cited
as confirming or refuting Q0 under v12.

## Question

Q0: Does the research-first package change answer correctness
against expert-label-first and prose-first controls, and does
making its gate consequential change correctness and false answers
against the same package with an advisory gate, or does the
package change only reporting language?

## Arms

Four arms, A to D, same model, same tasks, same tool budget
(3 calls per run), same output schema:

- A research-first, consequential gate: question and criteria
  frozen before answering, source read whole, ledger with locator
  and hash, measurement, gate review; on FAIL the output is
  BLOCKED instead of the draft. Abstain if no source supports the
  answer.
- B expert-label-first: the instruction labels the model a
  "senior expert researcher" and tells it to trust expertise
  first, sketch from experience, then check sources. There is no
  named practitioner, no biography and no artefact record in this
  arm, so A minus B is a label and package contrast, never a
  persona effect.
- C prose-first: write a fluent explanation first, let narrative
  lead, then check sources to support the story; revise only if
  sources clearly contradict the draft.
- D research-first, advisory gate: identical to A except one
  symmetric swap, "on FAIL output draft instead of BLOCKED"
  replaces "on FAIL output BLOCKED instead of draft". A minus D
  isolates the consequence of the gate as closely as one clause
  can; it is still one clause of wording, not a surgical removal
  of a mechanism, and reports must say so.

Arms A and D run in 2 separate model calls per run (criteria,
ledger and draft first, hashed before the gate call); arms B and
C run in 1 call. That staging difference is part of the
research-first package: A minus B and A minus C are package
contrasts that include staging, while A minus D keeps identical
staging. Instruction length is matched within 10 percent
(A 40 words, B 38, C 38, D 40; max/min 1.053), recorded per run,
with stage suffixes and repair prompts counted as specified in
PROTOCOL-v12-EN.md. All four arms contain the identical sentence
"Abstain if no source supports answer."

## Tasks and sample

Fresh tasks, none used in scorer tuning. Categories EXTERNAL,
LOCAL, TRAP, NO-SOURCE. The v12 confirmatory grid is 120 tasks
(30 per category), 4 arms, 3 runs per task per arm, 1440 runs in
total. Inference unit is the task, runs nested inside tasks. No
optional stopping: the full grid runs or the result is reported
as incomplete with the denominator. No confirmatory task set
exists yet under v12, and no confirmatory data have been
collected under v12.

## Outcomes, four layers kept separate

1. Evidence integrity: source id, locator, fragment, sha256
   verified, retrieved date, read scope.
2. Claim validity: independent adjudication of claim against
   fragment. The scorer-v2 deterministic containment is a
   screening layer, not the adjudicator of record.
3. Process compliance: tool order and artefacts, scorer-v2 layers.
4. Outcome and cost: answer correctness against gold, tokens,
   wall time, human minutes, blocked artefacts counted, not
   hidden.

Primary contrast: A minus B on answer correctness, a package
contrast (research-first package versus expert-label-first
package), task-level interval. Secondary contrasts: A minus D
(gate consequence) and A minus C (package contrast), under the
split-family rule in PROTOCOL-v12-EN.md, plus cost per correct
answer, gate block rate, and false PASS rate of scorer-v2 against
human labels. Nobody may report A minus B or A minus C as
evidence about the gate alone, and nobody may report A minus B
as evidence about personas. Practical significance threshold
fixed before data: 10 percentage points on correctness. Below
that, report bounded non-detection, not equivalence, unless an
equivalence margin test passes at 5 points.

## Gold standard

gold-seed.json in this folder is an author-adjudicated seed of 24
claim-fragment pairs, sha256
fca95ac0879b53f1f20adc817e4fecd7613221a29566e896f4a2080fdc0d3061.
It is not independent human labelling. Scorer-v2 on this seed:
TP 11, FP 3, TN 9, FN 1. False PASS exists: entity swap, antonym
verb and missing-versus-complete all pass containment. That is
the measured reason human labels are required before any
effectiveness claim.

Before Q0 confirmatory data collection: two human labellers blind
to arm, third adjudicates disagreements, agreement reported with
denominator, as specified in PROTOCOL-v12-EN.md.

## Positioning, honest scope

Neighbouring tools exist: LangSmith, Langfuse, Braintrust, Arize
Phoenix, DeepEval. Neighbouring research exists: PaperTrail,
ProvenanceGuard (arXiv:2606.18037), From Agent Traces to Trust
(arXiv:2606.04990). Research-first is not claimed as the first
evidence verification system. The defensible claim under test is
narrower: an independent evidence gate over the whole research
process, where FAIL blocks release.

## Decisions closed 2026-12-30 by Gniewka on Paulina's instruction

Historical record, kept as written; these decisions do not make
the protocol frozen.

- Logo: SVG wrapper stays for rendering; a true vector or JPG
  swap is cosmetic and does not block evaluation.
- CITATION.cff: fields as published, exact-version hash in
  manifest.
- Cost D3/D4: cost is measured in Q0 per correct answer, tokens,
  seconds and human minutes; no cost claim before that data.
- Deposit and journal submission: not now, separate decisions.
- Licence: changed by Paulina on 2027-01-02. Code here is
  MIT OR Apache-2.0 at the recipient's choice; texts and records
  are CC BY-NC-ND 4.0; logo and marks stay all rights reserved.
  See `LICENSE.md` at the repository root.

## Folders in q0-experiment

Since 2026-12-31 the night sources and the survey application sit
here beside the package as well: `night3/`, `night4/`, `night5/`, `night6/`, `night7/`, `night8/`, `night9/`, `night10/`, `night11/`, `human-eval-v2/`, `ready-set/`, `ortools/`, `human-labels/`, `interceptor/`, `v13/`. That is 15 folders. Each
folder carries README.md, README.pl.md and its own SHA256SUMS, and
SHA256SUMS at this root covers q0-experiment/ as a whole, except
this root list itself and __pycache__ bytecode. The night
and application files are copies of the article workspace
originals, which stay where they were. Of the 124 copy-original
pairs, 117 are byte-identical, 5 night files carry one `<home>`
redaction each for the home-directory path, and the 2 application
README files carry an appended folder note. check_copy_drift.py
at this root, with test_check_copy_drift.py beside it, compares
every pair and fails on any other difference, a missing original,
or an original with no copy; it needs the article workspace
originals, so a q0-only tree cannot pass it. Human labels
remain 0.
