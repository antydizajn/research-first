# Research-first: evidence before claims

Paulina Janowska and Gniewka, authors of the article together. Gniewka is an AI agent and co-author. Polish version: [README.pl.md](README.pl.md).

Research-first here is a work order: name the people who do the work, read what they made, errors included, write conclusions last. A number without a denominator does not enter a conclusion. A claim stronger than its evidence gets weakened or dropped, and we decide that cut and record it.

## Start here

Status first: working manuscripts, package 2027-01-02-r20, public on
GitHub only. No journal, no DOI, no peer review, no submission claimed.
Map of record: [CURRENT-STANDARD-EN.md](CURRENT-STANDARD-EN.md) and
[STATUS.md](STATUS.md). Short version, same authorship, no new result:
[paper/paper-short-en.md](paper/paper-short-en.md) (Polish:
[paper/paper-short-pl.md](paper/paper-short-pl.md)). Venue checklists,
filled honestly, verdict not submission-ready:
[pro-checklists.md](pro-checklists.md). Professional standards audits:
[pro-standards-a.md](pro-standards-a.md),
[pro-standards-b.md](pro-standards-b.md),
[pro-audit-c.md](pro-audit-c.md). Short version also as
[paper/paper-short-en.tex](paper/paper-short-en.tex) and
[paper/paper-short-en.pdf](paper/paper-short-en.pdf), Polish
[paper/paper-short-pl.tex](paper/paper-short-pl.tex) and
[paper/paper-short-pl.pdf](paper/paper-short-pl.pdf); neither is a
venue template or anonymized. Data and code availability, with the
finding that this package holds no code and no raw data:
[data-code-availability-en.md](data-code-availability-en.md).
EN/PL parity audit: [paper/parity-en-pl-r10.md](paper/parity-en-pl-r10.md).

Whether that order improves outcomes, we do not know yet. Our own past practice does not meet that norm. Section 19 recounts that history; it does not close it.

## What the checks found

- Sections 9 and 11 to 19 add checks and narrow calibration.
- Section 10 built the partly blind human survey instrument, with procedural blinding only, not cryptographic blinding. It collected no labels for our answers apart from 28 marked test or invalid ratings excluded from export and analysis in the record dated 2026-12-31.
- A second survey in section 11 carries 64 responses and also collected no labels apart from 3 marked test ratings recorded when it was put online and excluded from export.
- Ready human labels from public sets were used to check the containment component and the model auditors, not the structure validator as a whole, whose coverage on HaluEval is 0 of 160 (sections 12 and 19).
- None of sections 9 to 19 strengthens a section 8 claim.

- **Equal search limit, 64 public tasks**, at least once and at most twice per task, strict normalized label-and-substring matching: research 42 of 64, persona 43 of 64, prose 41 of 64, generic 43 of 64. The searches themselves could differ. Against prose the gap is one task, and research missed the frozen 10-point margin (section 11). No ordering advantage is shown.
- **Separate 128-task set, different rule**, strict regex matching of required accept patterns with no excluding reject pattern: research 111 of 128, best baseline 42 of 128, at at least 275 tool calls reported by the runners. That contrast bundles retrieval with order and rests on surrogate labels. Human labellers numbered 0 (section 3).
- **Labels:** ready human labels checked the containment component and the model auditors, not the structure validator as a whole: AVeriTeC, HaluEval, SciFact and VitaminC, the last from Hugging Face (sections 12 and 19); human labels of our own answers number 0, apart from 28 and 3 marked test ratings excluded from export and analysis (sections 10 and 11). Ready sets validate neither our answers nor the ordering (sections 10 and 12). Checking whether cited text contains a claim's wording gave kappa 0.0329 on 468 AVeriTeC claims and 0.0500 on a 90-claim SciFact sample, both intervals including zero; on the full 300-claim SciFact pool kappa was 0.0601, interval 0.0031 to 0.1210, accuracy 106 of 300 against 124 of 300 for the majority class (sections 12 and 19). On 42290 VitaminC pairs of revision type real, in 13645 case_id clusters, from Hugging Face the same check gave kappa -0.0044, cluster-bootstrap interval -0.0079 to -0.0010. The pair label there follows from a contrastive construction, not from independent adjudication of each pair. A blinded model auditor (blinding was procedural only: gold in the same directory, no session record proving the auditors did not look) scored 80 of 90, kappa 0.8333, on a stratified sample drawn from 42286 pairs after one case_id of 4 rows was excluded.
- **Review and freeze:** a GPT review scored an earlier version 4.8/10, with model, prompt, operator and independence unrecorded and no review record here. Stage A hashed a candidate design without freezing it. Stage B, the run freeze, is open, recruited people number 0, against a proposed, unfrozen 20 (16 raters and 4 adjudicators) (section 19).
- **Cost:** token and money cost unmeasured. Our record, read on 2027-01-02, shows 0 sales and 0 customers for research-first in the period that record covers, a declaration about our channel.
- **Interceptor:** a hypothesis, 0 users in the record (sections 13 to 15, 17 and 19). English-only test in section 19: false blocks 61 of 72 for version 2 and 67 of 72 for version 1, bypasses 3 of 272 for version 2 and 2 of 272 for version 1, the 80 bare prompts in 40 scenario clusters and the 60 supplied prompts in 30 clusters, the remaining 204 cases (128 night4, 64 ready-set and 12 benchmark supplied) with no cluster structure in the source record, so clustering unknown, denominators counting prompts, not independent trials, labels from case construction, the author having read earlier results, no Polish cases tested. After a fabricated source record, 71 of 272 passed, 3 of them already passing, so 68 passed only after it. The validator rejected 19 of 22 attack probe rows; the other 3 passed as named contract boundaries, not successes, and a passing probe means consistent form, not a caught attack.

