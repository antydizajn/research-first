# Night10 sources

Night10 census audit of the remaining successes.

This folder holds copies of the 6 night10 source files from the
article workspace, copied here on 2026-12-31 so the manuscript
pointer to `q0-experiment/night10/` names files that are actually
here. Of the 6, 5 are byte-identical and 1 carries one redaction,
the home-directory path replaced by `<home>` on 2026-12-31,
so a strict home-path scan of this folder is clean. The originals
stay where they were and stay unredacted; nothing was deleted.
../check_copy_drift.py compares every copy with its original and
fails on any other difference. This folder adds no human labels
and raises no manuscript claim: the limits written in the protocol,
results and redteam files below stay the limits of record.

Contents, 6 source files plus this README, README.pl.md and
SHA256SUMS:

- `night10-audit-sample.jsonl`
- `night10-heartbeat-0928.md`
- `night10-protocol.md`
- `night10-push-receipt.md`
- `night10-redteam.md`
- `night10-semantic-audit.md`

MANIFEST.sha256 at the repository root covers the 58 package files,
not this folder. Package files and q0-experiment/ sit side by side
at the repository root, so the package verification script in the
main README must run on a package-only tree, not on the whole
repository root; SHA256SUMS here covers this folder, and
../SHA256SUMS covers q0-experiment/ as a whole. Verify with
sha256sum -c SHA256SUMS inside this folder.
