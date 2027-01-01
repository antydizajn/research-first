# Night8 sources

Night8 audit of baseline failures.

This folder holds byte-identical copies of the 6 night8 source
files from the article workspace, copied here on 2026-12-31 so the
manuscript pointer to `q0-experiment/night8/` names files that are
actually here. The originals stay where they were; nothing was
deleted or rewritten in the copy. This folder adds no human labels
and raises no manuscript claim: the limits written in the protocol,
results and redteam files below stay the limits of record.

Contents, 6 source files plus this README, README.pl.md and
SHA256SUMS:

- `night8-audit-sample.jsonl`
- `night8-heartbeat-0828.md`
- `night8-protocol.md`
- `night8-push-receipt.md`
- `night8-redteam.md`
- `night8-semantic-audit.md`

MANIFEST.sha256 at the repository root covers the 58 package files,
not this folder. Package files and q0-experiment/ sit side by side
at the repository root, so the package verification script in the
main README must run on a package-only tree, not on the whole
repository root; SHA256SUMS here covers this folder, and
../SHA256SUMS covers q0-experiment/ as a whole. Verify with
sha256sum -c SHA256SUMS inside this folder.
