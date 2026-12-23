from datetime import date
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from scheduled import report


class ScheduledTests(unittest.TestCase):
    def summary(self, days, manual=()):
        rows = ["| 时间 | 触发 | 开放记录 |", "|---|---|---|"]
        for trigger, values in [("schedule", days), ("workflow_dispatch", manual)]:
            for i, day in enumerate(values):
                rows.append(f"| [2026-12-{day:02}T12:17](https://github.com/a/b/actions/runs/{i}) | {trigger} | 10 |")
        return report("\n".join(rows), date(2026, 12, 23))

    def test_manual_only(self):
        self.assertIn("0/7", self.summary([], range(17, 24)))

    def test_duplicates_and_missing_day(self):
        text = self.summary([17, 18, 19, 21, 22, 23, 23], [20])
        self.assertIn("3/7", text)
        self.assertEqual(text.count("2026-12-23T"), 1)
        self.assertIn("2026-12-20 | 无定时发布记录", text)

    def test_full_week_and_manual_before_schedule(self):
        self.assertIn("7/7", self.summary(range(17, 24)))
        self.assertIn("7/7", self.summary(range(16, 23), [23]))
