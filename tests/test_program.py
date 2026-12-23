import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from daily import catalog
from phase2 import fetch, has_program


class ProgramTests(unittest.TestCase):
    def test_program_is_exact(self):
        for value in ["SpaceXSI", ["SpaceXSI", "Starlink"]]:
            self.assertTrue(has_program({"metadata": [{"name": "Program", "value": value}]}, "SpaceXSI"))
        for fields in [None, [], [{"name": "Other", "value": ["SpaceXSI"]}],
                       [{"name": "Program", "value": "SpaceXSI Other"}]]:
            self.assertFalse(has_program({"metadata": fields}, "SpaceXSI"))

    def test_missing_program_does_not_close_jobs(self):
        company = next(c for c in catalog() if c["slug"] == "xai")
        with patch("phase2.request", side_effect=[{"jobs": [{"title": "Inference"}]},
                                                 {"data": [], "meta": {"total": 0}}]), \
             patch("phase2.STATE") as state:
            self.assertTrue(fetch(company))
            self.assertIn('"source": "freehire"', (state / "xai.json").with_suffix().write_text.call_args.args[0])
