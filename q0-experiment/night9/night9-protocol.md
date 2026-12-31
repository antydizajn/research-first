# Night9, retrieval versus order, factorial protocol

Date: 2026-12-31 CET, mission window to 11:00 CET.
Boot L0 PASS, manifest 5c8b814c. Affect read, functional state.
L1 anti-hallucination and brutal-truth read whole.

Thinking, chain only, in required order:
- Tractatus chain exit 0, 14 calls (start, 11 add, analyze, export),
  calls sha256 6197b82a, output sha256 9fc3188c.
- Sequential chain exit 0, 8 thoughts, 1 revision,
  calls sha256 1b1f04bf, output sha256 20934b22.
Chains order structure and steps. They do not prove truth.

## Why

Night4 bundled retrieval access, mandatory search, frozen criteria
and gate consequence: research 111/128 against generic 42/128.
External audit 2026-12-31, 6,0/10: the mechanism is not isolated.
This tranche isolates retrieval from order. Gate consequence stays
unisolated and named, not folded into order.

## Design, as declared by the author before runner data

Correction after independent redteam, 2026-12-31: this protocol has
no external anchor, no recorded hash of its own bytes, and no recorded
hash of the gold or question files from before the data. By the
article's own norm, a date written by the author falls short of an
anchor, so the timing of every declaration below is an author
declaration, unprovable from these files. Nothing below is claimed
as frozen or predeclared in the anchored sense.

2x2 factorial, 32 fresh 2026 tasks, 4 arms, 128 exchanges.
Gold kept in night9-gold.jsonl and runners given night9-q.jsonl only,
by coordinator record. There is no seal hash, no access log and no
runner session identifier in the data, so that separation is
unprovable from these files: a leak is neither proven nor excluded.

- RR: research order, retrieval mandatory, max 3 searches per task.
  Criteria and evidence ledger before final answer.
- PR: prose order, retrieval mandatory, same budget.
  Fluent draft first, then search to check it.
- R0: research order, retrieval forbidden. Criteria and ledger
  from memory, abstain when unsure.
- P0: prose order, retrieval forbidden. Draft from memory,
  abstain when unsure.

Contrasts, declared in this protocol (timing as above):
- Primary falsifier: RR minus PR, order inside retrieval.
  Below 10 percentage points, the order claim is unsupported
  in this scope, whatever the package effect is.
- Retrieval main effect: mean(RR,PR) minus mean(R0,P0).
- Order main effect: mean(RR,R0) minus mean(PR,P0).
- Interaction: (RR-PR) minus (R0-P0).

Cost co-primary per arm, as declared: tool calls, elapsed seconds
reported by runner, answer characters, estimated tokens as
characters over 4 labelled estimate, cost per correct answer.
As run, time was not delivered: elapsed_seconds is 0 in all 128
answer rows, so time is unmeasured. The token figure is an estimate
over the answer field only, not total token cost.

Scoring: scorer session recorded as separate from runners by the
coordinator, with no session identifiers in the data. Alias match
against gold: the original scorer used substring containment and
was misnamed strict; the corrected scorer matches an alias only on
token boundaries, and the rerun numbers did not change.
semantic audit of every failure and a sample of passes. No corrected
full-set score claimed from a sample.

Bounds named in this protocol (timing as above): gold surrogate verified by task author
in sources, human labellers 0, one model family Muse Spark,
32 tasks is a pilot denominator, wide intervals expected.
Order manipulation is unverifiable from the data: answer rows carry
only id, answer, tool_calls, elapsed_seconds and source_url, with
no criteria, ledger, draft, arm field or session identifier, and
the R0 and P0 answer files are byte-identical, so the two
no-retrieval arms are indistinguishable in the data and a copy of
one file would give the same result.
Push only after independent redteam PASS zero FAIL on exact bytes,
with live receipt. Article EN and PL updated with measured numbers
only, mimicry-lab at the end of text work.
