from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from v7_audit import disagreements, select


class V7AuditTests(unittest.TestCase):
    def test_balance_deduplication_and_order(self):
        def job(key, text, split="dev"):
            return dict(company="Company", title=key, jd=text, id=key, split=split, stratum="compute")
        prior = [job("old", " ".join(str(i) for i in range(200)))]
        pool = [job("duplicate", prior[0]["jd"]+" last"), job("dev","text one"),
                job("test","text two","test"), job("old","new content")]
        selected = select(pool,prior,1,{"compute":1})
        self.assertEqual(selected,select(pool[::-1],prior,1,{"compute":1}))
        self.assertEqual([r["id"] for r in selected],["test","dev"])
        with self.assertRaises(ValueError):
            select(pool,prior,1,{"compute":2})

    def test_only_dev_disagreements(self):
        rows = [dict(id="x",split="dev"),dict(id="y",split="dev")]
        gold = [dict(r,label="excluded") for r in rows]
        pred = [dict(id="x",label="adjacent"), gold[1]]
        diff = disagreements(rows,gold,pred)
        self.assertEqual([r["id"] for r in diff],["x"])
        self.assertNotIn("label",diff[0])
        gold[0]["split"]="test"
        with self.assertRaises(ValueError):
            disagreements(rows,gold,pred)
