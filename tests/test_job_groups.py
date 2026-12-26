import json
from pathlib import Path
import sys
import unittest
from tempfile import TemporaryDirectory
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import daily
import job_groups
import screening


def entry(slug, job_id, text, *, provider="google", group="google", url="", official=True,
          title="Inference Engineer"):
    job = dict(title=title, source=provider, source_type="company" if official else "aggregator",
               external_id=job_id, apply_url=url)
    keys = job_groups.evidence(dict(slug=slug, company_group=group), "freehire", job, text)
    row = dict(company=slug, id=slug+job_id, title=title, url=url, evidence=keys)
    return slug, row, (slug + text).encode()


class GroupTests(unittest.TestCase):
    def test_mapping(self):
        index = {c["slug"]: c["company_group"] for c in daily.catalog()}
        for a, b in [("google","deepmind"), ("byte-dance","tik-tok"), ("microsoft","microsoft-ai")]:
            self.assertEqual(index[a], index[b])
        self.assertNotEqual(index["google"], index["microsoft"])

    def test_id_and_url_or_normalized_content(self):
        url = "https://example.org/jobs/42?lang=en"
        for a, b in [
            (entry("google", "1", "x"), entry("deepmind", ":1", "y")),
            (entry("google", "a", "x", url=url), entry("deepmind", "b", "y", url=url+"&utm_source=ref")),
            (entry("google", "3", "a  B"), entry("deepmind", "4", "A\nb", title=" Inference ENGINEER ")),
        ]:
            self.assertEqual(job_groups.share_requests({"extra":[a], "priority":[b]}), 1)
            self.assertEqual(a[1]["role_id"], b[1]["role_id"])

    def test_keep_ambiguous_jobs_separate(self):
        for a,b in [
            (entry("google","1","a"), entry("microsoft","1","a",group="microsoft")),
            (entry("google","1","a"), entry("deepmind","2","b")),
            (entry("google","1","a"), entry("deepmind","1","b",provider="other")),
            (entry("google","1","a",official=False),entry("deepmind","1","b",official=False)),
            (entry("google","1","a",url="https://site.com/careers"),
             entry("deepmind","2","b",url="https://site.com/careers")),
            (entry("google","1","a",url="https://site.com/job?id=1"),
             entry("deepmind","2","b",url="https://site.com/job?id=2")),
        ]:
            self.assertEqual(job_groups.share_requests({"small":[a,b]}), 0)
            self.assertNotEqual(a[1]["role_id"], b[1]["role_id"])

    def test_shared_result_and_cache_preserve_sources(self):
        batch = {"priority":[entry("google","1","brief")],"extra":[entry("deepmind","1","longer")]}
        job_groups.share_requests(batch)
        result = dict(answers={k:dict(choice="yes",confidence=.9) for k in ("strong","relevant")},
                      usage=dict(input_tokens=12))
        with TemporaryDirectory() as folder, patch.object(screening,"CACHE",Path(folder)), \
                patch.object(screening,"read_key",return_value="fixture"), patch.object(screening.time,"sleep"), \
                patch.object(screening,"classify",return_value=result) as api:
            for _ in range(2):
                screening.run(batch, 1, Path(folder))
            api.assert_called_once_with(b"deepmindlonger", "fixture")
            rows = json.loads((Path(folder)/"predictions.json").read_text())
            self.assertEqual([r["id"] for r in rows], ["google1","deepmind1"])
            self.assertEqual(len({r["role_id"] for r in rows}),1)
