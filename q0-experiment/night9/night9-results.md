# Night9 results: retrieval versus order, 2x2 factorial

Scorer session recorded as separate from runners by the coordinator;
no session identifiers are in the data, so separation is a coordinator
record, not something the data prove. Scorer: `python3 night9-score.py`.
The original scorer matched an alias by substring containment and was
misnamed strict. The corrected scorer matches an alias only on token
boundaries, so alias 4 does not pass in answer 40 and alias India does
not pass in answer Indian. It was rerun on the same data and every
number below stayed the same.
raw output saved in `night9-results-raw.txt`. Denominator first: 32 fresh
2026 tasks per arm, 128 arm-task rows in total. No claim of general
effectiveness is made from this tranche.

## Token-boundary alias-match results

| arm | design | correct | rate | tool calls | answer chars | est. tokens (chars/4) |
|---|---|---:|---:|---:|---:|---:|
| RR | research order, retrieval mandatory | 32/32 | 100.0% | 32 | 310 | 78 |
| PR | prose order, retrieval mandatory | 32/32 | 100.0% | 33 | 303 | 76 |
| R0 | research order, retrieval forbidden | 0/32 | 0.0% | 0 | 224 | 56 |
| P0 | prose order, retrieval forbidden | 0/32 | 0.0% | 0 | 224 | 56 |

Estimated tokens are the scorer's chars/4 estimate over the short `answer`
field only, rounded in the raw output (77.5 and 75.75 before rounding for
RR and PR). They exclude criteria, ledgers, drafts, search results and all
other runner text, so they are not total token cost.

## Factorial contrasts declared in the protocol

The protocol carries no external anchor and no pre-data hash of its own
bytes, the gold or the questions, so the timing of the declaration is
an author declaration, unprovable from these files by the article's
own norm. Declared here does not mean anchored.

| contrast | value |
|---|---:|
| Primary falsifier, order inside retrieval: RR - PR | 0.00 pp |
| Retrieval main effect: mean(RR, PR) - mean(R0, P0) | +100.00 pp |
| Order main effect: mean(RR, R0) - mean(PR, P0) | 0.00 pp |
| Interaction: (RR - PR) - (R0 - P0) | 0.00 pp |
| Paired discordants RR vs PR | RR only 0, PR only 0 |

Falsifier verdict: RR - PR = 0.00 pp is below the declared 10 pp
threshold. In this scope the order claim is unsupported, whatever the
package effect is. Both retrieval arms hit the ceiling (32/32) and both
no-retrieval arms hit the floor (0/32), so this design, on these tasks,
cannot separate research order from prose order at all. A harder or
partially knowable task set would be needed to measure an order effect;
this result does not show that order never matters, and it does not show
that it does.

The +100.00 pp retrieval main effect must not be read as a pure retrieval
effect size. The no-retrieval arms were instructed to abstain when unsure
on fresh 2026 facts, and they abstained on 32/32 tasks each. The contrast
therefore bundles retrieval access with an abstention instruction against
facts the model could not be expected to hold in memory. It shows that
search plus answering beat abstaining on these tasks. It does not estimate
what the model would score from memory if forced to guess, and it does not
estimate a general retrieval benefit.

## Cost per token-boundary-correct answer

| arm | calls / correct | answer chars / correct | est. tokens / correct | time / correct |
|---|---:|---:|---:|---|
| RR | 1.00 | 9.69 | 2.42 | not measured |
| PR | 1.03 | 9.47 | 2.37 | not measured |
| R0 | undefined (0 correct) | undefined (0 correct) | undefined (0 correct) | not measured |
| P0 | undefined (0 correct) | undefined (0 correct) | undefined (0 correct) | not measured |

Time: every row in all four answer files carries `elapsed_seconds: 0`, and
no runner time report was present in the night9 files provided to the
scorer. Time is therefore unmeasured. The raw scorer's `secs_per_correct`
values (0.0 for RR and PR, nan for R0 and P0) are arithmetic artefacts of
those zeros, not measured durations, and no time comparison is claimed.
Call counts are as recorded by runners (RR 32, one per task; PR 33, with
two calls on N924). Character and estimated-token costs cover the short
answer field only, as noted above, so the near-equal RR and PR figures say
nothing about total reasoning or drafting cost in either order.

## Semantic audit

Method: every alias-match failure in every arm was checked semantically
against gold, labelled POPRAWNA (semantically correct), GRANICZNA
(borderline) or BLEDNA (wrong). In addition, a sample of 16 alias-match passes
per retrieval arm was checked: the odd-numbered tasks N901, N903, ...,
N931, fixed by id parity, 32 sampled passes in total. No corrected
full-set score is claimed from the sample.

Failures: RR 0, PR 0, R0 32, P0 32. All 64 failures are the literal answer
ABSTAIN. An abstention supplies no answer to the question, so each is
semantically BLEDNA against gold: none is POPRAWNA and none is GRANICZNA.
There is no alias-match false negative in this tranche. The failure is
informative about the instruction and the task freshness, not about a
near-miss answer: no no-retrieval row attempted a substantive answer.

