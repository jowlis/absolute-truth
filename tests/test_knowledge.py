import json
import unittest

from knowledge.db import KnowledgeBase
from knowledge.roadmap import Roadmap
from tests.helpers import temp_dir


def add(kb, builds_on=(), status="supported"):
    return kb.add_finding(cycle=1, task_id=None, statement="placeholder", type="verifiable",
                          confidence=0.5, refutation_condition="x", evidence="x", status=status,
                          sources=[], builds_on=list(builds_on), created_by="a",
                          reviewed_by="b", review_note="ok")


class RefutationCascadeTests(unittest.TestCase):
    def test_refuting_flags_all_dependents_transitively(self):
        kb = KnowledgeBase(temp_dir() / "k.db")
        a = add(kb)
        b = add(kb, [a])
        c = add(kb, [b])
        unrelated = add(kb)
        flagged = kb.set_status(a, "refuted", "counter-evidence", cycle=2)
        self.assertEqual(sorted(flagged), [b, c])
        self.assertTrue(kb.finding(c)["needs_review"])
        self.assertFalse(kb.finding(unrelated)["needs_review"])
        self.assertEqual(kb.finding(a)["status"], "refuted")

    def test_new_finding_on_refuted_work_is_flagged(self):
        kb = KnowledgeBase(temp_dir() / "k.db")
        a = add(kb)
        kb.set_status(a, "refuted", "x", cycle=2)
        later = add(kb, [a])
        self.assertTrue(kb.finding(later)["needs_review"])

    def test_re_review_clears_flag_and_keeps_history(self):
        kb = KnowledgeBase(temp_dir() / "k.db")
        a = add(kb)
        b = add(kb, [a])
        kb.set_status(a, "refuted", "x", cycle=2)
        kb.set_status(b, "contested", "re-examined", cycle=3)
        self.assertFalse(kb.finding(b)["needs_review"])
        events = [e["event"] for e in kb.events(b)]
        self.assertEqual(events, ["created as supported", "flagged for review",
                                  "status supported -> contested"])


class SupersededTests(unittest.TestCase):
    def test_superseded_needs_a_replacement_and_flags_dependents(self):
        kb = KnowledgeBase(temp_dir() / "k.db")
        old = add(kb)
        dependent = add(kb, [old])
        better = add(kb)
        with self.assertRaises(ValueError):
            kb.set_status(old, "superseded", "more precise version exists", cycle=2)
        flagged = kb.set_status(old, "superseded", "more precise", cycle=2, superseded_by=better)
        self.assertEqual(flagged, [dependent])
        self.assertEqual(kb.finding(old)["superseded_by"], better)
        self.assertIn("replaced by", kb.events(old)[-1]["event"])
        self.assertTrue(kb.finding(add(kb, [old]))["needs_review"])   # building on it later

    def test_old_knowledge_base_is_upgraded_without_losing_data(self):
        import sqlite3
        from knowledge.db import SCHEMA
        path = temp_dir() / "old.db"
        old_schema = SCHEMA.replace(", 'superseded'", "").replace("    superseded_by TEXT,\n", "")
        conn = sqlite3.connect(path)
        conn.executescript(old_schema)
        conn.execute("INSERT INTO findings (id, cycle, statement, type, confidence, status,"
                     " created_by, created_at, updated_at) VALUES"
                     " ('F0001', 1, 'old finding', 'verifiable', 0.9, 'supported', 'a', 't', 't')")
        conn.commit()
        conn.close()

        kb = KnowledgeBase(path)
        self.assertEqual(kb.finding("F0001")["statement"], "old finding")
        better = add(kb)
        kb.set_status("F0001", "superseded", "x", cycle=2, superseded_by=better)
        self.assertEqual(kb.finding("F0001")["status"], "superseded")
        KnowledgeBase(path)                                    # upgrading twice is harmless


class RoadmapTests(unittest.TestCase):
    def test_ops_keys_versions_and_validation(self):
        d = temp_dir()
        rm = Roadmap(d)
        result = rm.apply([
            {"op": "add", "kind": "milestone", "parent": "ROOT", "key": "m", "title": "t",
             "goal": "g", "why": "w"},
            {"op": "add", "kind": "task", "parent": "m", "key": "t", "title": "t", "goal": "g",
             "why": "w"},
            {"op": "add", "kind": "task", "parent": "t", "title": "t", "goal": "g", "why": "w"},
            {"op": "set_status", "id": "t", "status": "active"},           # no reason
            {"op": "set_status", "id": "t", "status": "active", "reason": "start"},
            {"op": "bogus"},
        ], cycle=1, author="X")
        self.assertEqual(result["keys"], {"m": "M1", "t": "T1"})
        self.assertEqual(len(result["changes"]), 3)
        self.assertEqual(len(result["errors"]), 3)
        self.assertEqual(rm.node("T1")["status"], "active")

        self.assertFalse((d / "roadmap.json").exists())   # nothing saved before commit
        rm.commit(1)
        rm.apply([{"op": "set_status", "id": "T1", "status": "done", "reason": "finished"}], 2, "Y")
        rm.commit(2)
        rm.commit(3)                                        # nothing pending: no new version
        versions = sorted((d / "roadmap_versions").glob("v*.json"))
        self.assertEqual([v.stem for v in versions], ["v0001", "v0002"])
        v2 = json.loads(versions[1].read_text(encoding="utf-8"))
        self.assertEqual(v2["changes_in_this_version"]["changes"], ["Y: T1 active -> done: finished"])
        self.assertIn("✓ **[T1]", (d / "roadmap.md").read_text(encoding="utf-8"))
        self.assertEqual(Roadmap(d).node("T1")["status"], "done")   # reloads from disk


if __name__ == "__main__":
    unittest.main()


class FindingsSummaryTests(unittest.TestCase):
    def findings(self, flagged, other):
        make = lambda i, review: {"id": f"F{i:04d}", "status": "supported", "type": "conceptual",
                                  "confidence": 0.5, "needs_review": review,
                                  "statement": "placeholder statement " + "x" * 80,
                                  "builds_on": [], "refutation_condition": "placeholder"}
        return ([make(i, True) for i in range(flagged)]
                + [make(flagged + i, False) for i in range(other)])

    def test_flagged_findings_are_always_shown_to_the_truth_team(self):
        from loop.prompts import findings_summary
        text = findings_summary(self.findings(50, 50), 2000)
        self.assertEqual(text.count("NEEDS REVIEW"), 50)            # past the limit, as before

    def test_limit_holds_for_flagged_findings_when_asked(self):
        # Dec 2026: 68 flagged findings made the resource prompt 80,000 characters.
        from loop.prompts import findings_summary
        text = findings_summary(self.findings(50, 50), 2000, limit_flagged=True)
        self.assertLessEqual(len(text), 2000 + 100)                 # + the note line
        self.assertIn("F0099", text)                                # newest other finding
        self.assertIn("F0049", text)                                # newest flagged finding
        self.assertIn("of them flagged NEEDS REVIEW", text.splitlines()[0])

    def test_short_lists_are_shown_in_full(self):
        from loop.prompts import findings_summary
        text = findings_summary(self.findings(2, 2), 10000, limit_flagged=True)
        self.assertEqual(len(text.splitlines()), 4)
