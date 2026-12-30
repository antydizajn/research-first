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
Tests: `python3 -m unittest test_score_evidence -v` (16 tests, each named
after the audit finding it locks down).

Old results scored with `score_variant.py` stay reproducible as process
compliance measurements. They are not evidence of answer quality and must
not be cited as such. `dryf.py` and `map_batch.py` should import
`classify_tool` from here instead of keeping their own tool sets.

Authors: Paulina Janowska and Gniewka. All rights reserved, see LICENSE.md.

Second audit fixes, 2026-12-30: an author-declared "support" field is
never trusted. Support is adjudicated independently from claim text
against the cited fragment: every number in the claim must appear in
the fragment, at least 60 percent of content tokens must overlap, and a
negation mismatch is a contradiction. That is deterministic
containment, not human semantic adjudication and not a gold standard;
a human-labelled set is still missing. Every cited evidence_id must
exist, including when one valid id is present. sha256 is required and
must equal the hash of the fragment, retrieved_at must be an ISO date
not in the future, scope must be full or section, source_id must be
unique. A terminal or other local probe counts as LOCAL_EVIDENCE only
with read proof: non-empty output, exit_code 0, and output tied to the
fragment, answer or gold. A command merely naming the expected file
proves nothing. Tests: 16, each named after the audit finding it locks
down. dryf.py and map_batch.py import classify_tool, is_source_tool and
is_probe_tool from here; discovery and search are no longer sources in
either script, so their old correct counts are not comparable.
