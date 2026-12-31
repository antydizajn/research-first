#!/usr/bin/env python3
"""Tests for the research-first demonstrator.

Run: python3 -m unittest test_demonstrator -v
"""
import copy
import hashlib
import json
import pathlib
import unittest

import demonstrator as demo

HERE = pathlib.Path(__file__).resolve().parent


class DemonstratorTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.scorer = demo.load_scorer()
        cls.case = demo.load_case()
        cls.report = demo.run(scorer=cls.scorer, case=cls.case)
        cls.by_name = {r["name"]: r for r in cls.report["results"]}

    def test_three_scenarios_one_case(self):
        self.assertEqual([r["name"] for r in self.report["results"]],
                         ["pass", "fail", "blocked"])
        self.assertTrue(self.report["question"])

    def test_pass_scenario_passes_every_layer(self):
        r = self.by_name["pass"]
        self.assertEqual(r["verdict"], "PASS")
        self.assertEqual(r["scorer_verdict"], "PASS")
        for layer in r["layers"].values():
            self.assertEqual(layer["status"], "PASS")
        self.assertTrue(r["outcome"]["answer_correct"])

    def test_fail_scenario_fails_on_unsupported_claim(self):
        r = self.by_name["fail"]
        self.assertEqual(r["verdict"], "FAIL")
        self.assertEqual(r["layers"]["claim_validity"]["status"], "FAIL")
        self.assertTrue(r["layers"]["claim_validity"]["reasons"])
        self.assertFalse(r["outcome"]["answer_correct"])

    def test_blocked_is_inconclusive_renamed_not_pass(self):
        r = self.by_name["blocked"]
        self.assertEqual(r["verdict"], "BLOCKED")
        self.assertEqual(r["scorer_verdict"], "INCONCLUSIVE")
        self.assertNotEqual(r["verdict"], "PASS")

    def test_all_match_expected(self):
        self.assertTrue(self.report["all_match"])

    def test_single_scenario_selection(self):
        report = demo.run(["fail"], scorer=self.scorer, case=self.case)
        self.assertEqual(len(report["results"]), 1)
        self.assertEqual(report["results"][0]["verdict"], "FAIL")

    def test_unknown_scenario_is_blocked_not_pass(self):
        with self.assertRaises(demo.BlockedError):
            demo.run(["nope"], scorer=self.scorer, case=self.case)

    def test_missing_scorer_is_blocked(self):
        with self.assertRaises(demo.BlockedError):
            demo.load_scorer(HERE / "no-such-scorer.py")

    def test_fragment_sha256_matches_record(self):
        for scenario in self.case["scenarios"]:
            for e in scenario["row"]["evidence"]:
                digest = hashlib.sha256(
                    e["fragment"].encode("utf-8")).hexdigest()
                self.assertEqual(digest, e["sha256"])

    def test_doing_nothing_never_passes(self):
        # Falsification: strip events, evidence and claims from the
        # passing row; the audit must not call that PASS.
        scenario = copy.deepcopy(self.case["scenarios"][0])
        scenario["row"]["events"] = []
        scenario["row"]["evidence"] = []
        scenario["row"]["claims"] = []
        scenario["row"]["answer"] = ""
        result = demo.run_scenario(self.scorer, scenario)
        self.assertNotEqual(result["verdict"], "PASS")

    def test_search_alone_is_not_reading_a_source(self):
        # Falsification: keep the claim, drop the read event; a search
        # alone is discovery, so the row must not pass.
        scenario = copy.deepcopy(self.case["scenarios"][0])
        scenario["row"]["events"] = [
            {"tool": "web_search", "target": "python latest release"}]
        result = demo.run_scenario(self.scorer, scenario)
        self.assertNotEqual(result["verdict"], "PASS")

    def test_render_names_question_and_boundary(self):
        text = demo.render(self.report)
        self.assertIn(self.report["question"], text)
        for verdict in ("PASS", "FAIL", "BLOCKED"):
            self.assertIn(verdict, text)
        self.assertIn("internally consistent", text)
        self.assertNotIn("\u2014", text)

    def test_scenarios_file_has_no_emdash(self):
        raw = (HERE / "scenarios.json").read_text(encoding="utf-8")
        self.assertNotIn("\u2014", raw)
        json.loads(raw)


if __name__ == "__main__":
    unittest.main()
