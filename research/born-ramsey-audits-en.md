> Deposit overlay, 2026-12-30: this file is a dated historical working record, and its claims and statuses are superseded by the [manuscript claim ledger in section 8](../paper/manuscript.md#8-limitations-claim-ledger-and-open-decisions). Read it as evidence of how the work ran, not as a claim of the article.

> English translation. Polish original: [born-ramsey-audits.md](born-ramsey-audits.md). The Polish original is the source; in case of any discrepancy, the Polish version prevails.

# F7: real audits with the redteam gate, born-selectors and Ramsey v2

Date: 2026-12-29. Canonical gate 1.0.0, body hash
33fdec9d8e16efe539d8f7cde7df294ab97389bb6dcd62f85dc60aedaf28b713.
Skills applied: born-rule-reconstruction-paper,
mathematical-preprint-hardening, foundational-math-paper-audit
and research-deposit-and-review through their gate blocks, anti-hallucination
and brutal-truth in full. Texts fetched today from GitHub antydizajn through
the connector, sizes byte-identical with the reading notes:
born paper_born.md 47334 B, THEOREM_LEDGER.md 6813 B,
CITATION_EVIDENCE_LEDGER.md 5587 B, README 2833 B, checklist 1405 B;
ramsey paper/main.md 13703 B, README 2116 B, Zenodo description 4362 B,
.zenodo.json 1693 B, CITATION.cff 1803 B. Code, DRAT certificates,
witnesses and verification scripts were not recalculated. That is a scope
limitation, not a negative result.

## Gate verdicts

Correction note 2026-12-29: 44 and 32 are counts of attacks
reported, not counts of FAIL attacks and not planned denominators.
No FAIL attack count per attack, frozen plans, ledgers or born
and Ramsey artefact hashes are in the package, there are file
sizes. The canon of these audits is 1.0.0, not 1.2.0.

- **born-selectors: FAIL, denominator 3/3 lenses, 44 attacks.**
  arXiv submission held until repairs and a renewed attack.
  The algebraic core defends itself, the artifact does not.
- **ramsey-certified-bounds v2: FAIL, denominator 3/3 lenses,
  32 attacks.** A new deposit or promotion held until repairs
  and a renewed attack. The Machura audit defends itself, the certification heading
  and presentation arithmetic do not.

FAIL means here: there exist attacks that change the heading, the deposit
decision or the status of the main claim. It does not mean that the mathematical
results are false. Agreement of subagents of the same model is
transcript independence, not model independence: three Ramsey lenses independently
hit the same Phi distribution summing to 384, which sets the order
of checking, is not proof.

## Born-selectors

### Claim ledger

| Claim | Status | Basis and limit |
|---|---|---|
| Classification B_a,b, Lemma 5.1 | CONDITIONAL | A standard representation fact assumed outright, not verified at the source, Fulton and Harris [15] without a theorem and page |
| Selectors 6.1, 6.3, 6.4 | PROVED within scope | Elementary algebra after the classification, 6.1 and 6.3 equivalent, the same condition b=0 |
| Dichotomy 6.2 | PROVED within scope | The state-insensitive branch is a countermodel, 6.2 alone does not choose Born |
| 6.5 with the qubit reservation | PROVED within scope | d at least 3 gives Born, d=2 admits anti-Born a=-1 |
| 6.6 ancilla stability | PROVED within scope | Classifies stable families, does not choose Born alone |
| 6.7 one bit globally | CONDITIONAL | Requires unrestricted stability of the whole family |
| Gram scaffolding 3.1, 4.1, 4.2 | PARTIAL | Boundary gaps of continuity and the quantifier, logically detached from the selectors |
| No selector priority | SUPPORTED_WITH_SCOPE | 11 mentions in the manuscript, novelty leaks through contribution language |
| arXiv readiness | CONTRADICTED | Checklist: 5 of 5 required points open |

### Heaviest attacks, disposition

1. **Side files contradict the ledger publicly.** QUATERNIONIC
   proclaims completes the field trio with EXPLORATORY/WITHDRAWN status
   and a ban on public claims. REAL_PAIRINGS proclaims a transfer
   of five selectors verbatim with a line-by-line proof requirement.
   SHORT under the same title proclaims priority and other claims.
   Disposition: status banners in side file headings or
   removal from the public package, Paulina's decision.
2. **The citation ledger does not describe this manuscript.** The bibliography has
   [15], the ledger claims [1]-[14], claim numbering in the ledger is
   old, SOURCE-LEVEL status in 9 of 12 cases based only on
   an abstract. Disposition: synchronisation of the ledger with version 1.0,
   statuses lowered to what was actually read.
3. **A truncated paragraph.** Section 1.3 ends literally at
   Massart and Absil [12] treat the ... [truncated], and the citation
   attributes to a fixed-rank source the geometry of all ranks.
   Disposition: finish or remove the paragraph, narrow the citation.
4. **Status against the publication rule.** The ledger allows publishing
   only PROVED or CONDITIONAL, section E has STANDARD-FACT
   DEPENDENT, and the manuscript calls itself public preprint 1.0.
   Disposition: reclassify to CONDITIONAL with conditions
   in the claims or change the rule explicitly.
5. **Abstract points lose assumptions.** A standalone sentence about 6.6 is
   false without bilinearity and invariance, a counterexample
   with the root of Tr(E rho). Disposition: add standing assumptions
   to the abstract points.
6. **The release artifact does not exist.** No canonical LaTeX and PDF,
   legacy TeX diverged, no licence and DOI, endorsement
   unchecked, the AI disclosure decision in metadata unrecorded,
   three authorship policies in one repo. Disposition: a per-work
   authorship gate recorded before deposit, then the artifact.

Attacks repelled: no counterexample to 6.1-6.8 under the assumptions,
the positivity interval, the qubit excluded honestly, the circularity
limit named outright, positioning against Galley-Masanes
and Nakahira as non-competitive. That is the artifact's strong side
and the gate does not erase it.

### Born repair list, order

1. Status banners in side files and SHORT, or their withdrawal
   from the public package.
2. Repair of paragraph 1.3 and citation [12], synchronisation of the citation
   ledger with bibliography [15] and 6.x numbering, lowering of statuses
   based on abstracts.
3. Conditions in abstract points, CONDITIONAL status in the ledger,
   repair steps in the 6.5 and Gram proofs, 6.4 quantifiers.
4. Paulina's decision on authorship and disclosure for this work,
   recorded and consistent in all files.
5. Canonical LaTeX and PDF viewed visually, human proofreading,
   licence, DOI, endorsement. Then a renewed gate attack.

## Ramsey v2

### Claim ledger

| Claim | Status | Basis and limit |
|---|---|---|
| Four exact numbers | CONDITIONAL | DRAT and drat-trim prove formula unsatisfiability, correctness of encoding and L1/L2 symmetry breaking outside the certificate |
| 87 lower bounds cost=0 | MEASURED, partly PARTIAL | Witnesses checkable by a third party, the counter depends on the recording convention, provenance of the two strongest undescribed |
| R(3,5)=14 by two methods | PARTIAL | Methods share the definition, the subject and the undefined notion of a critical graph, degrees [3,6] arithmetically impossible as a graph property |
| Machura audit, R(5,5)=43 unproven | PROVED as to the argument | A minimum over a subset is an upper bound on Delta, the conclusion holds despite presentation errors |
| Paley result min Phi=12 | CONDITIONAL | Paley uniqueness from the literature, not recalculated, the sentence with the conclusion unconditional |
| Independent two-sided certification | CONTRADICTED in the title wording | Tool independence yes, subject and definitional no, 87 one-sided bounds |
| Reproducibility on commodity 8-core | PARTIAL | No hardware specification, CaDiCaL and drat-trim versions, geng version and dependencies |

### Heaviest attacks, disposition

1. **Encoding and symmetry gap.** DRAT confirms the formula, not that
   the formula encodes the Ramsey problem. L1 and L2 checked only for
   small n, without scope and class count, joint attainability of both
   orders for one representative unproven in the text.
   That is the same error structure the work charges Machura with.
   Disposition: proof or an independent encoder, CNF clause counts
   against C(n,s)+C(n,t), L1/L2 verification scope named.
2. **Presentation arithmetic.** Machura's Phi distribution 240+120+24=384
   with 674 graphs, 290 missing without explanation. The highest per
   front list false for 4 of 15 fronts without closing monotonicity,
   R(6,6)>52 implies R(7,7)>52 with a declared >36. The gap 91-87=4
   does not fit four witnesses plus a few intermediate steps.
   Disposition: recalculate and correct the text, close monotonicity
   or mark the list as direct witnesses.
3. **Provenance of flagship bounds.** R(5,7)>45 is 46.6M clauses
   and R(6,6)>52 is 40.7M, with a driver cap of 20M. The method of origin
   of the two strongest witnesses undescribed. Disposition: name
   the method per witness or drop the driver claim.
4. **The 656 thread not closed.** V2 does not account for its own number 656
   from v1 or the Phi conflict: v1 min exactly 2 for 656, v2 a distribution
   with Phi=3 and Phi=5. Disposition: DRAT certificates for 656 instances
   or an explicit correction and an explanation of the Phi definition.
5. **Metadata.** isNewVersionOf points to the concept DOI instead of
   the previous version, three records of the agent's authorship, affiliation
   without an identifier, versions 2.0 against 2.0.0, type dataset.
   Disposition: correct the metadata in a new version, not quietly.
6. **Environment.** Commodity 8-core without a CPU model, RAM and system,
   CaDiCaL as a path, drat-trim without a version and hash. Times are
   an anecdote, not a measurement. Disposition: an environment manifest with hashes.

Attack repelled in full: the subset minimum argument against
Machura. The inequality direction correct, the conclusion about unproven
R(5,5)=43 holds. The gate does not erase this result, it erases the heading
that promises more than the certificate.

### Ramsey repair list, order

1. Closing the encoding gap: an independent encoder or an L1/L2 proof,
   clause counts, small n scope.
2. Arithmetic correction: Phi distribution to 674 or an explicit partial
   denominator, front monotonicity, the 87/91 gap, degrees of the graph
   (3,5,13), provenance of witnesses above the cap.
3. Accounting for 656 and the Phi conflict, certificates or a correction.
4. Title and abstract narrowed to tool independence,
   environment manifest, version and authorship metadata.
5. A renewed gate attack on the corrected version before deposit.

## Where the skill was decoration

- **Born, computational verification phase.** The skill tells to independently
  verify every step numerically and symbolically. In this audit
  scripts were not run, so the gate caught the artifact and ledger,
  not the mathematics computationally. Without running verify scripts
  and tests the skill is a wish list.
- **Born, novelty.** The skill tells to search phrases and citations. The audit
  checked internal consistency, did not perform a literature search
  for Lemma 3.1 and Proposition 6.6. No search denominator
  means no claim, and I report it that way.
- **Hardening worked where it is mechanical.** The lack of LaTeX
  and PDF correctly blocks release, the ledger before the abstract existed,
  but was stale. The skill has no step of synchronising the ledger
  with the manuscript after a numbering change. That is a skill gap, not only
  an artifact gap.
- **Ramsey, no skill required an encoding proof.** The redteam
  gate caught the gap with a lens, but the deposit and audit skills do not
  have a mandatory attack on the encoder, symmetry breaking, closing
  monotonicity or provenance of results above the declared
  tool limit. Without adding these attack classes to the skills
  the next computational package will pass with the same gap.
- **Subagent independence.** Six lenses, one model.
  Repeated hits, the Phi distribution three times, show
  correlation. The gate gives coverage and checking order, not
  independent proof. A skill that sells subagent agreement
  as validation is decoration and the canon outright rejects this.
- **AI authorship.** The per-work gate exists in the skills from today,
  both artifacts arose before it and both have inconsistent records.
  The skill works only when the decision is recorded before deposit.
  For these two works the decision is still open and belongs to
  Paulina.

## Final disposition

Both artifacts FAIL the gate, both for editorial-evidentiary repair, neither
for deletion. Born needs closing of the artifact and ledgers, Ramsey
closing of encoding, arithmetic and the 656 thread. After repairs a renewed
attack with the same lenses, denominator 3/3 per artifact, an entry
in the redteam ledger at the artifact before deposit or submission.
Lifting the gate only Paulina, explicitly, for an exact scope.

---

[Back to the research index](README.md#english)
