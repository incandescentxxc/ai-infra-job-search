import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import enrollment as e


class EnrollmentTests(unittest.TestCase):
    def test_redirect(self):
        self.assertEqual(e.board_url("https://job-boards.greenhouse.io/acme/jobs/123?a=b"),
                         ("greenhouse","acme","123"))
        for url in ["https://jobs.ashbyhq.com.evil.io/acme/1","http://jobs.ashbyhq.com/acme/2",
                    "https://jobs.ashbyhq.com/../1"]:
            self.assertIsNone(e.board_url(url))

    def test_verify_gate_dedupe_and_persist(self):
        with TemporaryDirectory() as d, patch.object(e,"REGISTRY",Path(d)/"r.json"), patch.object(e,"STATE",Path(d)):
            item=dict(slug="sample-lab",name="Sample Lab",title="Inference Engineer",
                      queries=["inference"],url="https://jobs.ashbyhq.com/sample/1")
            job=dict(id="1",jobUrl="https://jobs.ashbyhq.com/sample/1",location="New York")
            def collect(c):
                (Path(d)/(c["slug"]+".json")).write_text(json.dumps(dict(source="ashby",jobs=[job])))
                return True
            discovery={"candidates":[item,dict(item,slug="other"),dict(item,slug="t",name="T Talent")]}
            trials=e.probe([],discovery,collect)
            self.assertEqual(len(trials),1)
            self.assertFalse(e.tracked([]))
            for fit in ("adjacent","needs_review","strong_fit"):
                e.promote(trials,{("Sample Lab","1"):{}},{},lambda *args:dict(id="role",fit=fit))
                self.assertEqual(len(e.tracked([])),int(fit=="strong_fit"))
            self.assertFalse(e.tracked([dict(name="Other",slug="x",ashby="sample")]))
            self.assertFalse(e.probe(e.tracked([]),discovery,collect))

    def test_verify_exact_open_us_job(self):
        with TemporaryDirectory() as d, patch.object(e,"REGISTRY",Path(d)/"r.json"), patch.object(e,"STATE",Path(d)):
            item=dict(slug="acme",name="Acme",title="GPU",queries=[],url="https://jobs.ashbyhq.com/acme/1")
            (Path(d)/"acme.json").write_text(json.dumps(dict(source="ashby",jobs=[
                dict(id="1",jobUrl="https://jobs.ashbyhq.com/sample/1",location="London"),dict(id="2",jobUrl="https://jobs.ashbyhq.com/sample/2",location="San Francisco")])))
            self.assertFalse(e.probe([],dict(candidates=[item]),lambda c:True))
