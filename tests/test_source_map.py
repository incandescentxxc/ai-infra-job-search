from pathlib import Path
import json
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import daily
import phase2
import public_boards
import source_map


class SourceMapTests(unittest.TestCase):
    def test_static_catalog_and_group_routing(self):
        with patch("enrollment.read", return_value={}):
            companies = {c["slug"]: c for c in daily.catalog()}
        self.assertEqual(set(companies), set(source_map.mappings()))
        self.assertEqual(companies["inworld-ai"]["ashby"], "inworld-ai")
        self.assertEqual(companies["vultr"]["ashby"], "Vultr")
        self.assertEqual(companies["microsoft-ai"]["greenhouse"], "microsoftcorporation")
        self.assertEqual(companies["microsoft"]["platform"], "eightfold")
        self.assertEqual(companies["microsoft"]["connector"], "freehire")
        self.assertNotIn("ashby", companies["modular"])
        self.assertNotIn("ashby", companies["anysphere"])

    def test_unknown_and_invalid_tenant(self):
        with self.assertRaises(ValueError):
            source_map.configure(dict(slug="missing"))
        bad = dict(platform="ashby", connector="ashby", url="https://example.org/test")
        with patch("source_map.mappings", return_value={"bad": bad}), self.assertRaises(ValueError):
            source_map.configure(dict(slug="bad"))

    def test_auto_enrollment(self):
        c = dict(slug="new-board", ashby="new", careers="https://jobs.ashbyhq.com/new")
        source_map.configure(c)
        self.assertEqual((c["platform"], c["connector"], c["evidence"]), ("ashby", "ashby", "registry"))

    def test_empty_board_keeps_fallback_visible(self):
        c = dict(slug="vultr")
        source_map.configure(c)
        with patch("phase2.request", side_effect=[{"jobs":[]}, {"data":[], "meta":{"total":0}}]) as get, patch("phase2.STATE"):
            self.assertTrue(phase2.fetch(c))
        self.assertTrue(get.call_args_list[0].args[0].endswith("/job-board/Vultr"))
        self.assertIn("posted_within_days=30", get.call_args_list[1].args[0])
        self.assertIn("freehire (fallback)", source_map.report([dict(c, health="unverified", source="freehire")]))

    def test_lever_us_only(self):
        self.assertIn("/velaura?", public_boards.listing("velaura-ai"))
        self.assertIn("/mythic-ai.com?", public_boards.listing("mythic-ai"))
        raw = json.dumps([dict(country="US"), dict(country="IN")])
        with patch("public_boards.page", return_value=raw), patch("public_boards.lever", side_effect=lambda j:j):
            self.assertEqual(public_boards.collect("velaura-ai"), [{"country":"US"}])
