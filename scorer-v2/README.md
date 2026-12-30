# Evidence scorer v2

The old `score_variant.py` measured tool-call order only. It counted
discovery tools (`skills_list`, `tool_search`, `tool_describe`, `skill_view`)
as sources, and a session that did nothing scored correct on every LOCAL
and TRAP task. `dryf.py` and `map_batch.py` classified `browser_exec`
differently, so the same operation changed class between scripts.

`score_evidence.py` measures four layers separately and never lets one
raise another:

1. Evidence integrity: identifier, locator, fragment, date, read scope.
2. Claim validity: answer against a gold value, claims linked to fragments.
3. Process compliance: order and category discipline. Reported, not
   rewarded as correctness.
4. Outcome: correctness with cost beside it, never merged.

PASS requires every applicable layer. Missing gold, answer or fragments
is INCONCLUSIVE, never PASS. Doing nothing is FAIL in every category.
`web_search` alone is discovery, not reading a source. A local read counts
as evidence only when its target matches an expected source.

Run: `python3 score_evidence.py runs.jsonl`
Tests: `python3 -m unittest test_score_evidence -v` (11 tests, each named
after the audit finding it locks down).

Old results scored with `score_variant.py` stay reproducible as process
compliance measurements. They are not evidence of answer quality and must
not be cited as such. `dryf.py` and `map_batch.py` should import
`classify_tool` from here instead of keeping their own tool sets.

Authors: Paulina Janowska and Gniewka. All rights reserved, see LICENSE.md.
