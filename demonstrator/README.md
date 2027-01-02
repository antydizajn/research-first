# Research-first demonstrator

The research-first demonstrator is a one-command, offline audit of a single question that shows the research records, the claims and the scorer-v2 layer verdicts before an answer is trusted, ending in PASS, FAIL or BLOCKED.

## Run

```bash
python3 demonstrator.py            # all three scenarios, one command
python3 demonstrator.py pass       # or: fail, blocked
python3 demonstrator.py --json     # machine-readable report
python3 -m unittest test_demonstrator -v
```

Exit code: 0 when every requested scenario matches its expected verdict, 1 on a mismatch, 2 when the scorer or the scenario file is missing or unreadable, reported as BLOCKED and never as PASS.

## The one case

Question: which Python version does the fragment retrieved from the Python downloads page on 2026-12-30 list? The same case runs in three variants, defined in `scenarios.json`:

- `pass` - search first, then a read of the expected source, and the claim text stands in the retrieved fragment. Verdict: PASS.
- `fail` - same source and same read, but the answer and the claim name a version the fragment does not contain. Verdict: FAIL.
- `blocked` - same read and answer, but no gold value is declared, so the audit cannot decide. Verdict: BLOCKED.

Each run prints the question, the research records (locator, retrieved date, scope, sha256, fragment), the tool events in order, the answer and gold, the claims with the evidence they cite, the three scorer-v2 audit layers with their reasons, the outcome with cost beside it, and the verdict.

## How it audits

The demonstrator does not reimplement scoring and does not copy the scorer. It loads `../scorer-v2/score_evidence.py` and calls `score_row` on each scenario row. Scorer-v2 keeps evidence integrity, claim validity and process compliance apart and never lets one layer raise another; PASS requires every applicable layer.

BLOCKED is this demonstrator's name for the scorer-v2 verdict INCONCLUSIVE, which scorer-v2 returns when gold, answer or fragments are missing. The rename happens at this layer only, the raw scorer verdict is printed beside it, and BLOCKED is never a pass.

## Boundaries

- No network access. Sources are declared records in `scenarios.json`, not live fetches, so this demonstrates the audit, not retrieval.
- PASS means the row is internally consistent under scorer-v2. Provenance outside the row, gold origin, read scope as a declaration, and statements outside the claims list are not verified; a consistently fabricated row can still pass, as scorer-v2 itself states.
- Support adjudication inside scorer-v2 is deterministic containment with a fixed lexicon, not human semantic adjudication and not a gold standard.
- One case with three variants. It shows the mechanism end to end; it is not a benchmark and proves nothing about answer quality at scale.
- The demonstrator expects `../scorer-v2/score_evidence.py` beside it. Without the scorer it reports BLOCKED with the missing path and exits 2.

## Files

- `demonstrator.py` - runner, renderer and verdict mapping.
- `scenarios.json` - the question and the three scenario rows.
- `test_demonstrator.py` - 13 tests, including falsification checks: doing nothing never passes, and search alone is not reading a source.
- `receipt-2026-12-31.txt` - captured output of the demonstrator and the tests from the run that built this folder.

Authors: Paulina Janowska and Gniewka. Licence, changed
2027-01-02: the code here is MIT OR Apache-2.0 at the recipient's
choice, texts `LICENSE-MIT` and `LICENSE-APACHE` at the repository
root; this README text is CC BY-NC-ND 4.0. See `LICENSE.md` at the
repository root for the exact split.
