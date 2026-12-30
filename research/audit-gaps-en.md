> Deposit overlay, 2026-12-30: this file is a dated historical working record, and its claims and statuses are superseded by the [manuscript claim ledger in section 8](../paper/manuscript.md#8-limitations-claim-ledger-and-open-decisions). Read it as evidence of how the work ran, not as a claim of the article.

> English translation. Polish original: [audit-gaps.md](audit-gaps.md). The Polish original is the source; in case of any discrepancy, the Polish version prevails.

# F8: gaps from real audits fixed in skills

Date: 2026-12-29, 13:21-13:23 CET. Input: research/born-ramsey-audits.md in Polish
and research/priming-audit.md in Polish, historical names f7 and f6, the sections "where the skill was decoration".
Sole writer, edits at the place where the rule is executed, not by a declaration
at the top of the file. Four skills edited, the remaining 20 unchanged,
because the audits did not show these gaps in them.

## Gap 1: no skill required an attack on the encoder, monotonicity
and provenance above the tool limit

Evidence: Ramsey v2, DRAT proves the formula, not the encoding; L1/L2 only
for small n; the frontier list false for 4/15 without closing
monotonicity; R(5,7)>45 and R(6,6)>52 above the driver cap of 20M
without a described method.

- **research-deposit-and-review** (36171 B to 39635 B): new section
  "Computational claim attack classes" after the honest-completeness flag,
  five mandatory classes with a denominator and disposition: attack on
  the encoder and symmetry breaking (an independent encoder, clause count
  against the closed form, or CONDITIONAL status; the scope
  of symmetry verification named), closing monotonicity of record
  tables, provenance above the tool cap per artifact,
  arithmetic reconciliation (distributions sum to the denominator,
  counter gaps accounted item by item, one version
  of each repeated number), verification performed, not declared.
  The MATH-RIGOR lens in multi-lens review must execute these classes,
  a review of prose alone does not audit computations. The REVIEW workflow step
  received a denominator of performed verification.
- **foundational-math-paper-audit** (22323 B to 24646 B): new section
  4H "Computational claim gate" before the adversarial review loop,
  four classes with a reference to the full contract in the deposit.
- **mathematical-preprint-hardening** (6537 B to 8104 B): the release
  gate in step 7 requires an attack on the encoder, monotonicity
  and provenance above the cap for computational manuscripts.
- **born-rule-reconstruction-paper** (8159 B to 9361 B): redteam briefs
  in Phase 6 must attack these classes for computational claims;
  at the same time the old terminology "timeout leaves
  the gate open" changed to gate not passed (BLOCKED),
  in line with canon 1.0.0.

## Gap 2: hardening without ledger synchronisation after a numbering change

Evidence: born, the citation ledger claims [1]-[14] with a bibliography
[15], claim numbering in the ledger old, side files proclaim
statuses withdrawn by the ledger.

- **mathematical-preprint-hardening**, step 6: synchronisation
  of ledgers after every numbering change in the same change, mapping
  old to new for the claim ledger, citation ledger, appendices,
  tables and side files, then grep for stale numbers
  with zero unexplained hits, a denominator of synchronised entries
  against the whole. Side files and short versions with a status banner
  consistent with the ledger or outside the public package.
- **foundational-math-paper-audit**, section 4D point 5: the same
  synchronisation extended from citations to claim numbering,
  the claim ledger, side files and short versions, grep
  and denominator as above. A ledger whose scope does not agree
  with the bibliography blocks submission.

## Gap 3: novelty search and computational verification
declared, not performed

Evidence: born, verify scripts were not run, literature searches
for Lemma 3.1 and Proposition 6.6 were not performed; priming, the skill did not
recalculate anything, numbers contradictory between documents.

- **born-rule-reconstruction-paper**: Phase 1, novelty search
  performed and logged per load-bearing claim, queries performed
  against planned, hits reviewed against found, dates; citation
  status consistent with what was actually read, an abstract gives
  at most METADATA, never SOURCE-LEVEL. Phase 4: verification
  performed, not declared, scripts run against planned
  with exit codes, proof steps checked computationally against the load-bearing
  whole, an unrun script named and without status.
- **mathematical-preprint-hardening**: step 7, performed verification
  with a denominator and exit codes; novelty pitfall: a search
  performed and logged in this session, declared or planned
  does not earn novelty language, internal consistency is not a literature
  search.
- **foundational-math-paper-audit**: section 4C point 9, the same rule
  for verification scripts and novelty search; the final novelty
  checklist received a point on execution and the search log.
- **research-deposit-and-review**: class 5 of the new section and the REVIEW step,
  verification only from this session's run, an environment
  manifest, timing without an environment is a declaration; reconciliation
  of numbers from priming as class 4.

## Verification

- Harness eval_skille.py --backup backup-przed: exit 0, skills without
  FAIL 24/24, emdash-added PASS 24/24, canon-gate-ref PASS 24/24.
  WARN dead-paths 6/24 remains a debt of earlier phases, outside F8.
- Diff against copies from before F8: deposit +57 -3 lines, foundational
  +28 -1, hardening +18 -2, born +4 -2 (long lines). Emdashes
  in added lines 0/4 files, grep separately per file.
- Grep of attack classes and the execution rule: hits in all
  four edited skills.

Limit outright: the harness is lexical, PASS proves the presence of the rule
in the text, not behaviour at the next deposit. The first real
test is a renewed gate attack on the corrected born and Ramsey and
recalculation of priming from raw data, which this phase did not do.

---

[Back to the research index](README.md#english)
