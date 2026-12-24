import json
from pathlib import Path
import sys
import unittest
from tempfile import TemporaryDirectory
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import daily
import enrollment
import jev_experiment as jev
from model_cache import compact
import v7


class V7Tests(unittest.TestCase):
    def test_dual_cache_and_conflict(self):
        with TemporaryDirectory() as d, patch.object(jev, "CACHE", Path(d)), patch.object(jev, "read_key", return_value="test"):
            group = []
            results = []
            for n, pair in enumerate([("yes","yes"),("no","yes"),("no","no"),("yes","no")]):
                state = dict(title=str(n), department=[], description="body")
                body = v7.payload(dict(name="Example"),state)
                group.append(("Example", dict(id=str(n),title=str(n),url="url"),body))
                results.append(dict(answers={k:dict(choice=v,confidence=0.4) for k,v in
                                             zip(("strong","relevant"),pair)},usage=dict(input_tokens=5)))
            with patch.object(jev, "classify", side_effect=results) as model, patch.object(jev.time, "sleep"):
                jev.run({"priority":group},4,Path(d))
                jev.run({"priority":group},4,Path(d))
                self.assertEqual(model.call_count,4)
            rows = json.loads((Path(d)/"predictions.json").read_text())
            self.assertCountEqual([r["answer"]["choice"] for r in rows],
                                  ["strong_fit","adjacent","excluded","needs_review"])
            self.assertEqual(sum(bool(r["review_flags"]) for r in rows),1)
            self.assertEqual(compact("jev",dict(results[0],private="raw")),results[0])
            with self.assertRaises(ValueError):
                v7.decision(dict(strong={"choice":"maybe"},relevant={"choice":"no"}))

    def test_types_and_cache_identity(self):
        text = "Acme builds a GPU cloud for developers."
        ai = v7.assess("acme","Acme",[dict(description=text)])
        self.assertEqual(ai,"ai_infrastructure")
        self.assertEqual(v7.assess("acme","Acme",[dict(description="Our role builds a GPU cloud.")]),"unknown")
        self.assertEqual(v7.assess("acme","Acme",[],ai),ai)
        self.assertEqual(v7.assess("aws","AWS",[dict(description="AWS builds a GPU cloud.")]),"general_technology")
        self.assertNotEqual(v7.payload(dict(name="Acme",company_type=ai),{}),
                            v7.payload(dict(name="Acme"),{}))

    def test_discovery_does_not_publish_text(self):
        item=dict(company="Sample Co",company_slug="sample-co",countries=["us"],title="Eng",
                  url="https://jobs.ashbyhq.com/sample/1",description="Sample Co is a GPU cloud provider.")
        with patch.object(daily,"request",return_value=dict(data=[item],meta=dict(total=1))):
            result=daily.discover([])
        self.assertEqual(result["candidates"][0]["company_type"],"ai_infrastructure")
        self.assertNotIn(item["description"],json.dumps(result))
        with TemporaryDirectory() as d, patch.object(enrollment,"REGISTRY",Path(d)/"reg.json"), patch.object(enrollment,"resolve",return_value=None):
            enrollment.probe([],result,lambda c: False)
            self.assertEqual(enrollment.read()["sample-co"]["company_type"],"ai_infrastructure")
