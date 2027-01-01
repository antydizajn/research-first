# Night9 sources

Night9 factorial check, retrieval against order: 32 fresh tasks per arm, 128 arm-task rows.

This folder holds copies of the 15 night9 source files from the
article workspace, copied here on 2026-12-31 so the manuscript
pointer to `q0-experiment/night9/` names files that are actually
here. Of the 15, 14 are byte-identical and 1 carries one redaction,
the home-directory path replaced by `<home>` on 2026-12-31,
so a strict home-path scan of this folder is clean. The originals
stay where they were and stay unredacted; nothing was deleted.
../check_copy_drift.py compares every copy with its original and
fails on any other difference. This folder adds no human labels
and raises no manuscript claim: the limits written in the protocol,
results and redteam files below stay the limits of record.

Contents, 15 source files plus this README, README.pl.md and
SHA256SUMS:

- `night9-ans-p0.jsonl`
- `night9-ans-pr.jsonl`
- `night9-ans-r0.jsonl`
- `night9-ans-rr.jsonl`
- `night9-gold.jsonl`
- `night9-protocol.md`
- `night9-push-receipt.md`
- `night9-q.jsonl`
- `night9-redteam-r2.md`
- `night9-redteam.md`
- `night9-results-pl.md`
- `night9-results-raw.txt`
- `night9-results.md`
- `night9-runner-briefs.md`
- `night9-score.py`

MANIFEST.sha256 at the repository root covers the 58 package files,
not this folder. Package files and q0-experiment/ sit side by side
at the repository root, so the package verification script in the
main README must run on a package-only tree, not on the whole
repository root; SHA256SUMS here covers this folder, and
../SHA256SUMS covers q0-experiment/ as a whole. Verify with
sha256sum -c SHA256SUMS inside this folder.