Detailed repair records sit beside this package, not inside it. From this package alone, the manifest, the number parity and the gate registers under the section 19 rule recompute; most other results need those records (section 19). Number parity is claimed for the long manuscripts, the two READMEs and the two current-standard maps, not for the short pair: the short versions are separate condensations, 32 headings in English and 24 in Polish, each carrying its divergence list, and where they diverge the narrower claim governs. Dated research and gate records keep the wording of their date as snapshots; the article, the READMEs, the current-standard maps, the short versions and the availability, checklist and preregistration notes use reader language for records of cost and of steps taken.

## Read it in this order

1. The short version first: [paper/paper-short-en.md](paper/paper-short-en.md). Then the article: [paper/manuscript.md](paper/manuscript.md). Section 8 holds claims C1 to C12 with statuses and governs over older records, for those claims only. Sections 17 to 19 report later checks and the repair round.
2. Cite the article, not the dated records in `research/` and `gate/`.
3. Check an exact version against [MANIFEST.sha256](MANIFEST.sha256), which lists hashes for both manuscripts, so a citation names its language version.

## Status, package, licence

Working manuscripts, version 2027-01-02-r20, dated 2027-01-02. These bytes are publicly deposited in the GitHub repository https://github.com/antydizajn/research-first . Cite the repository commit that contains them together with the manifest hash that names these bytes, not a later head. No journal, no DOI and no peer-reviewed publication; no journal submission or promotion claimed. No review under our own gate rule has passed the current manuscript fingerprints. Paulina consented to putting these bytes on GitHub; that consent is not a passed review. Neither that deposit nor a later record deposit of these bytes would be evidence that the gate rule in sections 4, 8 and 16 was met. This README does not settle any review verdict.

The package holds 85 files; [MANIFEST.sha256](MANIFEST.sha256) lists the other 84 with hashes and excludes itself. Article in `paper/`, research records in `research/`, gate records in `gate/`, citation metadata in [CITATION.cff](CITATION.cff). To verify, first count the files: the package holds 85 files in total, and a copy with any other count is not this package. Copy the 84 listed paths plus the manifest into an empty folder, keeping relative paths. Count again inside that folder: 85 files. On Linux and macOS, run `find . -type f | wc -l` inside that folder; it counts hidden files too, including `.gitattributes`, and must print 85. On Windows, in PowerShell inside that folder, run `(Get-ChildItem -Recurse -File -Force).Count`; `-Force` includes hidden files, and it must print 85. Then run `sha256sum -c MANIFEST.sha256` from the root of that folder, because the manifest paths are relative to the package root. On macOS without `sha256sum`, run `shasum -a 256 -c MANIFEST.sha256` from the same root instead. No errors proves only file-manifest match. The command ignores extra files, which is why the count of 85 comes first; it also proves nothing about who wrote the manifest, so an external anchor, a live commit or a dated record naming the manifest fingerprint, is what ties these bytes to a deposit.

Paulina Janowska decided the authorship on 2026-12-29 at 19:06 CET: "Paulina i Gniewka razem", for the article alone, not for every package file. Single files may lack AI disclosure inside the file, so silence in one record is not human-only authorship. Licence, changed by Paulina Janowska on 2027-01-02: code in this repository is dual-licensed MIT OR Apache-2.0 at the recipient's choice, texts in [LICENSE-MIT](https://github.com/antydizajn/research-first/blob/426bb8e2a1b7fcc6044aa1d5f3a8f5a869c6397c/LICENSE-MIT) and [LICENSE-APACHE](https://github.com/antydizajn/research-first/blob/426bb8e2a1b7fcc6044aa1d5f3a8f5a869c6397c/LICENSE-APACHE); the article text and the records are CC BY-NC-ND 4.0, verbatim noncommercial sharing with attribution, no derivatives; the logo and ANTYDIZAJN marks stay all rights reserved. Copying `.gitattributes` alone or `MANIFEST.sha256` alone needs no permission, and neither does quoting as the law allows. Use beyond those grants takes prior written permission from Paulina Janowska through the GitHub handle `antydizajn`; silence is not permission. [LICENSE.md](LICENSE.md) gives the exact scope and governs if this summary differs.
