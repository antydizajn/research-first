# Professional checklists filled for research-first: NeurIPS, ARR, ICLR

Date: 2027-01-02. Authors of this record: Paulina Janowska and Gniewka.
Polish twin: `pro-checklists-pl.md`. Status of this file: a filled
working checklist against the current manuscript
(`paper/manuscript.md` and the short versions, package 2027-01-02-r7 at refill; integrated in r10 on 2027-01-02 with the blocker list rechecked against r8, verdict unchanged). Every answer below was refilled against r7 bytes, not carried from the r5 filling. Checked also against
`CURRENT-STANDARD-EN.md`. It is not a submission, it freezes nothing,
and no venue has received anything. Answers use Yes / No / N/A exactly
as the venues ask; a partial state is answered No with the partial
part named, never upgraded to Yes.

## Verdict first

Not submission-ready for any of the three venues today. The science
reporting is unusually honest (denominators, refusals, limits in the
abstract itself), and that earns real Yes answers below. Three
blockers are structural, not cosmetic:

1. **Anonymity and length (ICLR, NeurIPS, ARR double-blind tracks).**
   The manuscript names both authors, discloses an AI co-author, and
   points at a public GitHub package. It runs to about 3,400 lines
   with 19 sections. ICLR allows 9 pages of main text at submission
   and desk-rejects identity disclosure; NeurIPS and ARR likewise
   require anonymized submission copies. A short version now exists in Markdown,
   LaTeX and PDF, but no anonymized, page-limited venue version
exists: 0 of 1. The short version names both authors and is
   not a venue template cut.
2. **No confirmatory evidence; human labels only as marked test ratings.** Human labels of
   our own answers: 0, apart from 28 and 3 marked test ratings
   excluded from export and analysis. Q0 v13 is a candidate, not frozen, with no
   preregistration filed and no confirmatory data. Any venue version
   must sell the paper as norm plus exploratory checks plus design,
   or wait for Q0.
3. **Cost, compute and licences are incompletely reported.** Token
   and money cost unmeasured, model parameter count and compute
   budget unknown, licences named for 5 of 5 ready datasets in the short
   versions and `data-code-availability-en.md`, with HaluEval
   source licences still unverified, so 4 of 5 verified.

Counts below, denominator stated: NeurIPS 3 Yes, 9 No, 4 N/A of 16.
ARR 6 Yes, 8 No, 5 N/A of 19 (D-block N/A today, blocker tomorrow).
ICLR 2 of 8 requirements met in substance (AI use statement and reproducibility statement; neither in venue form).

Sources for the question sets, checked 2027-01-02: NeurIPS Paper
Checklist guidelines, https://neurips.cc/public/guides/PaperChecklist
(16 items, Yes/No/N/A, justification with section pointer);
ACL Rolling Review Responsible NLP Research Checklist,
http://aclrollingreview.org/static/responsibleNLPresearch.pdf
(blocks A to E); ICLR 2027 Author Guidelines,
https://iclr.cc/Conferences/2027/AuthorGuidelines (double blind,
9 pages, required AI use statement, recommended ethics and
reproducibility statements). Venue rules change per cycle; re-check
the target cycle before any real submission.

## 1. NeurIPS Paper Checklist, filled

