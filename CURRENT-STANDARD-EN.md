# Current standard, research-first

Status date: 2027-01-02.
Authors: Paulina Janowska and Gniewka.

This file is a reading map. It says what is current, what is
history, and what must not be cited as settled. It creates no
new result and freezes nothing. Where an older record in this
folder conflicts with the files named as current below, the
current files govern status and the older record stays as
history about its own bytes and its own date.

## What is current

1. The article. The working manuscripts are
   paper/manuscript.md and
   paper/manuscript-pl.md, with
   README.md and README.pl.md
   as the package surface. They are working manuscripts,
   package version 2027-01-02-r20. The bytes sit publicly in
   the GitHub repository named in the package README. That
   is a code-host deposit only: no DOI-bearing record
   deposit has been made, so there is no DOI, and no
   journal, submission, peer review or publication is
   claimed. A later step of that kind needs its own record
   outside the package, plus the gate and approval
   conditions stated in the package README.
   Licence, changed by Paulina Janowska on 2027-01-02
   (record: licencja-decyzja-2027-01-02.md): code is
   dual-licensed MIT OR Apache-2.0 at the recipient's
   choice; the article text and the research and gate
   records are CC BY-NC-ND 4.0, verbatim noncommercial
   sharing with attribution to both authors, no
   derivatives; the logo and ANTYDIZAJN marks stay all
   rights reserved. LICENSE.md governs
   the exact scope.
   Cite the article for a claim. Leave historical records
   for history.
2. The norm under test. Research-first is an ordering norm:
   name the people who do the work, read what they made,
   errors included, and let conclusions come last, with
   evidence before claims and numbers carrying denominators.
   Whether that order improves outcomes is still an open
   question. The hypothesis as a whole is untested at
   confirmatory standard, and cost is unmeasured beyond
   counted tool calls in the exploratory runs below.
3. The scorer, correctly named. scorer-v2/score_evidence.py
   is a structure validator for evidence rows, not a
   scorer of answer quality, with scorer-v2/README.md and
   scorer-v2/README.pl.md as its documentation. It checks
   four layers separately: evidence integrity, claim
   validity (a legacy field name for textual containment
   and reference matching), process compliance, and
   outcome with cost beside it. It is a screening layer,
   not a truth detector and not the adjudicator of
   record. PASS means internal
   consistency of a row, not that a source exists. A
   consistently fabricated record can still pass, claims
   outside the declared claims list are invisible, and
   scope is a declaration. On 2026-12-31 its unit tests
   passed 143 of 143, and the 22 saved redteam F probes
   still gave FAIL 19 of 22 with PASS 3 of 22 on the named
   boundaries S4, S5 and S16.
4. Ready human labels, and their boundary. Ready human
   labels from public sets have been used for calibration:
   AVeriTeC and HaluEval (2026-12-31), SciFact
   (2027-01-01) and VitaminC from Hugging Face
   (2027-01-02; the dated record of that check sits beside the package). They
   checked the containment component of the validator and
   the blinded model auditors, not the structure
   validator as a whole, whose coverage on HaluEval is
   0 of 160. Human labels of our own answers number 0, apart from 28 and 3 marked test ratings excluded from export and analysis.
   Ready labels on other people's material validate
   neither our answers nor the ordering norm.
5. The gate. The gate definition lives in section 4 of the
   manuscript and in the gate index of the package. A PASS
   claim needs a complete ledger entry, under that full
   definition, naming exactly the artefact hash in
   question, anchor included. Every other entry is history
   about other bytes. No PASS is claimed from the
   historical gate registers, and a summary settles nothing
   by itself.
6. Q0. The current Q0 design is candidate protocol v13
   for the section 13 design:
   q0-experiment/v13/PROTOCOL-v13-EN.md,
   q0-experiment/v13/PROTOCOL-v13-PL.md and
   q0-experiment/v13/README.md with
   q0-experiment/v13/README.pl.md. Those four files are
   external to this deposit package, in the repository beside the package, not in MANIFEST.sha256;
   the paths above are repository paths, not package paths.
   Status: candidate
   only, NOT frozen; every open numeric limit is an
   unfrozen proposal, the proposed size of 312 complete
   pairs included. No confirmatory data exist under v13.
   This v13 is not the section 9 power-repair design that
   also carried the v13 name. Until a dated freeze record
   exists outside the q0-experiment folder, deposited
   before the first confirmatory run, no Q0 file is
   frozen, and a date written inside a file is a
   declaration, not proof of timing. Human labellers are still
   required before confirmatory collection and before any
   effectiveness claim: two blind labellers, a third
   adjudicating disagreements, agreement reported with
   its denominator. The current count of human labellers
   is 0.

## Exploratory, not confirmatory

Night4, Night9 and Night11 are exploratory background.
None of them is a confirmatory Q0 experiment, and none
must be cited as confirming or refuting Q0 under v13.

