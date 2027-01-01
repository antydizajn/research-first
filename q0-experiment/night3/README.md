# Night3 sources

Night3 pilot: 16 fresh tasks, 4 arms, 64 exchanges, surrogate gold, 0 human labellers.

This folder holds byte-identical copies of the 18 night3 source
files from the article workspace, copied here on 2026-12-31 so the
manuscript pointer to `q0-experiment/night3/` names files that are
actually here. The originals stay where they were; nothing was
deleted or rewritten in the copy. This folder adds no human labels
and raises no manuscript claim: the limits written in the protocol,
results and redteam files below stay the limits of record.

Contents, 18 source files plus this README, README.pl.md and
SHA256SUMS:

- `night3-article-section-en.md`
- `night3-article-section-pl.md`
- `night3-full-arms.md`
- `night3-pilot-answers.jsonl`
- `night3-pilot-results.md`
- `night3-pilot-tasks.jsonl`
- `night3-prose-recalc.json`
- `night3-prose-recalc.md`
- `night3-push-receipt.md`
- `night3-redteam-r2a.md`
- `night3-redteam-r2b.md`
- `night3-redteam-r3.md`
- `night3-redteam-r4.md`
- `night3-redteam1.md`
- `night3-redteam2.md`
- `night3-research-arm.jsonl`
- `night3-research-arm.md`
- `night3-thinking-chains.md`

MANIFEST.sha256 at the repository root covers the 58 package files,
not this folder. Package files and q0-experiment/ sit side by side
at the repository root, so the package verification script in the
main README must run on a package-only tree, not on the whole
repository root; SHA256SUMS here covers this folder, and
../SHA256SUMS covers q0-experiment/ as a whole. Verify with
sha256sum -c SHA256SUMS inside this folder.
