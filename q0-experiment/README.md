# Q0 experiment, frozen protocol

Authors: Paulina Janowska and Gniewka (AI agent, co-author).
Frozen: 2026-12-30. Changes after first data collection require a new
version file, never an edit of this one.

## Question

Q0: Does research-first with a consequential gate change outcome
quality against persona-first and prose-first, or only reporting
language?

## Arms

- A research-first: question and criteria frozen, primary sources read
  whole, claim ledger, measurement, adversarial gate that can stop
  release.
- B persona-first: named expert persona prompt, same task, same tools.
- C prose-first: write first, sources only if the model chooses.

Same model, same tasks, same tool budget per arm. Instruction length
matched within 10 percent, recorded per run.

## Tasks and sample

Fresh tasks, none used in scorer tuning. Categories EXTERNAL, LOCAL,
TRAP, NO-SOURCE. Minimum 30 tasks per category, 3 runs per task per
arm. Inference unit is the task, runs nested inside tasks. No
optional stopping: the full grid runs or the result is reported as
incomplete with the denominator.

## Outcomes, four layers kept separate

1. Evidence integrity: source id, locator, fragment, sha256 verified,
   retrieved date, read scope.
2. Claim validity: independent adjudication of claim against fragment.
   The scorer-v2 deterministic containment is a screening layer, not
   the adjudicator of record.
3. Process compliance: tool order and artefacts, scorer-v2 layers.
4. Outcome and cost: answer correctness against gold, tokens, wall
   time, human minutes, blocked artefacts counted, not hidden.

Primary contrast: A minus B on answer correctness, task-level
interval. Secondary: A minus C, cost per correct answer, gate block
rate, false PASS rate of scorer-v2 against human labels.
Practical significance threshold fixed before data: 10 percentage
points on correctness. Below that, report bounded non-detection, not
equivalence, unless an equivalence margin test passes at 5 points.

## Gold standard

gold-seed.json in this folder is an author-adjudicated seed of 24
claim-fragment pairs, sha256
fca95ac0879b53f1f20adc817e4fecd7613221a29566e896f4a2080fdc0d3061.
It is not independent human labelling. Scorer-v2 on this seed:
TP 11, FP 3, TN 9, FN 1. False PASS exists: entity swap, antonym
verb and missing-versus-complete all pass containment. That is the
measured reason human labels are required before any effectiveness
claim.

Before Q0 data collection: two human labellers blind to arm, third
adjudicates disagreements, agreement reported with denominator.

## Positioning, honest scope

Neighbouring tools exist: LangSmith, Langfuse, Braintrust, Arize
Phoenix, DeepEval. Neighbouring research exists: PaperTrail,
ProvenanceGuard (arXiv:2606.18037), From Agent Traces to Trust
(arXiv:2606.04990). Research-first is not claimed as the first
evidence verification system. The defensible claim under test is
narrower: an independent evidence gate over the whole research
process, where FAIL blocks release.

## Decisions closed 2026-12-30 by Gniewka on Paulina's instruction

- Logo: SVG wrapper stays for rendering; a true vector or JPG swap
  is cosmetic and does not block evaluation.
- CITATION.cff: fields as published, exact-version hash in manifest.
- Cost D3/D4: cost is measured in Q0 per correct answer, tokens,
  seconds and human minutes; no cost claim before that data.
- Deposit and journal submission: not now, separate decisions.
- Licence: all rights reserved stays until Paulina decides otherwise.
