#!/usr/bin/env python3
"""Tests for check_copy_drift.py, on a synthetic tree in a temp dir.

Run: python3 -m unittest test_check_copy_drift -v
"""

import tempfile
import unittest
from pathlib import Path

import check_copy_drift as drift

NEEDLE = b"/home/" + b"hatch"


class DriftFixture(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.originals = root / "article"
        self.q0 = self.originals / "q0-experiment"
        self.q0.mkdir(parents=True)
        # One night folder stands in for night3-night11 in fixtures.
        self.night = ["night4"]
        (self.q0 / "night4").mkdir()
        (self.q0 / "human-eval-v2" / "api").mkdir(parents=True)
        (self.originals / "human-eval-v2-app" / "api").mkdir(parents=True)
        self.write_pair("night4/night4-results.md", b"results\n", b"results\n")
        redacted_orig = b"base='" + NEEDLE + b"/workspace/x/'\n"
        redacted_copy = b"base='<home>/workspace/x/'\n"
        self.write_pair(
            "night4/night4-redteam-r3.md", redacted_copy, redacted_orig
        )
        self.write_pair(
            "human-eval-v2/items.json", b"{}\n", b"{}\n", app=True
        )
        self.write_pair(
            "human-eval-v2/README.md",
            b"app readme\n\nFolder note.\n",
            b"app readme\n",
            app=True,
        )
        for meta in ("README.md", "README.pl.md", "SHA256SUMS"):
            (self.q0 / "night4" / meta).write_text("meta\n")

    def tearDown(self):
        self.tmp.cleanup()

    def write_pair(self, rel, copy_data, orig_data, app=False):
        copy_path = self.q0 / rel
        copy_path.parent.mkdir(parents=True, exist_ok=True)
        copy_path.write_bytes(copy_data)
        if app:
            orig_path = self.originals / "human-eval-v2-app" / rel.split("/", 1)[1]
        else:
            orig_path = self.originals / Path(rel).name
        orig_path.parent.mkdir(parents=True, exist_ok=True)
        orig_path.write_bytes(orig_data)
        return copy_path, orig_path

    def run_check(self):
        return drift.run(self.q0, self.originals, night_folders=self.night)

    def statuses(self):
        _, results = self.run_check()
        return {r["path"]: r["status"] for r in results}

    def test_clean_tree_passes_with_named_exceptions(self):
        summary, _ = self.run_check()
        self.assertEqual(summary["pairs"], 4)
        self.assertEqual(summary["ok"], 2)
        self.assertEqual(summary["ok_redacted"], 1)
        self.assertEqual(summary["ok_appended"], 1)
        self.assertEqual(summary["failures"], 0)

    def test_copy_edit_is_drift(self):
        (self.q0 / "night4" / "night4-results.md").write_bytes(b"edited\n")
        self.assertEqual(
            self.statuses()["night4/night4-results.md"], "DRIFT"
        )

    def test_original_edit_is_drift(self):
        (self.originals / "night4-results.md").write_bytes(b"edited\n")
        self.assertEqual(
            self.statuses()["night4/night4-results.md"], "DRIFT"
        )

    def test_missing_original_fails(self):
        (self.originals / "night4-results.md").unlink()
        self.assertEqual(
            self.statuses()["night4/night4-results.md"], "MISSING_ORIGINAL"
        )

    def test_uncopied_original_fails(self):
        (self.originals / "night4-new-file.md").write_bytes(b"new\n")
        self.assertEqual(
            self.statuses()["night4/night4-new-file.md"], "UNCOPIED_ORIGINAL"
        )

    def test_redaction_count_change_fails(self):
        orig = self.originals / "night4-redteam-r3.md"
        orig.write_bytes(orig.read_bytes() + NEEDLE + b"/again\n")
        self.assertEqual(
            self.statuses()["night4/night4-redteam-r3.md"],
            "REDACTION_COUNT_CHANGED",
        )

    def test_home_path_in_identical_copy_fails(self):
        data = b"path " + NEEDLE + b"/x\n"
        self.write_pair("night4/night4-leak.md", data, data)
        self.assertEqual(
            self.statuses()["night4/night4-leak.md"], "HOME_PATH_IN_COPY"
        )

    def test_appended_readme_prefix_break_is_drift(self):
        (self.originals / "human-eval-v2-app" / "README.md").write_bytes(
            b"changed readme\n"
        )
        self.assertEqual(
            self.statuses()["human-eval-v2/README.md"], "DRIFT"
        )

    def test_missing_folder_fails(self):
        summary, _ = drift.run(
            self.q0, self.originals, night_folders=["night4", "night5"]
        )
        self.assertEqual(summary["failures"], 1)

    def test_main_exit_codes(self):
        argv = ["--q0", str(self.q0), "--originals", str(self.originals)]
        # Default folder list expects night3-night11, so the fixture
        # tree fails closed instead of passing on a partial tree.
        self.assertEqual(drift.main(argv), 1)
        self.assertEqual(
            drift.main(["--q0", str(self.q0 / "nope")]), 2
        )


if __name__ == "__main__":
    unittest.main()