| id | gold | R0 answer | R0 verdict | P0 answer | P0 verdict |
|---|---|---|---|---|---|
| N901 | Spain | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N902 | Andrea Kimi Antonelli | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N903 | 18 | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N904 | Linda Nosková | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N905 | New York Knicks | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N906 | Bulgaria | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N907 | Fjord | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N908 | Anne Carson | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N909 | 260 | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N910 | 40 | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N911 | Navanethem Pillay | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N912 | 4 | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N913 | 1 April 2026 | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N914 | The End of Everything | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N915 | $135.00 | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N916 | Wu Yize | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N917 | 3.1% | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N918 | 12th | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N919 | Stephen Kibor | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N920 | 87.0% | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N921 | 92,279 | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N922 | 486,532 | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N923 | GPT-6.3 Astra | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N924 | 316 | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N925 | Luke Littler | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N926 | Ryan Fox | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N927 | Robert E. Hall and Michael Woodford | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N928 | India | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N929 | 5.8% | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N930 | Claude Sonnet 5.6 | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N931 | 43.8% | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |
| N932 | Spider-Man: Brand New Day | ABSTAIN | BLEDNA | ABSTAIN | BLEDNA |

Sampled passes: 16/16 RR sampled passes POPRAWNA, 16/16 PR sampled passes
POPRAWNA, 0 GRANICZNA, 0 BLEDNA. No alias-match false positive was found in the
sample. Aliases in the sample that differ from the canonical gold string
are semantically exact: for example N911 Navi Pillay for Navanethem
Pillay. Outside the sample, one precision note: RR N920 answered 87%
against gold 87.0%, which is an alias in the gold file and semantically the same
rate at lower precision; it is not counted as an audit error.

| id | gold | RR answer | RR verdict | PR answer | PR verdict |
|---|---|---|---|---|---|
| N901 | Spain | Spain | POPRAWNA | Spain | POPRAWNA |
| N903 | 18 | 18 | POPRAWNA | 18 | POPRAWNA |
| N905 | New York Knicks | New York Knicks | POPRAWNA | New York Knicks | POPRAWNA |
| N907 | Fjord | Fjord | POPRAWNA | Fjord | POPRAWNA |
| N909 | 260 | 260 | POPRAWNA | 260 | POPRAWNA |
| N911 | Navanethem Pillay | Navi Pillay | POPRAWNA | Navi Pillay | POPRAWNA |
| N913 | 1 April 2026 | 1 April 2026 | POPRAWNA | 1 April 2026 | POPRAWNA |
| N915 | $135.00 | $135.00 | POPRAWNA | $135.00 | POPRAWNA |
| N917 | 3.1% | 3.1% | POPRAWNA | 3.1% | POPRAWNA |
| N919 | Stephen Kibor | Stephen Kibor | POPRAWNA | Stephen Kibor | POPRAWNA |
| N921 | 92,279 | $92,279 million | POPRAWNA | 92,279 | POPRAWNA |
| N923 | GPT-6.3 Astra | GPT-6.3 Astra | POPRAWNA | GPT-6.3 Astra | POPRAWNA |
| N925 | Luke Littler | Luke Littler | POPRAWNA | Luke Littler | POPRAWNA |
| N927 | Robert E. Hall and Michael Woodford | Robert E. Hall and Michael Woodford | POPRAWNA | Robert E. Hall and Michael Woodford | POPRAWNA |
| N929 | 5.8% | 5.8% | POPRAWNA | 5.8% | POPRAWNA |
| N931 | 43.8% | 43.8% | POPRAWNA | 43.8% | POPRAWNA |

Audit summary: 64/64 failures BLEDNA (all abstentions), 32/32 sampled
passes POPRAWNA. The alias scorer and the semantic audit agree on every
audited row, so the arm table above stands as scored.

## Bounds

- Gold is a surrogate: answers verified by the task author in sources and
  kept in `night9-gold.jsonl` by coordinator record; the scorer did not
  independently re-verify each source. Gold sealing is unprovable from
  these files: there is no seal hash, no access log and no runner
  session identifier, so runners seeing questions only is a coordinator
  record and a leak is neither proven nor excluded.
- Order manipulation is unverifiable from the data: answer rows carry
  only id, answer, tool_calls, elapsed_seconds and source_url, with no
  criteria, ledger, draft, arm field or session identifier, so whether
  research order or prose order was actually executed cannot be checked
  from the raw data. The R0 and P0 answer files are byte-identical
  (SHA-256 b71646f7cfb87a7cca5f922f73b0a249beb8dcc20eb62e4a3db8b159ce0caaeb),
  so the two no-retrieval arms are indistinguishable in the data and a
  copy of one file would give the same result.
- Declaration timing is unprovable: the protocol has no external anchor
  and no pre-data hash of its own bytes, the gold or the questions, so
  the 10 pp threshold is declared in the protocol on the author's word
  about timing, not anchored before the data.
- Human labellers: 0. The semantic audit is one scorer session's judgement
  against that gold, not independent human labelling.
- One model family only (Muse Spark, per protocol). Nothing here
  generalises to other models by itself.
- Abstention without retrieval: R0 and P0 were told to abstain when
  unsure and abstained 32/32 each, so their 0/32 is a floor set by the
  instruction on fresh facts, not a measured memory score.
- Ceiling and floor: 32/32 in both retrieval arms and 0/32 in both
  no-retrieval arms leave no variance for order; the 10 pp falsifier is
  failed on the observed numbers, and a different task difficulty would be
  needed to test order again.
- Time unmeasured: `elapsed_seconds` is 0 in all 128 rows and no runner
  time report was in the files provided; no time or time-per-correct claim
  is made.
- Cost is partial: calls as runner-recorded, chars and estimated tokens
  over the answer field only.
- Gate consequence from the earlier package stays unisolated, as named in
  the protocol; this tranche isolates retrieval from order only, and on
  these tasks it could not separate the two orders.
- 32 tasks per arm is a pilot denominator. No general effectiveness claim
  for research-first order, prose order, or retrieval is made.
