#!/usr/bin/env python3
"""Detect drift between q0-experiment copies and workspace originals.

Scope: the night3/ to night11/ source copies and the human-eval-v2/
survey-application copy. Their originals live in the article
workspace: night files at its root under the same name, application
files under human-eval-v2-app/.

Expected, named differences are the only differences allowed:

- 5 night files carry one redaction each, the home-directory path
  replaced by <home> on 2026-12-31, so a strict home-path scan of
  q0-experiment/ is clean. The originals stay unredacted.
- The 2 human-eval-v2 README files carry an appended folder note;
  the copy must start with the original bytes exactly.

Everything else must be byte-identical. A changed copy, a changed
original, a missing original, an original with no copy, a changed
redaction count, or a home-directory path anywhere in a checked
copy is a failure. Exit 0 only when every pair passes; exit 1 on
any failure; exit 2 when the q0 root itself is missing. A tree
without the workspace originals therefore fails, never passes
silently.

Usage:
    python3 check_copy_drift.py [--q0 DIR] [--originals DIR] [--json]

Defaults: --q0 is the folder holding this script, --originals is
its parent folder.
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path

# Split on purpose: the literal needle must not sit in q0-experiment/,
# or the strict home-path scan this redaction exists for would hit
# this script itself.
NEEDLE = b"/home/" + b"hatch"
REPLACEMENT = b"<home>"

NIGHT_FOLDERS = [f"night{n}" for n in range(3, 12)]
APP_FOLDER = "human-eval-v2"
APP_ORIGINALS = "human-eval-v2-app"

# Copy path relative to q0 root -> expected needle count in original.
EXPECTED_REDACTIONS = {
    "night4/night4-redteam-r3.md": 1,
    "night4/night4-redteam-r4.md": 1,
    "night4/night4-redteam1.md": 1,
    "night9/night9-push-receipt.md": 1,
    "night10/night10-redteam.md": 1,
}
# Copies allowed to extend the original with an appended note.
EXPECTED_APPENDS = {
    "human-eval-v2/README.md",
    "human-eval-v2/README.pl.md",
}
FOLDER_META = {"README.md", "README.pl.md", "SHA256SUMS"}


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def collect_pairs(q0, originals, night_folders=NIGHT_FOLDERS):
    """Return (pairs, problems). Pair: (copy_rel, copy_path, orig_path)."""
    pairs = []
    problems = []
    seen_copies = set()
    for folder in night_folders:
        folder_path = q0 / folder
        if not folder_path.is_dir():
            problems.append((folder, "MISSING_FOLDER"))
            continue
        for copy_path in sorted(folder_path.iterdir()):
            if not copy_path.is_file() or copy_path.name in FOLDER_META:
                continue
            rel = f"{folder}/{copy_path.name}"
            pairs.append((rel, copy_path, originals / copy_path.name))
            seen_copies.add(rel)
        for orig_path in sorted(originals.glob(f"{folder}-*")):
            if orig_path.is_file() and f"{folder}/{orig_path.name}" not in seen_copies:
                problems.append((f"{folder}/{orig_path.name}", "UNCOPIED_ORIGINAL"))
    app_path = q0 / APP_FOLDER
    if not app_path.is_dir():
        problems.append((APP_FOLDER, "MISSING_FOLDER"))
    else:
        for copy_path in sorted(p for p in app_path.rglob("*") if p.is_file()):
            if copy_path.name == "SHA256SUMS":
                continue
            rel = copy_path.relative_to(q0).as_posix()
            orig_rel = copy_path.relative_to(app_path)
            pairs.append((rel, copy_path, originals / APP_ORIGINALS / orig_rel))
            seen_copies.add(rel)
        app_originals = originals / APP_ORIGINALS
        if app_originals.is_dir():
            for orig_path in sorted(p for p in app_originals.rglob("*") if p.is_file()):
                rel = f"{APP_FOLDER}/{orig_path.relative_to(app_originals).as_posix()}"
                if rel not in seen_copies:
                    problems.append((rel, "UNCOPIED_ORIGINAL"))
    return pairs, problems


def check_pair(rel, copy_path, orig_path):
    """Return (status, detail). Status OK* passes, anything else fails."""
    if not orig_path.is_file():
        return "MISSING_ORIGINAL", f"original not found: {orig_path.name}"
    copy_data = copy_path.read_bytes()
    orig_data = orig_path.read_bytes()
    if NEEDLE in copy_data:
        return "HOME_PATH_IN_COPY", "home-directory path present in copy"
    if rel in EXPECTED_REDACTIONS:
        count = orig_data.count(NEEDLE)
        if count != EXPECTED_REDACTIONS[rel]:
            return (
                "REDACTION_COUNT_CHANGED",
                f"original needle count {count}, expected {EXPECTED_REDACTIONS[rel]}",
            )
        if copy_data == orig_data.replace(NEEDLE, REPLACEMENT):
            return "OK_REDACTED", f"sha256 {sha256(copy_data)}"
        return "DRIFT", "copy differs from redacted original"
    if rel in EXPECTED_APPENDS:
        if copy_data.startswith(orig_data) and len(copy_data) > len(orig_data):
            return "OK_APPENDED", f"sha256 {sha256(copy_data)}"
        return "DRIFT", "copy does not extend the original bytes"
    if copy_data == orig_data:
        return "OK", f"sha256 {sha256(copy_data)}"
    return "DRIFT", (
        f"copy sha256 {sha256(copy_data)} != original sha256 {sha256(orig_data)}"
    )


def run(q0, originals, night_folders=NIGHT_FOLDERS):
    pairs, problems = collect_pairs(q0, originals, night_folders)
    results = []
    for rel, copy_path, orig_path in pairs:
        status, detail = check_pair(rel, copy_path, orig_path)
        results.append({"path": rel, "status": status, "detail": detail})
    for rel, status in problems:
        results.append({"path": rel, "status": status, "detail": ""})
    results.sort(key=lambda r: r["path"])
    failures = [r for r in results if not r["status"].startswith("OK")]
    summary = {
        "pairs": len(pairs),
        "ok": sum(1 for r in results if r["status"] == "OK"),
        "ok_redacted": sum(1 for r in results if r["status"] == "OK_REDACTED"),
        "ok_appended": sum(1 for r in results if r["status"] == "OK_APPENDED"),
        "failures": len(failures),
    }
    return summary, results


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--q0", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--originals", type=Path, default=None)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    q0 = args.q0
    if not q0.is_dir():
        print(f"q0 root missing: {q0}", file=sys.stderr)
        return 2
    originals = args.originals if args.originals is not None else q0.parent
    summary, results = run(q0, originals)
    if args.json:
        print(json.dumps({"summary": summary, "results": results}, indent=2))
    else:
        for r in results:
            if not r["status"].startswith("OK"):
                print(f"{r['status']} {r['path']} {r['detail']}".rstrip())
        print(
            "pairs {pairs} ok {ok} ok_redacted {ok_redacted} "
            "ok_appended {ok_appended} failures {failures}".format(**summary)
        )
    return 0 if summary["failures"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
