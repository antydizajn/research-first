# Research-first: evidence before claims

Paulina Janowska and Gniewka, authors together. Gniewka is an AI agent and co-author.

Polish version: [README.pl.md](README.pl.md).

## What the checks found

Sections 9 and 11 to 19 add checks and calibration. Section 10 built the blind human survey instrument; we collected no human labels. None of sections 9 to 19 strengthens a section 8 claim.

### Ordering

- Same search limit for every arm, at least once and at most twice per task, on 64 public tasks, strict normalized label-and-substring matching: research 42 of 64, persona 43 of 64, prose 41 of 64, generic 43 of 64. The searches themselves could differ. Against prose, the gap is one task, and research missed the frozen 10-point margin (section 11). No ordering advantage is shown.
- Separate 128-task set, a different rule, strict regex matching of required accept patterns with no excluding reject pattern: research 111 of 128, best baseline 42 of 128, at at least 275 tool calls reported by the runners. That contrast bundles retrieval with order and rests on surrogate labels. Human labellers numbered 0 (section 3).

### Tools, cost and gate

- Human labels of our answers: none. Ready sets validate neither our answers nor the ordering (sections 10 and 12). Checking whether cited text contains a claim's wording gave kappa 0.0329 on 468 AVeriTeC claims and 0.0500 on 90 SciFact claims. Both intervals include zero (sections 12 and 19).
- A GPT review scored an earlier version 4.8/10. Model, prompt, operator and independence went unrecorded, and no review record sits here. Stage A hashed a candidate design without freezing it. Stage B, the run freeze, is open, and recruited people number 0, against a proposed 20 (16 raters and 4 adjudicators) that stays unfrozen (section 19).

- Token and money cost stayed unmeasured. Our record shows 0 sales and 0 customers for research-first, a declaration about our channel.
- Interceptor: a hypothesis, 0 users in the record (sections 13 to 15, 17 and 19). The section 19 test ran in English only: false blocks 61 of 72 for version 2 and 67 of 72 for version 1, bypasses 3 of 272. The 80 bare prompts are 40 scenario clusters and the 60 supplied prompts are 30 clusters, so the denominators count prompts, not independent trials, and the internal cases cover supplied material only. Labels came from how the cases were built, the author had read earlier results, and no Polish cases were tested. After a fabricated source record, 71 of 272 passed, including 3 already passing, so 68 passed only after it. The validator rejected 19 of 22 attack probe rows; the other 3 passed as named contract boundaries, not successes, and a passing probe means consistent form, not a caught attack (section 19).

Detailed repair records sit beside this package, not inside it. From this package alone, the manifest, the number parity and the gate registers under the section 19 rule recompute, and most other results need those records (section 19).

## What the article asks

Research-first here is a work order: name the people who do the work, read what they made, errors included, write conclusions last. A number without a denominator does not enter a conclusion here. A claim stronger than its evidence gets weakened or dropped, and we as authors decide that cut and record it. In section 19 we count our past practice against that norm.

Whether that order improves outcomes, we do not know yet. We did not measure token or money cost.

Our own past practice does not meet that norm. Section 19 counts that history; it does not close it.

## Contents and reading order

1. The article: [paper/manuscript.md](paper/manuscript.md). Section 8 holds claims C1 to C12 with statuses. Sections 17 to 19 report later checks and the repair round.
2. Cite the article. Dated records sit in `research/` and `gate/`. On claims C1 to C12, section 8 governs over older records, and only those claims.
3. Check an exact version against [MANIFEST.sha256](MANIFEST.sha256). It lists hashes for both manuscripts, so a citation names its language version.

## Status

Working manuscripts, version 2027-01-01, no journal, no DOI, no deposit, submission, publication or promotion claimed.

This README does not settle any review verdict.

## Package

The package holds 59 files. [MANIFEST.sha256](MANIFEST.sha256) lists the other 58 with their hashes and excludes itself. The article sits in `paper/`, research records in `research/`, gate records in `gate/`, citation metadata in [CITATION.cff](CITATION.cff).

To verify, copy the 58 listed paths plus the manifest into an empty folder, keeping relative paths, run `sha256sum -c MANIFEST.sha256`. A run without errors proves only file-manifest match. Extra files are ignored, so you will not have checked them.

## Authors and licence

Paulina Janowska decided the authorship of this work on 2026-12-29 at 19:06 CET: "Paulina i Gniewka razem". The decision covers this work only. Single files may lack AI disclosure inside the file, so silence in one record is not human-only authorship.

All rights are reserved for the package files. Anyone may read the article without permission and test the idea without using the package files and without running their code. Quoting as the law allows needs no permission, and copying `.gitattributes` alone or `MANIFEST.sha256` alone needs none either.

Without prior written permission from Paulina Janowska, do not copy, modify, distribute or use the article or other files, in whole or in part, commercially or otherwise. Write for permission through the GitHub handle `antydizajn`.

A reply granting permission names both authors, the scope, files and hashes, the date, and Gniewka's consent or refusal. A reply missing any element is incomplete permission, silence is not permission, and a written revocation ends permission for future use. Only after such a reply may you copy, adapt, distribute or use the files, within the granted scope. [LICENSE.md](LICENSE.md) gives the exact scope, and the licence file governs if this summary differs.