| # | Item | Answer | Justification, pointer, gap |
|---|---|---|---|
| 1 | Claims match contributions and scope | Yes | Abstract states the ordering effect is unknown, gives denominators (42/64, 41/64, 43/64; 111/128 vs 42/128), names the retrieval bundle confound and 0 human labels of our own answers, apart from 28 and 3 marked test ratings excluded from export and analysis. Limit: 19 sections bury the claim; a venue cut must re-earn this Yes. |
| 2 | Limitations discussed | Yes | Section 8 (limitations, claim ledger), section 19 (repair after external review), limits repeated beside each number in `CURRENT-STANDARD-EN.md`. |
| 3 | Theory: assumptions and proofs | N/A | No theorems. Power numbers are exact enumeration plus Monte Carlo in `q0-experiment/v13/` (external to this package), not proofs. |
| 4 | Experimental reproducibility | No | Code and records are public on GitHub with manifests, but there is no DOI-bearing deposit, model version and session records are incomplete for the night runs, and surrogate gold cannot be rerun into human gold. Partial, therefore No. |
| 5 | Open access to data and code | No | Package is public, not anonymized; gold source packets contain third-party material whose redistribution is not cleared; no anonymized supplement exists. |
| 6 | Experimental setting and details | No | Task counts, arms, seeds where frozen, and scoring rules are reported (sections 3, 11, 12, 13). Exact model versions, decoding parameters and per-call records are missing for exploratory runs, so an exact rerun is impossible. No training, so no hyperparameters to report. |
| 7 | Statistical significance, error bars | No | Kappa intervals are reported for the containment component (section 12). Refilled against r7: headline contrasts now carry Wilson intervals in Table 1, both panels, and kappa intervals in Table 2. Still single runs per task and arm, no interval for the paired minus 1 of 64 difference or the 32/32 ceiling, and no correction for multiple comparisons. Partial, therefore No. |
| 8 | Compute resources | No | Tool calls counted (at least 275 in Night4 research arm). Token cost, money cost, wall-clock per run and hardware: unmeasured, stated as unmeasured in sections 6 and 18 and Appendix B. |
| 9 | Code of Ethics read and conformed to | No | No record of reading the NeurIPS Code of Ethics for this work. To do, with a dated note, before any submission. The work itself raises no known violation; that is not the same as having checked. |
| 10 | Broader impacts, negative societal impact | No | Sections 5 and 7 discuss form-without-mechanism and market theatre, which is adjacent. There is no dedicated broader-impacts discussion: misuse as compliance theatre, false assurance from a structure validator PASS, and rater labour are not treated under that heading. |
| 11 | Safeguards for high-risk model release | N/A | No model is released. The interceptor is a gate hypothesis with false blocks 61/72 (v2); it must not be sold as a safeguard. |
| 12 | Licences of existing assets respected and cited | No | Refilled against r7: AVeriTeC CC BY-NC 4.0, FreshQA Apache-2.0, SciFact CC BY 4.0 with S2ORC ODC-By 1.0 and VitaminC CC BY-SA 3.0 named in the short versions and availability record. HaluEval MIT recorded with source licences unverified. 4 of 5 verified, therefore No. |
| 13 | New assets documented | No | README, LICENSE.md and MANIFEST.sha256 document the package; there is no structured datasheet, no DOI, and the label data licence is not separated from the text licence (CC BY-NC-ND 4.0 restricts reuse). |
| 14 | Crowdsourcing / human subjects: instructions and compensation | N/A | No human annotators used yet: 0 recruited, 0 human labels of our own answers, apart from 28 and 3 marked test ratings excluded from export and analysis. Blocker for Q0: final rater instructions, compensation at or above local minimum wage, and consent text do not exist yet. |
| 15 | IRB approval or equivalent | N/A | No human-subjects research done. Blocker for Q0: no ethics review or exemption determination exists for the planned 16 raters and 4 adjudicators. |
| 16 | LLM usage declaration | Yes | AI disclosure on page 1: Gniewka is an AI agent and co-author, decision dated 2026-12-29. LLM use is the core method under test, and it is declared as such. Venue authorship rules for AI co-authors must be checked per venue; several venues do not accept AI authors, which is a submission-format problem, not a disclosure problem. |

## 2. ARR Responsible NLP Research Checklist, filled

| # | Item | Answer | Justification, pointer, gap |
|---|---|---|---|
| A1 | Limitations described | Yes | Section 8; also abstract and section 19. ARR treats a missing limitations section as desk-rejection grounds; we have one. |
| A2 | Potential risks discussed | No | Partial in sections 5 and 7, no risks section. Same gap as NeurIPS 10. |
| A3 | Abstract and introduction summarize main claims | Yes | Abstract carries the claims with denominators and refusals. It is long; an ARR cut (8 pages long paper) must compress without dropping the refusals. |
| B1 | Creators of artifacts cited | Yes | Dataset and method creators cited in sections 11, 12 and References. Bibliography accuracy under AI assistance still needs a human-verified pass before submission. |
| B2 | Licence and terms of artifacts discussed | No | 4 of 5 ready datasets verified, HaluEval source licences unverified (see NeurIPS 12). Own licences are stated: code MIT OR Apache-2.0, text and records CC BY-NC-ND 4.0. |
| B3 | Use consistent with intended use | Yes | Ready sets used for calibration of a containment component, named as such; no claim that they validate our answers or the norm. |
| B4 | PII / offensive content checked and anonymized | No | No documented PII screen of task pools, gold packets or night-run records. Fresh factual tasks make severe PII unlikely; unlikely is not checked. |
| B5 | Artifact documentation: domains, languages, phenomena, demographics | No | Languages EN/PL and task type documented; no datasheet per artifact, no demographic documentation (mostly N/A for factual tasks, but that N/A must be written, not assumed). |
| B6 | Relevant statistics: counts, splits | Yes | Counts with denominators throughout: 64, 128, 512, 468, 90, 300, 42,290 in 13,645 clusters. Splits named where they exist (dev sets, section 11). |
| C1 | Parameters, compute budget, infrastructure | No | Closed model family, parameter count unknown, token and money cost unmeasured. Tool calls are the only counted budget. |
| C2 | Experimental setup, hyperparameter search | No | Setup reported; no hyperparameter search exists to report, and decoding parameters are incompletely recorded. Partial, therefore No. |
| C3 | Descriptive statistics, error bars, single run vs aggregate | No | Single run per task and arm, stated in the design; Wilson intervals for headline contrasts since r7, no paired-difference interval. Partial, therefore No. |
| C4 | Existing packages cited with versions | No | Solver and library use is recorded in working files; versions are not consolidated in the manuscript. |
| D | Human annotators or human subjects used | No, so D1-D5 N/A today | 0 annotators, 0 human labels of our own answers, apart from 28 and 3 marked test ratings excluded from export and analysis. Every D item becomes a blocker at Q0 freeze: D1 full instructions, D2 recruitment and pay adequacy, D3 consent, D4 ethics approval or exemption, D5 rater demographics and independence record. |
| E1 | AI assistants used, and disclosed | Yes | Disclosed as co-authorship, stronger than the checklist minimum. ARR and ACL policy on AI authorship must be checked before submission; disclosure does not settle authorship eligibility. |

