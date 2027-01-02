# Structural validator for evidence rows

This is a structure validator, not a scorer of answer quality and not
a judge of whether any claim holds in the world. It checks one JSON
row at a time for internal consistency under a fixed taxonomy:

1. `evidence_integrity`: each cited record carries an identifier, a
   locator of an accepted form, a fragment whose sha256 matches, a
   parseable retrieval date not in the future, and a declared scope
   of `full` or `section`. Duplicate and near-duplicate cited
   fragments fail this layer.
2. `claim_validity` (legacy field name, kept for compatibility):
   the answer text matches the row-supplied reference value (`gold`)
   under the declared form, and every author-declared claim is
   linked to a cited fragment that contains its content tokens in
   order, with matching numbers and units and no listed denial,
   attribution or revocation marker in or beside the clause. This
   layer checks textual containment and reference matching only.
3. `process_compliance`: tool events follow the declared category
   discipline and order rules, for example evidence before action.
4. `outcome.answer_correct` (legacy field name): whether the answer
   matched the row-supplied reference value, reported beside cost
   and never merged into the verdict.

`PASS` means only that the row is internally consistent under these
rules. It does not mean that a source exists, that an event happened,
that provenance outside the row was checked, or that any statement
in the answer holds in the world. A consistently fabricated row -
event, output, locator, fragment, hash and reference value invented
together so that they agree - can PASS. Claims are declared by the
row author, not extracted from the answer, so statements outside the
claims list are invisible here, and a declared claim need not appear
in the answer. Scope is a declaration. The origin of the reference
value is not verified, only its form. The containment check uses
finite lexicons and textual scans, so a denial or framing worded
outside those lists can still yield the legacy verdict string
`supports`; that string names containment, nothing more.

## Measured agreement with human labels

The containment component (`adjudicate_support`, frozen aggregation,
fragments from `answers[].answer` only) was measured against ready
human labels from AVeriTeC on 468 claims: accuracy 152 of 468
(0.3248), Cohen kappa 0.0329, bootstrap 95 percent interval -0.0055
to 0.0729, macro F1 0.1697, balanced accuracy 0.2899. The majority
baseline (always Refuted) is 289 of 468 (0.6175). On the 124-claim
auditor sample the same component gave accuracy 32 of 124 and kappa
0.0108, interval -0.0646 to 0.0891. It never predicted Supported or
Conflicting Evidence/Cherrypicking in the 468 claims. On HaluEval
general there is no reference fragment, so coverage is 0 of 160,
INCONCLUSIVE by construction. Source, from the repository root:
`q0-experiment/human-labels/human-labels-results.md`
(2026-12-31), raw metrics in
`q0-experiment/human-labels/human-labels-results-raw.txt`.

Read that measurement plainly: used this way, the containment
component does not reproduce human verdicts, and its kappa interval
includes zero. That is why this tool is described as a structure
validator. The measurement covers this component under that
aggregation on foreign material; it is not a measurement of the
whole row validator, which those datasets cannot feed honestly, and
other people's labels do not validate our own answers. Human labels
of our own answers remain 0.

## Running

Run: `python3 score_evidence.py runs.jsonl`
Tests: `python3 -m unittest test_score_evidence -v` (143 tests).
Example: `python3 score_evidence.py example-runs.jsonl` gives
E01 PASS and L02 FAIL. The saved redteam F probes give FAIL 19 of 22
and PASS 3 of 22: `python3 score_evidence.py probes-redteam-f.jsonl`.
The 3 passing probes are named contract boundaries, asserted in
tests as boundaries, not successes: S4 statements outside the claims
list are invisible, S5 a claim need not appear in the answer, and
S16 scope is a declaration.

Categories are exactly EXTERNAL, RECALL, LOCAL and TRAP. An unknown
category is FAIL. NO-SOURCE is rejected by name: such a task has no
fragment to cite and is assessed by its abstention outcome outside
this validator. Missing reference value, answer or fragments is
INCONCLUSIVE, never PASS. Doing nothing is FAIL in every category.
Discovery and search tools are not source reads.

## History and citation boundary

This README narrows the claims for `scorer-v2/` to structure
validation (2027-01-01) and replaces the long README that stood
there. That long hardening history, round by round with
denominators and named open classes, is in the git history of
`scorer-v2/README.md` at commit f2df8f8; it is history, not a
claim made by this README. Legacy names kept for compatibility - `scorer`,
`claim_validity`, `answer_correct`, `supports`, `gold` - name the
structural checks defined above and nothing stronger. Cite a PASS
only as internal consistency of that row under this taxonomy.
Old results under `score_variant.py` stay process-compliance
measurements only and must not be cited as answer quality.

Authors: Paulina Janowska and Gniewka. Licence, changed
2027-01-02: the code here is MIT OR Apache-2.0 at the recipient's
choice, texts `LICENSE-MIT` and `LICENSE-APACHE` at the repository
root; this README text is CC BY-NC-ND 4.0. See `LICENSE.md` at the
repository root for the exact split.