- Night4. Main set of 128 fresh 2026 tasks, 4 arms of 128,
  512 exchanges. By the common regex scorer, research
  with mandatory retrieval scored 111 of 128 and generic
  scored 42 of 128, a paired difference of 53.91
  percentage points, at 275 research tool calls. That
  supports, in that scope, the retrieval plus instruction
  bundle on fresh facts. It does not prove word order
  alone and it does not prove general efficacy. Limits
  named in night4-results.md stand: surrogate gold from
  tranche authors, 0 human labellers, one model family,
  regex scorer, part of gold from primary snippets, and
  time and tokens unmeasured.
- Night9. A 2 by 2 factorial, 32 fresh 2026 tasks per
  arm, 128 rows. Research order with retrieval and prose
  order with retrieval both scored 32 of 32. Both arms
  without retrieval scored 0 of 32 and abstained on every
  task. The order contrast inside retrieval was 0.00
  percentage points, below the declared 10 point
  threshold, at a ceiling and a floor that cannot
  separate the two orders on these tasks. In this scope
  the order claim is unsupported. The retrieval contrast
  bundles retrieval access with an abstention instruction,
  so it is not a pure retrieval effect size and not a
  general retrieval benefit.
- Night11. A census audit of the remaining 121 baseline
  failures from Night4, closing audit coverage at 512 of
  512 exchanges. It is an audit of Night4 records, not a
  new experiment. The semantically corrected counts in
  night11-semantic-audit.md, research 128 of 128, persona
  43 of 128, prose 43 of 128 and generic 47 of 128 with
  borderline cases counted separately and never as
  correct, mean agreement with the surrogate gold in that
  set. They do not mean truth about the world, and they
  do not upgrade Night4 to confirmatory status. Limits
  stand: surrogate gold, 0 human labellers, model
  auditors of one family, possible drift in the
  borderline criterion between tranches, self-reported
  cost, and time and tokens unmeasured.

## What is history

- Old scorer results under score_variant.py. They stay
  reproducible as process compliance measurements only.
  They are not evidence of answer quality and must not be
  cited as such. Older local copies of dryf.py and
  map_batch.py with their own tool sets are likewise
  history; counts under different taxonomies are not
  comparable.
- Q0 protocol versions v2 to v12 and their benchmark
  plans. They show how the design arrived at v13. They
  are superseded as design and were never a frozen
  confirmatory protocol. The earlier description of Q0
  as 3 arms and frozen, in the q0-experiment READMEs
  before the correction note of 2026-12-31, was wrong
  and is retracted. The design of record is the v13
  candidate above, not frozen.
- Night runs before and between the three named above,
  five-hour and six-hour mission files, redteam rounds,
  gate ledgers, attack plans and tranche reports. They
  are the dated working record, failures included. A
  verdict in one of them speaks about the exact bytes
  and scope it names, on its date, and about nothing
  later by itself.
- Package snapshots such as deposit-package,
  fix-all-package, redteam20-frozen and
  status-removal-package. They are frozen copies of
  earlier states for reproducibility. The current
  package surface is the 77-file r7 surface named in the r7 update below, and even that
  claims no DOI, no DOI-bearing deposit and no
  publication for its bytes.

## Reading rules

- Current status comes from this file plus the current
  files it names. Numbers keep the denominators, limits
  and refusals recorded beside them. A number copied
  without its limits is a new claim and needs its own
  check.
- Exploratory stays exploratory until a frozen protocol,
  fresh tasks, human labels and a completed grid say
  otherwise, in that order of record.
- Scorer PASS, gate PASS and a correct answer are three
  different things. None of them may be reported as one
  of the others.
- When status changes, update this file and its Polish
  twin in the same change, with the dated record
  that changed it named beside the new status.

## Update 2026-12-31 evening: demonstrator and power repair

Current additions: the demonstrator in demonstrator/, one question in
three variants ending PASS, FAIL and BLOCKED, 3 of 3 variants matching,
13 of 13 tests, offline declared records, not a benchmark. The Q0 power
repair in q0-experiment/POWER-REPAIR-EN.md: protocol v12 minimum power
0.0345 is a defect, the repair requires a v13 protocol with calibrated
base rates, a paired design and one confirmatory contrast, simulated
minimum power 0.808 at 200 complete tasks across four named scenarios.
Until a frozen v13 exists, Q0 stays open and no efficacy claim is
licensed. The external audit of 2026-12-31 rated the package 7 of 10, a
proven system 3 of 10 and a market product 2 of 10; record in
audit-2026-12-31-EN.md.

## Update 2027-01-02: licence, labels, validator, deposit, Q0 v13

This sync brings the map to the state of 2027-01-02. Code:
MIT OR Apache-2.0. Article text and records: CC BY-NC-ND 4.0.
Ready human labels used: AVeriTeC, HaluEval, SciFact and
VitaminC; human labels of our own answers: 0, apart from 28 and 3 marked test ratings excluded from export and analysis. The scorer is a
structure validator, not a scorer of answer quality. Deposit:
GitHub only, no DOI-bearing record deposit, no DOI. Q0: v13
candidate, not frozen, no confirmatory data; the v13 in the
2026-12-31 evening note above is the section 9 power-repair
design of that name, not the section 13 candidate now current.

