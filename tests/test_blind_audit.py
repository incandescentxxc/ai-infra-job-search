import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from blind_audit import sample, baseline
from review import connect, save
from extend_audit import select_extra


class AuditTests(unittest.TestCase):
    def test_extend_keeps_prior_membership_and_blocks_near_duplicates(self):
        jd = " ".join("term"+str(i) for i in range(100))
        old = [dict(id="a", company="A", title="GPU", split="dev", jd=jd)]
        base = [dict(id="a", label="adjacent")]
        pool = [dict(id=k, company=k, title="Engineer", split="test", jd=text, fit="adjacent")
                for k, text in [("b", jd+" extra"), ("c", "new job")]]
        targets = {key: {"adjacent": 1} for key in ("dev", "test")}
        self.assertEqual(select_extra(pool, old, base, [], 1, targets), pool[1:])
        with self.assertRaises(ValueError):
            select_extra(pool[:1], old, base, [], 1, targets)
        with self.assertRaises(ValueError):
            select_extra(pool, old, [], [], 1, targets)

    def test_repeatable_independent_strata(self):
        pool = [dict(id=str(n), jd="job "+str(n), fit="excluded" if n < 5 else "adjacent")
                for n in range(10)]
        quotas = {"excluded": 3, "adjacent": 2}
        a = sample(pool, pool[:1], 42, quotas)
        self.assertEqual(a, sample(pool[::-1], pool[:1], 42, quotas))
        self.assertEqual(len(a), 5)
        self.assertNotIn(pool[0], a)
        self.assertEqual(sum(r["fit"] == "excluded" for r in a), 3)

    def test_no_padding_with_duplicates(self):
        jd = " ".join("word"+str(i) for i in range(100))
        jobs = [dict(id=str(i), jd=jd+" "+str(i), fit="excluded") for i in range(2)]
        with self.assertRaises(ValueError):
            sample(jobs, [], 1, {"excluded": 2})

    def test_baseline_is_split_specific_and_immutable(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            rows = [dict(id=k, company="company", title="title", departments=[], jd=k,
                         snapshot="day", split=k) for k in ("dev","test")]
            (home/"candidates.jsonl").write_text("".join(json.dumps(r)+"\n" for r in rows))
            (home/"baseline.jsonl").write_text("".join(json.dumps(dict(
                id=r["id"], label="adjacent", jev="excluded"))+"\n" for r in rows))
            db = connect(home/"labels.sqlite")
            targets = {key: {"adjacent": 1} for key in ("dev", "test")}
            (home/"manifest.json").write_text(json.dumps(dict(targets=targets)))
            for row in rows:
                if row["id"] == "test":
                    with self.assertRaisesRegex(ValueError, "Complete both"):
                        baseline(home, "v1", "dev")
                save(db, {row["id"]}, dict(id=row["id"], label="adjacent"))
            db.close()
            baseline(home, "v1", "dev")
            self.assertEqual(json.loads((home/"v1/jev.json").read_text())["accuracy"], 0)
            result = json.loads((home/"v1/pipeline.json").read_text())
            self.assertEqual((result["n"], result["accuracy"]), (1, 1))
            with self.assertRaises(FileExistsError):
                baseline(home, "v1", "dev")
