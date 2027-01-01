# fix48 scorer: narrowed to a structure validator


## Repair round r9 addendum, 2027-01-01

The 143 tests pass after 3 distinct test edits, not one edit
described twice. First, in the attribution test, the expired
fixed future year is computed dynamically as the current year
plus 5. Second, W1 was rewritten to check kappa and the validator
name in the validator READMEs, keeping the 143 test-count check.
Third, in the same attribution test, the other 4 fragments with
hard-coded 2030 moved to that dynamic rule. Zero push. No own
verdict.

Date: 2027-01-01. Scope: only `fix48-scorer*` plus a copy of
`scorer-v2/` into `fix48-scorer/`. No package or manuscript edits,
no push. The original `scorer-v2/` is unchanged (sha256 of
`score_evidence.py` still
d37755e6ea8112cc745e5d66532a1388701ac7452466aa6ffb1849838a33ee08).

## Verdict

In the `fix48-scorer/` copy the tool is now described, and labelled
in its CLI output, only as a row-structure validator: internal
consistency, textual containment, matching against the reference
value supplied in the row, and process discipline. Zero claims
about truth in the new EN/PL README, in the code docstring head,
and in the CLI output notes. Legacy names `scorer`,
`claim_validity`, `answer_correct`, `supports`, `gold` remain for
compatibility and are explicitly defined as names of the structural
checks, nothing stronger. Renaming JSON fields would break
consumers and is not part of this tranche; the integrator decides.

## Kappa measurement cited in README and code

Containment component `adjudicate_support`, frozen aggregation,
fragments from `answers[].answer` only, against ready AVeriTeC
human labels, 468 claims: accuracy 152 of 468 (0.3248), Cohen
kappa 0.0329, bootstrap 95 percent interval -0.0055 to 0.0729,
macro F1 0.1697, balanced accuracy 0.2899. Majority baseline 289
of 468 (0.6175). Auditor sample of 124: accuracy 32 of 124, kappa
0.0108, interval -0.0646 to 0.0891. HaluEval general: coverage 0
of 160, INCONCLUSIVE by construction. Source:
`human-labels-results.md` and `human-labels-results-pl.md`,
2026-12-31. Boundary stated in the README: a measurement of this
component under that aggregation on foreign material, not of the
whole validator; other people's labels do not validate our
answers; human labels of our own answers remain 0.

## Claim audit: sentences to change and their status

Original EN README (`scorer-v2/README.md`, 947 lines):

1. Title "Evidence scorer v2" - changed in the copy to
   "Structural validator for evidence rows (fix48)".
2. "Claim validity: answer against a gold value, claims linked
   to fragments" - changed to matching against the row-supplied
   reference value and token containment, field name marked legacy.
3. "Outcome: correctness with cost beside it" - changed to
   reference matching beside cost.
4. "not rewarded as correctness" - changed to "not a scorer of
   answer quality" in the tool definition.
5. The "Limits: what this scorer is not" section of 2026-12-31
   was already correct on boundaries; the new README carries its
   content at the top instead of below the round history.
6. The whole hardening-round history (about 900 lines) is removed
   from the copy README and pointed to as history in the original,
   not a current claim. Historical sentences such as "supports
   0 of 12" remain only there.

Original PL README (`scorer-v2/README.pl.md`, 983 lines): the
counterparts of points 1-6, including "Trafność twierdzeń" and
"Wynik: poprawność z kosztem obok", changed likewise in the copy.

Code (`score_evidence.py`, 9127 lines in the original):

1. Docstring "Evidence-quality scorer v2" - changed to structure
   validator with the kappa measurement in the head.
2. Layer 2 "every material claim is linked to a fragment that
   supports it" - changed to ordered token containment, matching
   and containment only.
3. Layer 4 "correct answer ... quality verdict" - changed to
   reference matching.
4. Output strings "no gold value: correctness cannot be scored",
   "doing nothing is not correct", "scorer raised", the summary
   note and `adjudication_note` - changed to structure language;
   the notes carry kappa 0.0329 on 468 claims.
5. Kept deliberately: identifiers and verdict strings `supports`
   and `contradicts`, `claim_validity`, `answer_correct`, `gold`,
   `adjudicate_support`, `check_gold`, `score_row`, and the
   historical rounds in the docstring below the head. That is
   contract and history; the head and README define their
   structural meaning. Removing every historical "supports" from
   the code would mean cutting the rounds from the docstring, a
   separate decision, because it deletes the round denominators.

## Tests: measurement

Original `scorer-v2/` run on 2027-01-01: 143 tests, 1 failure -
`test_w3_attribution_beyond_round9_lexicon`; the fragment "budget
approved 100 in 2027" stopped being a future year at the year
change. The test was date-brittle, not the code. In the copy the
year is computed dynamically as current year plus 5, and test W1
checks for the kappa and validator naming in both READMEs instead
of the historical round counts, keeping the 143 test-count check
in both languages.

Copy `fix48-scorer/`: `python3 -m unittest test_score_evidence` -
143 tests, OK. Example: E01 PASS, L02 FAIL, n=2. Redteam F
probes: FAIL 19 of 22, PASS 3 of 22 on the named boundaries S4,
S5, S16. Emdash grep in the new READMEs and code: 0 hits. Truth
language grep in the new READMEs: only negations and legacy names
with a structural definition.

## Files

- `fix48-scorer/README.md` - new EN validator README.
- `fix48-scorer/README.pl.md` - new PL validator README.
- `fix48-scorer/score_evidence.py` - copy with narrowed head and
  output notes, logic unchanged.
- `fix48-scorer/test_score_evidence.py` - copy with the date fix
  and the fix48 README contract.
- `fix48-scorer/example-runs.jsonl`,
  `fix48-scorer/probes-redteam-f.jsonl`, `.gitignore` - unchanged
  copies.

## Open for the integrator

1. Whether `fix48-scorer/` replaces `scorer-v2/` in the package
   or stays beside it as the narrowed variant is an integration
   decision; this tranche did not touch the package.
2. Manuscript and package sentences calling the scorer a measure
   of quality, validity or correctness must be brought down to
   structure language and the kappa above at integration; this
   tranche did not audit them, scope was only `fix48-scorer*`.
3. Human labels of our own answers: still 0, open per fix48 SPEC
   point 2.
