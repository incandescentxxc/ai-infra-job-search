from pathlib import Path
import sys
import unittest
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import phase2
import screening
import source_map
import workday


class WorkdayTests(unittest.TestCase):
    board = "https://example.wd1.myworkdayjobs.com/External"
    country = dict(facetParameter="custom", descriptor="Country", values=[
        dict(id="us", descriptor="United States of America"), dict(id="ca", descriptor="Canada")])
    path = "/job/USA/Engineer_JR1-2"

    def test_facets_and_missing_country(self):
        self.assertEqual(workday.us_filter([self.country]), {"custom": ["us"]})
        locations = dict(facetParameter="locations", values=[
            dict(id="1", descriptor="US Ohio"), dict(id="2", descriptor="UK London")])
        self.assertEqual(workday.us_filter([dict(facetParameter="locationMainGroup",
                                                values=[locations])]), {"locations": ["1"]})
        with self.assertRaises(ValueError):
            workday.us_filter([])

    def test_paging_and_title_gate(self):
        get = Mock(side_effect=[
            dict(facets=[self.country]),
            dict(total=2, jobPostings=[dict(externalPath="/job/Sales_JR2", title="Sales Engineer")]),
            dict(total=0, jobPostings=[dict(externalPath=self.path, title="Software Engineer")]),
            dict(jobPostingInfo=dict(jobReqId="JR1", title="Software Engineer", location="Texas - Austin",
                    country=dict(descriptor="United States of America"), externalUrl=self.board+self.path,
                    jobDescription="<p>GPU kernel</p>", posted=True, canApply=True))])
        result = workday.collect(self.board, screening.needs_detail, get)
        self.assertEqual(get.call_args_list[2].args[1]["offset"], 1)
        self.assertEqual(result["total"], 2)
        self.assertTrue(result["complete"])
        self.assertEqual(len(result["jobs"]), 1)
        self.assertTrue(phase2.normalize(result["jobs"][0], "workday")[2])
        self.assertTrue(screening.needs_detail("Principal Research Scientist"))

    def test_reject_incomplete_index(self):
        item = dict(externalPath=self.path)
        for last in [dict(jobPostings=[]), dict(total=3, jobPostings=[item]), dict(jobPostings=[item])]:
            read = Mock(side_effect=[dict(facets=[self.country]), dict(total=2, jobPostings=[item]), last])
            with self.assertRaises(ValueError):
                workday.positions("test", read)

    def test_board_and_jd_validation(self):
        for url in ("https://example.org/Jobs", self.board+"/../other", self.board+"?board=other"):
            with self.assertRaises(ValueError):
                workday.endpoint(url)
        info = dict(jobReqId="JR1", externalUrl=self.board+self.path, posted=True, canApply=True,
                    country=dict(descriptor="Canada"))
        with self.assertRaises(ValueError):
            workday.detail(self.board, dict(externalPath=self.path), dict(jobPostingInfo=info))

    def test_workday_failure_falls_back(self):
        c = dict(slug="salesforce")
        source_map.configure(c)
        with patch("workday.collect", side_effect=ValueError("HTTP 303")), patch("phase2.STATE") as state, \
             patch("phase2.request", return_value={"data": [], "meta": {"total":0}}):
            self.assertTrue(phase2.fetch(c))
            self.assertIn('"source": "freehire"', state.__truediv__.return_value.with_suffix().write_text.call_args.args[0])
