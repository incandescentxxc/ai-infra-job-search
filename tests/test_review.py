import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from evaluate import freeze, score
from review import clean, connect, read_rows, save, split_for


class ReviewTests(unittest.TestCase):
    def test_normalize(self):
        self.assertEqual(clean({"content": "&lt;p&gt;GPU &amp;amp; ML&lt;/p&gt;"}), "GPU & ML")
        self.assertEqual(split_for("Build GPU kernels"), split_for("build  GPU\nkernels"))

    def test_only_human_gold(self):
        with TemporaryDirectory() as d:
            home = Path(d)
            rows = [dict(id=str(i), company="test", title="Engineer", jd="original "+str(i),
                         departments=[], snapshot="day1", split="dev" if i == 3 else "test",
                         jev="excluded", luna="adjacent") for i in range(4)]
            (home/"candidates.jsonl").write_text("".join(json.dumps(r)+"\n" for r in rows))
            db = connect(home/"labels.sqlite")
            ids = {r["id"] for r in rows}
            with self.assertRaises(ValueError):
                freeze(home, "v1", "test")
            for key, label in [("0","strong_fit"),("1","unsure"),("3","excluded")]:
                save(db,ids,dict(id=key,label=label))
            path = freeze(home,"v1","test")
            save(db,ids,dict(id="0",label=""))
            self.assertEqual([r["label"] for r in read_rows(path/"gold.jsonl")],["strong_fit"])
            self.assertFalse({"label","note","jev","luna"} & read_rows(path/"inputs.jsonl")[0].keys())
            with self.assertRaises(FileExistsError):
                freeze(home,"v1","dev")
            with self.assertRaises(ValueError):
                save(db,ids,dict(id="bad",label="excluded"))
            db.close()

    def test_score_requires_complete_inputs_and_counts_abstentions(self):
        truth = [{"id":"a","label":"strong_fit"},{"id":"b","label":"excluded"}]
        pred = [truth[1],{"id":"a","label":"needs_review"}]
        r = score(truth,pred)
        self.assertEqual(r["accuracy"],0.5)
        self.assertEqual(r["review_rate"],0.5)
        self.assertEqual(r["metrics"]["strong_fit"]["recall"],0)
        self.assertIsNone(r["metrics"]["strong_fit"]["precision"])
        for invalid in [pred[:1],pred+pred,pred+[{"id":"c","label":"adjacent"}]]:
            with self.assertRaises(ValueError):
                score(truth,invalid)