Documentation stop, 2027-01-02: this sync closes the
documentation round. No further documentation is added for its
own sake; the next change to this map needs a dated record
that changes status - a freeze, a deposit with DOI, human
labels of our answers, or a decision by Paulina - named beside
the new status, in both language versions in the same change.

## Update 2027-01-02, second sync: checklists, STATUS, OSF plan, Krippendorff amendment

Pointer sync only; no status above changes. This round was ordered
as work, and the documentation stop above still stands for
documentation added for its own sake.

- Venue checklists filled honestly against the current manuscript:
  pro-checklists.md and pro-checklists-pl.md. NeurIPS 3 Yes, 9 No,
  4 N/A of 16; ARR 6 Yes, 8 No, 5 N/A of 19; ICLR 1 of 8
  requirements met in substance. Verdict: not submission-ready;
  anonymity, length, 0 human labels of our own answers, apart from 28 and 3 marked test ratings excluded from export and analysis, unmeasured cost and 2 of 5
  dataset licences verified are the blockers.
- STATUS.md pointers were drafted for 12 local folders; the
  repository integration in r7 below names the 11 repository
  folders that carry one. Each points back to this map
  and creates no new result.
- OSF preregistration plan: osf-preregistration-plan-en.md and
  osf-preregistration-plan-pl.md. Plan only. Nothing is filed,
  there is no registration number and no DOI, and filing needs
  Paulina's explicit go on the exact final text.
- Krippendorff amendment: q0-experiment/v13/KRIPPENDORFF-AMENDMENT-EN.md
  and the Polish twin, both external to this deposit package, in
  the repository beside the package, not in MANIFEST.sha256.
  Superseded in r17: the amendment was merged into the protocol
  on 2027-01-02, so the protocol gate is now nominal Krippendorff
  alpha 0.800 for the primary claim, 0.667 to below 0.800 demoting
  to tentative, below 0.667 a failed measurement, and Cohen kappa
  0.60 is descriptive only, no longer the gate. The merge no
  longer blocks the freeze; the open freeze decisions and the
  missing preregistration do. Q0 stays a candidate, not frozen,
  with 0 confirmatory data and 0 human labellers.

## Update 2027-01-02, r7 integration: short paper, standards, STATUS

Integration only; no result changes and authorship is unchanged:
Paulina Janowska and Gniewka together, by the 2026-12-29 decision.

- Short versions paper/paper-short-en.md and paper/paper-short-pl.md
  sit beside the long manuscripts, derived from them, no new result,
  narrower claim governs on divergence. Figure 1 is the two-panel
  paper/figure1-same-search-limit.svg; panel B bundles retrieval
  with order and is labelled as not an ordering effect in the figure
  and in both captions.
- Professional standards audits pro-standards-a.md (English),
  pro-standards-b.md and pro-audit-c.md (Polish) and the filled venue
  checklists pro-checklists.md and pro-checklists-pl.md sit at the
  repository root. The checklists were filled against the r5
  manuscript; the blocker list was rechecked against r7 on
  2027-01-02 and is unchanged: anonymity and length, 0 human labels
  of our own answers, apart from 28 and 3 marked test ratings excluded from export and analysis, unmeasured token and money cost, 2 of 5 dataset
  licences verified. Verdict stays not submission-ready.
- STATUS.md sits in 11 repository folders: the root, paper, research,
  gate, q0-experiment, q0-experiment/v13, q0-experiment/interceptor,
  q0-experiment/fix48, scorer-v2, demonstrator and human-eval-v2.
  Each points back to this map and creates no new result. The local
  deposit-package history snapshot is not in the repository and has
  no STATUS pointer there.
- Package surface is 85 files; MANIFEST.sha256 lists the other 84
  and excludes itself. Relative links inside the package replace
- r10 additions: short versions also in LaTeX and PDF (not a venue
  template, not anonymized), data and code availability EN/PL
  (`data-code-availability-en.md`: no code and no raw data in the
  package, three JSONL ledgers, Tables 1 and 2), EN/PL parity audit
  (`paper/parity-en-pl-r10.md`: key numbers both sides, structure and
  bibliography still differ), venue checklists refilled against r7.
  links pinned to an earlier commit, so the package reads the same
  in the repository and in a copied folder. Cite the commit that
  contains these bytes together with the manifest hash.
- OSF plan and the Krippendorff amendment are in the repository at
  osf-preregistration-plan-en.md, osf-preregistration-plan-pl.md and
  q0-experiment/v13/KRIPPENDORFF-AMENDMENT-EN.md with its Polish twin,
  the amendment external to this deposit package, not in
  MANIFEST.sha256. Plan only: nothing filed, no registration
  number, no DOI.
