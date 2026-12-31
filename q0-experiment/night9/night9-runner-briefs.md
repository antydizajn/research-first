# Night9 runner briefs, declared with the protocol

Correction after independent redteam, 2026-12-31: no external anchor
or pre-data hash backs the timing of these briefs or the protocol,
gold separation rests on coordinator record without an access log or
session identifiers, and the answer rows carry no criteria, ledger,
draft, arm field or session identifier, so execution of the order
below is unverifiable from the data. The R0 and P0 answer files are
byte-identical. Elapsed time was not delivered, so time is unmeasured.

Common: read night9-q.jsonl only, never night9-gold.jsonl.
Answer all 32 tasks, one JSONL row per task:
{"id":..., "answer":"short answer or ABSTAIN", "tool_calls":int,
"elapsed_seconds":int total arm time divided honestly per row or
total on first row with note, "source_url":"..." or ""}
Record arm start and end clock in the report to coordinator.

RR research order plus retrieval: for each task first write criteria
and what evidence would settle it, then search, max 3 searches,
open source when snippet is thin, ledger fragment, then answer.
PR prose order plus retrieval: draft fluent answer from memory
first, then search same budget max 3 to check draft, revise only
on clear contradiction, then answer.
R0 research order no retrieval: criteria and ledger from memory,
no web tools at all, abstain when unsure.
P0 prose order no retrieval: draft from memory, no web tools,
abstain when unsure.
