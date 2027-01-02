> Deposit overlay, 2026-12-30: this file is a dated historical working record, and its claims and statuses are superseded by the [manuscript claim ledger in section 8](../paper/manuscript.md#8-limitations-claim-ledger-and-open-decisions). Read it as evidence of how the work ran, not as a claim of the article.

> English translation. Polish original: [tranche-d-polish-deposit.md](tranche-d-polish-deposit.md). The Polish original is the source; in case of any discrepancy, the Polish version prevails.

# Tranche D: Polish version and deposit package without deposit

Date: 2026-12-29 19:07 CET. Zero deposit, zero submission, zero publication.

Correction note 2026-12-30, round 20. The placeholder
authorship and licence lines below are a dated snapshot of
this record. They do not govern now. Paulina Janowska decided
the article authorship on 2026-12-29 at 19:06 CET, in the
words "Paulina i Gniewka razem", for the article only. The
package licence was then all rights reserved, with no open licence
granted, as ../LICENSE.md then stated. On 2027-01-02 the licence
changed to the split in the current ../LICENSE.md: text and records
CC BY-NC-ND 4.0, code MIT OR Apache-2.0, logo and ANTYDIZAJN marks
reserved.

## Result

- paper/manuscript-pl.md, Polish version: Polish translation of the source manuscript
  paper/manuscript.md, English version, historical source sha256
  15e7c525eb38382c6bac6a74cee4865f211bf947c82fbd4551dde574c6f33287,
  historical Polish translation sha256
  f15db40bb6843aca3aad55853df19ba8d1f4d37ae2ab3785a3537d179f85d8c8.
  The translation note in the file names the source hash outright and stands outside
  the translated content.
- deposit-package/: prepared package without deposit, status BLOCKED,
  manifest sha256 b671c8cbae3ff9784bac80a74da32d9e3aa7399e38578937ffd6bfedd1920a67.

## Translation denominators

- Numeric tokens: 231/231 matching, 105/105 unique, zero missing,
  zero excess, after excluding the translation note with the source hash.
  Method: multiset of numeric tokens from regex, EN to PL comparison.
- Headings: 11/11. arXiv references: 14/14 occurrences, identifiers
  in the same order. sha256 hashes in the references: matching.
- Statuses unchanged: PASS 6/6, FAIL 8/8, BLOCKED 7/7, Holm 6/6.
- Size: source 411 lines, 3811 words, 24172 B; translation 412 lines,
  3420 words, 25981 B. The line difference is the translation note.
- Emdash: 0 in the translation and package, 9 files checked.

## Deposit package, denominators

- Package files: 8/8, including MANIFEST.sha256.
  paper/manuscript.md, paper/manuscript-pl.md, .zenodo.json,
  CITATION.cff, README.md, LICENSE, AUTHORSHIP-BLOCKED.md,
  MANIFEST.sha256.
- Manifest: 7/7 files outside the manifest, sha256sum -c reports OK 7/7.
  Copies in paper/ have hashes identical with the files in the article folder.
- Placeholder metadata: 2/2 files, .zenodo.json and CITATION.cff.
  Authorship in both exclusively
  PLACEHOLDER-BLOCKED-authorship-decision-per-work, without surnames,
  affiliations and ORCID. JSON verified with a parser.
- Licence placeholder: LICENSE and the license field in .zenodo.json,
  PLACEHOLDER-BLOCKED-license-decision. No licence was
  chosen or granted, in particular CC-BY-4.0 was not substituted
  from the skill template.
- Package language: package documentation in English, paper/manuscript-pl.md
  in Polish on the explicit instruction of the tranche on the Polish version. The package is not
  public and is BLOCKED, so the one-language rule of a public
  deposit is not claimed here as met for a deposit.

## Blockers, unchanged

1. Authorship and AI disclosure per work: BLOCKED until a decision with Paulina
   Janowska for this work, recorded in the ledger next to the manuscript.
   Without a default setting from another work.
2. Licence: BLOCKED, placeholder.
3. Redteam gate on the exact hash of the artifact for deposit: required
   before deposit, canon 1.2.0, canon body sha256
   e7b28fa77af9fd377cf454bf4fb97d6d00e05341180c55491f6e6dfb1b7f6b96.
   This package does not claim PASS and this tranche did not perform gate
   attacks, this tranche's attack denominator 0/0, because the scope was
   translation and a package without deposit.

## Skills, read coverage named outright

- anti-hallucination-protocol: 225/225 lines.
- brutal-truth-anti-sycophancy: 178/178 lines.
- gniewka-work-model: 654/654 lines.
- research-deposit-and-review: 573/573 lines.
- gate canon 1.2.0: 212/212 lines.
- research-paper-writing: 220/2514 lines, the gate part at the top of the file.
  Gap named outright: the rest is an ML conference pipeline with templates,
  unused in this translation tranche. I do not claim a full reading
  of this one skill.

## What next

Paulina's per-work decision on authorship and disclosure, a decision on the licence,
then the redteam gate on the exact package hash and only then a possible
deposit. Until then BLOCKED.

---

[Back to the research index](README.md#english)
