# Data and code availability, research-first package 2027-01-02-r20

Authors of this record: Paulina Janowska and Gniewka, together.
Polish twin: `data-code-availability-pl.md`. Neither language
prevails; where they differ, the narrower claim governs.

## Verdict first

This package contains no code files and no raw data files. That is
the finding, not a detail. Of the 85 package files, the
data-bearing ones are three gate ledgers in JSONL form
(`gate/manuscript-gate-ledger.jsonl`,
`gate/manuscript-pl-gate-ledger.jsonl`,
`gate/outline-gate-ledger.jsonl`) and the numbers printed in
Tables 1 and 2 of the short versions
(`paper/paper-short-en.md`, `paper/paper-short-pl.md`), from which
Figure 1 (`paper/figure1-same-search-limit.svg`) is drawn. Every
other package file is prose, metadata, a licence text, a checklist
or a status pointer. Most results in the article cannot be
recomputed from this package alone, and no sentence in this record
claims otherwise.

## What is in the package

- Article: long manuscripts EN and PL, short versions EN and PL
  in Markdown, LaTeX and PDF, Figure 1 as SVG and PDF, in
  `paper/`. The LaTeX files are the typesetting source of the
  short versions; the PDFs are rendered from the same Markdown
  bytes. Neither is a venue template and neither is anonymized.
- Records: research records in `research/`, gate records and the
  three JSONL ledgers in `gate/`, professional standards audits
  and venue checklists at the root, the OSF preregistration plan
  EN and PL at the root. The plan is a plan only: nothing is
  filed, no preregistration exists, no DOI exists for this work.
- Metadata and licences: `CITATION.cff`, `LICENSE.md`,
  `LICENSE-MIT`, `LICENSE-APACHE`, `MANIFEST.sha256` with 84
  entries for the other 84 of the 85 package files.
- This record and its Polish twin, and the EN/PL parity audit
  `paper/parity-en-pl-r10.md`.

## What is not in the package

- No code: no scorer, no structure validator, no analysis script,
  no experiment runner, no environment file, no dependency list
  with versions. Code is recorded to sit in the project repository
  beside the article package and in dated working folders with
  hash lists, dual-licensed MIT OR Apache-2.0 at the recipient's
  choice. A reader of this package cannot run it, cannot check
  its version against the numbers, and cannot recompute a single
  score from raw outputs, because raw outputs are also absent.
- No raw data: no task lists, no prompts per arm, no model
  answers, no per-call records, no gold packets. Human labels of
  our own answers number 0, apart from 28 and 3 marked test
  ratings excluded from export and analysis, so there is no label
  dataset of our own to deposit.
- No token or money cost records: cost stayed unmeasured, so
  there is nothing to release and no cost claim to check.

## Third-party data, licences as recorded

Ready human labels were reused, not redistributed here. Licences
as named in the short versions: AVeriTeC CC BY-NC 4.0; FreshQA
repository Apache-2.0 with its data-sheet boundary; SciFact
claims and annotations CC BY 4.0 with S2ORC abstracts under
ODC-By 1.0; VitaminC CC BY-SA 3.0 and Wikipedia terms; HaluEval
MIT as recorded, with source licences unverified in the package.
Gold packets containing third-party sources may not be fully
redistributable; a future deposit must name that exception in
advance and substitute source metadata, hashes and locators.

## Licence split for this package

Article text and records CC BY-NC-ND 4.0 with attribution to
Paulina Janowska and Gniewka. Code, where it exists outside this
package, MIT OR Apache-2.0 at the recipient's choice. Logo and
ANTYDIZAJN marks all rights reserved. `LICENSE.md` governs. The
ND term restricts reuse of the records, including the ledgers,
which is a real limit on reanalysis and is named here rather than
hidden. A future deposit should separate a label-data licence
from the text licence; today there is no label data in this package to license.

## What a recomputable deposit still needs

One archived supplement with its own version DOI holding: task
lists and prompts per arm, raw model outputs, scoring and
analysis code with an environment file and exact commands, model
versions and decoding parameters per run, per-call records, the
gold packets or their lawful substitute, and a data dictionary.
Until that exists, reproducibility answers in
`pro-checklists.md` stay No, correctly.

## Verification a reader can do today

Count 85 files, then run `sha256sum -c MANIFEST.sha256` from the
package root; 84 of 84 entries should pass. That proves
file-manifest match only. It proves nothing about authorship of
the manifest and nothing about the truth of any claim. Cite the
repository commit that contains these bytes together with the
manifest hash, not a later head. No journal, no DOI, no peer
review and no submission are claimed for this version.
