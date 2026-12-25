from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from feed import ko_fi_handle, attributes, fingerprint, reconcile, safe_url


class FeedTests(unittest.TestCase):
    def test_funding_is_optional_and_only_accepts_one_handle(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "FUNDING.yml"
            self.assertIsNone(ko_fi_handle(path))
            for value in ["", "# ko_fi: test", "ko_fi: https://example.org",
                          "ko_fi: ../other", "ko_fi: test\nko_fi: other"]:
                path.write_text(value)
                self.assertIsNone(ko_fi_handle(path))
            path.write_text("ko_fi: test_account1\n")
            self.assertEqual(ko_fi_handle(path), "test_account1")

    def test_lifecycle(self):
        record = {"id": "a"}
        first = reconcile([], [record], "day1", True, {"a"})
        self.assertEqual(reconcile(first, [record], "day1", True, {"a"}), first)
        changed = reconcile(first, [dict(record, title="changed")], "day2", True, {"a"})
        self.assertEqual(changed[0]["firstSeen"], "day1")
        self.assertEqual(changed[0]["title"], "changed")
        partial = reconcile(changed, [], "day3", False, set())
        self.assertEqual(partial[0]["status"], "unverified")
        self.assertEqual(partial[0]["lastSeen"], "day2")
        closed = reconcile(partial, [], "day4", True, set())
        self.assertEqual(closed[0]["status"], "closed")
        reopened = reconcile(closed, [record], "day5", True, {"a"})
        self.assertEqual(reopened[0]["firstSeen"], "day5")

    def test_duplicate_identity_and_levels(self):
        self.assertNotEqual(fingerprint("c","t","JD"), fingerprint("c","t","new"))
        self.assertEqual(attributes("Member of Technical Staff"), ("Unknown","IC"))
        self.assertEqual(attributes("Senior Staff Engineer"), ("Senior Staff","IC"))
        self.assertEqual(attributes("Engineering Manager"), ("Unknown","Management"))
        self.assertIsNone(safe_url("javascript:alert(1)"))

    def test_public_cache(self):
        from model_cache import compact
        item = {"answer": {"choice": "adjacent", "reason": "test", "verified": True,
                           "evidence": "JD content"}, "private": 1}
        filtered = compact("luna", item)
        self.assertNotIn("evidence", filtered["answer"])
        self.assertNotIn("private", filtered)
        self.assertEqual(compact("luna", filtered), filtered)