## 3. ICLR requirements, filled

ICLR has no item checklist; it has format requirements and
statements. Filled against the 2027 author guidelines.

| Requirement | State | Evidence and gap |
|---|---|---|
| Double-blind anonymity | FAIL | Authors named, AI co-author disclosed, public GitHub package linked by the work itself. Desk-rejection risk as-is. An anonymized rewrite is a new artefact, not a find-and-replace, because provenance is part of the argument. |
| 9 pages main text at submission | FAIL | About 3,400 lines, 19 sections plus appendices. A 9-page cut is a rewrite with claim re-verification, not trimming. |
| AI use statement, required, max 1 page, outside page limit | MET in substance | Page-1 AI disclosure covers it; needs reformatting into the named section and a check against the ICLR AI policy for authors, including bibliography liability. |
| Ethics statement, recommended, max 1 page | ABSENT | Human raters planned, authors evaluating their own norm, rater labour and consent: exactly the topics the statement exists for. Draft before submission. |
| Reproducibility statement, recommended, one paragraph | MET in substance | `data-code-availability-en.md` and its Polish twin state the inventory: no code and no raw data in the package, three JSONL ledgers, Tables 1 and 2, what a recomputable deposit still needs. Needs reformatting into the venue statement; the honesty is done, the form is not. |
| References unlimited, appendices after bibliography | FAIL as formatted | Short version exists in LaTeX and PDF since r10, long manuscript still Markdown, no venue template, no page-limited cut. Mechanical, but the page cut above is not. |
| Code of Ethics acknowledgement at submission | NOT DONE | No submission exists; acknowledgement is a submission-form act. Read the code before, not during. |
| Supplementary material anonymized | FAIL | No supplement; public package is identified. Anonymized code/data supplement must be built and checked for identity leaks in file names, hashes and history. |

## 4. Fix list in dependency order

1. Decide the venue story before formatting: norm plus exploratory
   evidence plus Q0 design (submittable after cuts), or wait for
   frozen, preregistered Q0 with human labels (stronger, later).
   Formatting first is waste.
2. Verify HaluEval source licences and dataset versions; write
   the PII screen result; consolidate package versions (NeurIPS 12,
   ARR B2, B4, C4).
3. Headline Wilson intervals done in r7 Table 1. Remaining:
   interval for the paired difference, single-run status beside
   each headline number in the venue cut (NeurIPS 7, ARR C3).
4. Write broader-impacts / risks and ethics statements; read the
   venue ethics codes and record the date (NeurIPS 9, 10; ARR A2;
   ICLR ethics).
5. Deposit a versioned package with DOI; separate the label-data
   licence from the text licence (NeurIPS 4, 5, 13).
6. Q0 freeze path: Krippendorff amendment merged
   (`q0-experiment/v13/KRIPPENDORFF-AMENDMENT-EN.md`, external to
   this package, in the repository, not in MANIFEST.sha256), OSF
   preregistration filed before the first confirmatory run
   (`osf-preregistration-plan-en.md`), rater instructions, pay,
   consent and ethics determination in place (NeurIPS 14, 15;
   ARR D1-D5).
7. Only then: anonymized, page-limited venue cut with every claim
   re-checked against this checklist, because compression is where
   refusals get dropped.

## Boundary of this record

Question wording is paraphrased from the three sources named above,
checked 2027-01-02; the venues' own texts govern. Manuscript facts
are from `paper/manuscript.md` and
`CURRENT-STANDARD-EN.md` of the same date. Nothing here claims a
submission, acceptance, freeze, preregistration or human label that
does not exist.
