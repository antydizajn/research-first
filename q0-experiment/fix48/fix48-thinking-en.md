# fix48, tranche H: MCP thinking, decomposition of the GPT 4.8/10 remarks and plan

Date: 2027-01-01, chains run at 03:35 CET (time from `date`,
Europe/Warsaw). Scope: only `fix48-thinking*` and `fix48-ortools*`
files in the article folder. Order: tractatus chain first, then
sequential chain, `chain` only, no `call-tool`.

## Input and its limit, stated plainly

The full text of the GPT review is not in the article folder.
Checked 2027-01-01: the only record of the remarks is
`fix48-SPEC.md` with 8 acceptance criteria, and
`push-bridge-receipt-2027-01-01.md` confirms commit f2df8f8 and
bridge PR3, without the review text. The decomposition below
therefore covers the 8 SPEC criteria as a distillate of the remarks,
not the verbatim GPT text. If the parent holds the full review text,
the atoms must be checked against it before integration.

## Tractatus chain, receipt

Client `custom.tractatus-thinking/bin/client.py`, sha256
`d0ef2c308e5975105f15df210fade28a31aa3acdc4a7ec80da264c09ad5b96c0`.
Run through `fix48-thinking-run.py`, calls file
`fix48-thinking-calls-tractatus.json`, sha256
`2cd6eb72fd2a47a3d115c17e0cdb8664582e7d0a32a3dc80ad957efc5425253f`,
29 calls: start, 26 times add, analyze, export. Receipt
`fix48-thinking-receipt-tractatus.json`, 38159 B, sha256
`9049eb1e847afb86bbec0e9f4e5dee427f43a3dd001324a3aa62e0af7b62af39`,
exit 0, stderr 0 B. Session `43721ab4-fa1e-4d39-941e-805542915e7b`.
Analyze: 26 propositions, max depth 3, average branching 2.78,
logical completeness 100.0 percent. That is a structural metric of
the tool, not proof that the propositions are true.

Attempt 1 at 03:35 CET: 24 of 26 propositions accepted, 2 atoms of
criterion 7 rejected for bundling (LOGICAL_DEPENDENCE). After
simplifying the wording, attempt 2 accepted 26 of 26, zero Error
responses. The attempt 1 failure is named, not hidden.

## Atomic decomposition, 8 criteria

Proposition 1: the 4.8/10 score is not one remark; the mission is
closed only when each of the 8 criteria is either met with a receipt
or named open with a denominator.

| Criterion | Fulfilment atom | Closability atom |
|---|---|---|
| 1. Confirmatory design | one protocol, file hashes, anchor outside the repo with a live receipt, falsifier, power, OR-Tools assignment, zero edits after the hash | closable today; it freezes a design, it creates no efficacy evidence |
| 2. Human labels | ready-made sets onward, tool calibration, boundary: other people's labels do not validate our answers | the human part stays open, denominator 0; not closable without recruitment |
| 3. Gate and registers | cited evidence per attack in new rounds, external anchors, historical gaps named | historical gaps must not be backfilled |
| 4. Scorer | structure validator, claims consistent with kappa, tests with a receipt | closable today, a repair of claims and code |
| 5. Interceptor | test on data independent of tuning, errors with denominators | a worse result also closes the remark; the measurement is what counts |
| 6. Cost and demand | time, calls, characters or tokens with a receipt; market signals from sources | zero invented demand; no signal found is itself a result |
| 7. Public surface | one entry path in the README; numbers consistent with the manuscript after integration | depends on integration, do not close before final numbers |
| 8. Article EN/PL | repair section, number parity, mimicry-lab at the end, redteam PASS with zero FAIL on the exact hash | push and GPT re-review only after PASS |

Proposition 1.9, the overall boundary: no solver result, redteam
result or GPT re-review raises the evidence status of the efficacy
claim. Only the frozen confirmatory design executed with humans
does. Decomposition result: 7 of 8 criteria closable today without
humans, criterion 2 closable in part, with its human part open at
denominator 0.

## Sequential chain, receipt and plan

Client `custom.sequential-thinking/bin/client.py`, sha256
`75f56acf38203fa857644c42b3d235c4de09921b9a2de89934fd084af6d4baae`.
Calls file `fix48-thinking-calls-sequential.json`, sha256
`1fa0d0caf24d929bf76d80777f959f8042286472a301e04ac89a319f45fa6ef9`,
12 thoughts. Receipt `fix48-thinking-receipt-sequential.json`,
4865 B, sha256
`994723b3fc14cf6ae05d7b0d79a3936d3cea08bce387625c91c80e5301826c82`,
exit 0, stderr 0 B, thought history grows 1 to 12 without gaps.

The 12-step plan, a faithful summary of the thoughts in the calls
file:

1. Inventory of inputs: SPEC is the only record of the remarks, the
   missing full text named plainly.
2. Tractatus decomposition before the plan: criterion 2 splits into
   a closable part and an open human part.
3. Parallel tranches, one writer per file scope; thinking and
   OR-Tools first, because the assignment feeds the protocol.
4. OR-Tools schedule to 11:00 CET, OPTIMAL w.r.t. the assumptions,
   compared against greedy.
5. OR-Tools evaluator assignment as a template with planning
   assumptions to be replaced by protocol numbers.
6. Protocol freeze: hashes and anchor before edits; an edit after
   the hash voids the freeze.
7. Claim repairs before integration: scorer, interceptor and cost
   supply the numbers for the repair section.
8. Integration by one hand: EN/PL section, parity, README,
   mimicry-lab at the end.
9. Redteam on the exact hash: PASS with zero FAIL gates the push; a
   FAIL changes the hash and repeats the redteam.
10. Push after PASS, then bridge PR and GPT re-review on the new
    commit; the review is a signal, not efficacy evidence.
11. Closure report with denominators: 8 criteria, each met with a
    receipt or open with a reason; human labels still 0.
12. Plan falsifier: breaching 11:00 or a FAIL without time to repair
    means a partial report with the closed count out of 8, instead
    of cutting gates.

## Limits

The MCP chains order structure and sequence. They are not evidence
that the criteria will be met, nor that the GPT score will rise.
Times and assignment parameters sit in the OR-Tools report as
assumptions.
