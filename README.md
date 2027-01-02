# Research-first: evidence before claims

Paulina Janowska and Gniewka, authors together. Gniewka is an AI agent and co-author. Polish version: [README.pl.md](README.pl.md).

Research-first here is a work order: name the people who do the work, read what they made, errors included, write conclusions last. A number without a denominator does not enter a conclusion. A claim stronger than its evidence gets weakened or dropped, and we decide that cut and record it.

Whether that order improves outcomes, we do not know yet. Our own past practice does not meet that norm. Section 19 counts that history; it does not close it.

## What the checks found

Sections 9 and 11 to 19 add checks and calibration. Section 10 built the blind human survey instrument; we collected no human labels. None of sections 9 to 19 strengthens a section 8 claim.

- **Equal search limit, 64 public tasks**, at least once and at most twice per task, strict normalized label-and-substring matching: research 42 of 64, persona 43 of 64, prose 41 of 64, generic 43 of 64. The searches themselves could differ. Against prose the gap is one task, and research missed the frozen 10-point margin (section 11). No ordering advantage is shown.
- **Separate 128-task set, different rule**, strict regex matching of required accept patterns with no excluding reject pattern: research 111 of 128, best baseline 42 of 128, at at least 275 tool calls reported by the runners. That contrast bundles retrieval with order and rests on surrogate labels. Human labellers numbered 0 (section 3).
- **Labels:** human labels of our answers, none. Ready sets validate neither our answers nor the ordering (sections 10 and 12). Checking whether cited text contains a claim's wording gave kappa 0.0329 on 468 AVeriTeC claims and 0.0500 on 90 SciFact claims, both intervals including zero (sections 12 and 19).
- **Review and freeze:** a GPT review scored an earlier version 4.8/10, with model, prompt, operator and independence unrecorded and no review record here. Stage A hashed a candidate design without freezing it. Stage B, the run freeze, is open, recruited people number 0, against a proposed, unfrozen 20 (16 raters and 4 adjudicators) (section 19).
- **Cost:** token and money cost unmeasured. Our record shows 0 sales and 0 customers for research-first, a declaration about our channel.
- **Interceptor:** a hypothesis, 0 users in the record (sections 13 to 15, 17 and 19). English-only test in section 19: false blocks 61 of 72 for version 2 and 67 of 72 for version 1, bypasses 3 of 272, denominators counting prompts in scenario clusters, not independent trials, labels from case construction, the author having read earlier results, no Polish cases tested. After a fabricated source record, 71 of 272 passed, 3 of them already passing, so 68 passed only after it. The validator rejected 19 of 22 attack probe rows; the other 3 passed as named contract boundaries, not successes, and a passing probe means consistent form, not a caught attack.

Detailed repair records sit beside this package, not inside it. From this package alone, the manifest, the number parity and the gate registers under the section 19 rule recompute; most other results need those records (section 19).

## Read it in this order

1. The article: [paper/manuscript.md](paper/manuscript.md). Section 8 holds claims C1 to C12 with statuses and governs over older records, for those claims only. Sections 17 to 19 report later checks and the repair round.
2. Cite the article, not the dated records in `research/` and `gate/`.
3. Check an exact version against [MANIFEST.sha256](MANIFEST.sha256), which lists hashes for both manuscripts, so a citation names its language version.

## Status, package, licence

Working manuscripts, version 2027-01-02, publicly deposited in the GitHub repository https://github.com/antydizajn/research-first . No journal, no DOI and no peer-reviewed publication; no journal submission or promotion claimed. This README does not settle any review verdict.

The package holds 59 files; [MANIFEST.sha256](MANIFEST.sha256) lists the other 58 with hashes and excludes itself. Article in `paper/`, research records in `research/`, gate records in `gate/`, citation metadata in [CITATION.cff](CITATION.cff). To verify, copy the 58 listed paths plus the manifest into an empty folder, keeping relative paths, and run `sha256sum -c MANIFEST.sha256`. No errors proves only file-manifest match; extra files are ignored and unchecked.

Paulina Janowska decided the authorship on 2026-12-29 at 19:06 CET: "Paulina i Gniewka razem", for this work only. Single files may lack AI disclosure inside the file, so silence in one record is not human-only authorship. All rights reserved for the package files; reading the article and testing the idea without using the files or running their code need no permission, and neither does quoting as the law allows. For anything else, get prior written permission from Paulina Janowska through the GitHub handle `antydizajn`; silence is not permission. [LICENSE.md](LICENSE.md) gives the exact scope and governs if this summary differs.
