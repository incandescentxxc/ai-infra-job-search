from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import daily
import phase2


class ExtendedWorkdayTests(unittest.TestCase):
    board = "https://redhat.wd5.myworkdayjobs.com/jobs"
    now = datetime(2026, 12, 26, tzinfo=timezone.utc)
    job = dict(posted_at="2026-10-29T00:00:00Z", last_seen_at="2026-12-20T00:00:00Z",
               source="workday", source_type="ats", external_id="redhat.wd5.myworkdayjobs.com/jobs:/job/Boston/MLE_R-1",
               description="Optimize vLLM", closed_at=None, company_slug="red-hat", public_slug="mle")

    def test_only_matching_open_and_recently_seen_ats(self):
        self.assertTrue(phase2.active_listing(self.job, self.board, self.now))
        for changes in [dict(source="other"), dict(source_type="aggregator"), dict(external_id="other"),
                        dict(closed_at="2026-12-23"), dict(last_seen_at=None), dict(description=" "),
                        dict(last_seen_at="invalid"), dict(last_seen_at="2026-12-27T00:00:00Z"),
                        dict(last_seen_at=(self.now - timedelta(days=15)).isoformat())]:
            self.assertFalse(phase2.active_listing(dict(self.job, **changes), self.board, self.now))

    def test_recent_aggregator_unchanged(self):
        row = dict(self.job, posted_at=self.now.isoformat(), source="other")
        self.assertTrue(phase2.active_listing(row, self.board, self.now))
        self.assertFalse(phase2.active_listing(dict(row, closed_at="today"), self.board, self.now))

    def test_incomplete_extended_search_retries_recent_window(self):
        redhat = next(c for c in daily.catalog() if c["slug"] == "redhat")
        pages = [{"data":[self.job], "meta":{"total":2}},
                 {"data":[], "meta":{"offset":1}}, {"data":[], "meta":{"total":0}}]
        with tempfile.TemporaryDirectory() as tmp, patch.object(phase2, "STATE", Path(tmp)), \
             patch.object(phase2, "request", side_effect=pages) as read:
            self.assertTrue(phase2.fetch(redhat))
            self.assertNotIn("posted_within_days", read.call_args_list[0].args[0])
            self.assertIn("posted_within_days=30", read.call_args_list[-1].args[0])
            self.assertEqual(json.loads((Path(tmp)/"redhat.json").read_text())["jobs"], [])
