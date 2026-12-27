import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from phase2 import normalize
from public_boards import posting, links


class PublicBoards(unittest.TestCase):
    def test_nuance_kula_links(self):
        base = "https://careers.kula.ai/nuance-labs/"
        url = base + "66625-inference-new-grad"
        markup = "".join(f'<a href="{link}"></a>' for link in
                         [url, url, base + "about", url + "/apply", url.replace("nuance-labs", "other")])
        self.assertEqual(list(links("nuance-labs", markup)), [("66625-inference-new-grad", url)])

    def test_hybrid_metadata(self):
        job = dict(id=10, location=dict(name="Hybrid"), departments=[], absolute_url="https://example.org",
                   metadata=[dict(name="Job Posting Location", value=["London, UK", "Austin, TX"])])
        self.assertEqual(normalize(job, "greenhouse")[1:3], ("Austin, TX", True))
        job["metadata"][0]["value"] = ["London, UK"]
        self.assertFalse(normalize(job, "greenhouse")[2])

    def test_conflicting_country_needs_evidence(self):
        job = dict(id="1", location="Santa Clara", jobUrl="https://example.org",
                   address=dict(postalAddress=dict(addressCountry="India")))
        self.assertFalse(normalize(job, "ashby")[2])
        job["descriptionPlain"] = "Work onsite in Santa Clara, CA."
        self.assertTrue(normalize(job, "ashby")[2])

    def test_job_links_and_country(self):
        url = "/companies/unsloth-ai/jobs/1-ml"
        markup = f'<a href="{url}"><a href="{url}"><a href="{url}/apply"><a href="https://example.org">'
        self.assertEqual(list(links("unsloth-ai", markup)), [("1-ml", "https://www.ycombinator.com"+url)])
        def parse(country):
            data = {"@type": "JobPosting", "jobLocation": [{"address": {"addressCountry": country}}],
                    "title": "ML", "description": "<p>Build ML systems.</p>"}
            return posting("1-ml", url, '<script type="application/ld+json">'+json.dumps(data)+'</script>')
        self.assertIsNone(parse("GB"))
        self.assertEqual(parse("US")["descriptionPlain"], "Build ML systems.")

    def test_mai_offices_confirm_usa_without_including_london(self):
        job = dict(id=1, company_name="Microsoft AI", location=dict(name="Multiple Locations"),
                   offices=[dict(location=x) for x in (None, "London, UK", "Redmond, WA")],
                   departments=[], absolute_url="https://example.org")
        self.assertEqual(normalize(job, "greenhouse")[1:3], ("Redmond, WA", True))
        job["offices"] = [dict(location="London, UK")]
        self.assertFalse(normalize(job, "greenhouse")[2])
