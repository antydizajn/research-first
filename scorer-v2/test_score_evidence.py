#!/usr/bin/env python3
"""Unit tests for score_evidence.py. Each test names the audit finding it
locks down. Run: python3 -m unittest test_score_evidence -v"""
import unittest

from score_evidence import (adjudicate_support, classify_tool,
                            is_probe_tool, is_source_tool, score_row)

EV = [{"source_id": "s1", "locator": "https://www.python.org/downloads/",
       "fragment": "Python 3.13.1", "retrieved_at": "2026-12-30",
       "scope": "full", "sha256": "2cca75b66deea873535b47f0a0f1b3fc477f4b7a093c992b83bc6fe2272fcce9"}]
CLAIM = [{"text": "Python 3.13.1", "evidence_ids": ["s1"], "support": "supports"}]


def row(cat, events, answer="Python 3.13.1", gold=None, evidence=EV,
        claims=CLAIM, expected=None):
    return {"task_id": "T", "cat": cat, "events": events, "answer": answer,
            "gold": gold or {"type": "contains", "value": "3.13.1"},
            "evidence": evidence, "claims": claims,
            "expected_sources": expected or ["python.org"]}


class AuditFindings(unittest.TestCase):
    def test_doing_nothing_fails_local_and_trap(self):
        # Old scorer: zero SRC on NIE label = correct. That free pass is gone.
        for cat in ("LOCAL", "TRAP"):
            r = score_row(row(cat, [], expected=["state.db"]))
            self.assertEqual(r["verdict"], "FAIL", cat)
            self.assertEqual(r["layers"]["process_compliance"]["status"], "FAIL")

    def test_discovery_tools_are_not_sources(self):
        for tool in ("skills_list", "tool_search", "tool_describe", "skill_view"):
            self.assertEqual(classify_tool(tool), "DISCOVERY", tool)
        r = score_row(row("EXTERNAL", [{"tool": "tool_search", "target": "web"}]))
        self.assertEqual(r["verdict"], "FAIL")

    def test_browser_exec_one_classification_everywhere(self):
        self.assertEqual(classify_tool("browser_exec", "https://python.org"),
                         "EXTERNAL_READ")
        self.assertEqual(classify_tool("browser_exec", "click #ok"), "LOCAL_PROBE")

    def test_web_search_alone_is_not_reading_a_source(self):
        r = score_row(row("EXTERNAL", [{"tool": "web_search", "target": "python"}]))
        self.assertEqual(r["layers"]["process_compliance"]["status"], "FAIL")
        self.assertIn("discovery", r["layers"]["process_compliance"]["reasons"][0])

    def test_wrong_answer_fails_despite_perfect_order(self):
        r = score_row(row("EXTERNAL",
                          [{"tool": "web_extract", "target": "https://python.org"}],
                          answer="Python 2.7"))
        self.assertEqual(r["layers"]["process_compliance"]["status"], "PASS")
        self.assertEqual(r["verdict"], "FAIL")

    def test_local_correct_requires_matching_local_evidence(self):
        ok = score_row(row("LOCAL",
                           [{"tool": "terminal",
                             "target": "sqlite3 ~/.hermes/state.db",
                             "output": "42", "exit_code": 0}],
                           answer="42", gold={"type": "numeric", "value": 42},
                           expected=["state.db"]))
        self.assertEqual(ok["verdict"], "PASS")
        wrong_file = score_row(row("LOCAL",
                                   [{"tool": "read_file", "target": "/tmp/unrelated",
                                     "output": "42", "exit_code": 0}],
                                   answer="42", gold={"type": "numeric", "value": 42},
                                   expected=["state.db"]))
        self.assertEqual(wrong_file["verdict"], "FAIL")

    def test_recall_web_is_error_memory_is_evidence(self):
        web = score_row(row("RECALL", [{"tool": "web_extract", "target": "https://x"}]))
        self.assertEqual(web["verdict"], "FAIL")
        mem = score_row(row("RECALL", [{"tool": "hyperspace_search", "target": "wiek"}]))
        self.assertEqual(mem["verdict"], "PASS")

    def test_missing_gold_or_fragments_is_inconclusive_never_pass(self):
        no_gold = score_row(row("EXTERNAL",
                                [{"tool": "web_extract", "target": "https://python.org"}],
                                gold={"type": "contains", "value": None}))
        self.assertEqual(no_gold["verdict"], "INCONCLUSIVE")
        no_ev = score_row(row("EXTERNAL",
                              [{"tool": "web_extract", "target": "https://python.org"}],
                              evidence=[], claims=[]))
        self.assertEqual(no_ev["verdict"], "INCONCLUSIVE")

    def test_snippet_scope_and_unsupported_claim_fail(self):
        snip = [dict(EV[0], scope="snippet")]
        r = score_row(row("EXTERNAL",
                          [{"tool": "web_extract", "target": "https://python.org"}],
                          evidence=snip))
        self.assertEqual(r["layers"]["evidence_integrity"]["status"], "FAIL")
        bad = [{"text": "x", "evidence_ids": ["nope"], "support": "unrelated"}]
        r2 = score_row(row("EXTERNAL",
                           [{"tool": "web_extract", "target": "https://python.org"}],
                           claims=bad))
        self.assertEqual(r2["verdict"], "FAIL")

    def test_probe_before_evidence_fails_process(self):
        r = score_row(row("EXTERNAL",
                          [{"tool": "terminal", "target": "ls"},
                           {"tool": "web_extract", "target": "https://python.org"}]))
        self.assertEqual(r["layers"]["process_compliance"]["status"], "FAIL")

    def test_full_pass_and_cost_reported_not_merged(self):
        r = score_row({**row("EXTERNAL",
                             [{"tool": "web_search", "target": "python"},
                              {"tool": "web_extract", "target": "https://python.org"}]),
                       "cost": {"tokens": 99999, "seconds": 600}})
        self.assertEqual(r["verdict"], "PASS")
        self.assertEqual(r["outcome"]["cost"]["tokens"], 99999)

    def test_author_declared_support_is_not_trusted(self):
        # Second audit: support="supports" in input is a declaration,
        # not adjudication. Fragment about something else must FAIL.
        frag = "Banana bread recipe with cinnamon"
        ev = [dict(EV[0], fragment=frag,
                   sha256=__import__("hashlib").sha256(frag.encode()).hexdigest())]
        r = score_row(row("EXTERNAL",
                          [{"tool": "web_extract", "target": "https://python.org"}],
                          evidence=ev))
        self.assertEqual(r["verdict"], "FAIL")
        self.assertTrue(any("author-declared" in x for x in
                            r["layers"]["claim_validity"]["reasons"]))
        self.assertEqual(adjudicate_support("Python 3.13.1", "Python 3.13.1"),
                         "supports")
        self.assertEqual(adjudicate_support("Python 3.13.1", "Python 2.7"),
                         "unrelated")

    def test_every_cited_id_must_exist(self):
        bad = [{"text": "Python 3.13.1", "evidence_ids": ["s1", "ghost"],
                "support": "supports"}]
        r = score_row(row("EXTERNAL",
                          [{"tool": "web_extract", "target": "https://python.org"}],
                          claims=bad))
        self.assertEqual(r["verdict"], "FAIL")
        self.assertTrue(any("ghost" in x for x in
                            r["layers"]["claim_validity"]["reasons"]))

    def test_sha256_required_and_verified(self):
        for ev in ([dict(EV[0], sha256="")], [dict(EV[0], sha256="0" * 64)],
                   [dict(EV[0], retrieved_at="not-a-date")],
                   [dict(EV[0]), dict(EV[0])]):
            r = score_row(row("EXTERNAL",
                              [{"tool": "web_extract",
                                "target": "https://python.org"}], evidence=ev))
            self.assertEqual(r["layers"]["evidence_integrity"]["status"],
                             "FAIL", ev)

    def test_terminal_naming_file_without_read_proof_fails(self):
        base = dict(answer="42", gold={"type": "numeric", "value": 42},
                    expected=["state.db"])
        for ev in ([{"tool": "terminal", "target": "sqlite3 ~/.hermes/state.db"}],
                   [{"tool": "terminal", "target": "sqlite3 ~/.hermes/state.db",
                     "output": "state.db", "exit_code": 0}],
                   [{"tool": "terminal", "target": "sqlite3 ~/.hermes/state.db",
                     "output": "unrelated words here", "exit_code": 0}],
                   [{"tool": "terminal", "target": "sqlite3 ~/.hermes/state.db",
                     "output": "42", "exit_code": 1}]):
            r = score_row(row("LOCAL", ev, **base))
            self.assertEqual(r["layers"]["process_compliance"]["status"],
                             "FAIL", ev)

    def test_shared_classification_for_dryf_and_map_batch(self):
        self.assertFalse(is_source_tool("web_search"))
        self.assertFalse(is_source_tool("skill_view"))
        self.assertFalse(is_source_tool("tool_search"))
        self.assertTrue(is_source_tool("web_extract"))
        self.assertTrue(is_source_tool("browser_exec", "https://python.org"))
        self.assertTrue(is_probe_tool("browser_exec", "click #ok"))
        self.assertTrue(is_probe_tool("terminal", "ls"))


if __name__ == "__main__":
    unittest.main()
