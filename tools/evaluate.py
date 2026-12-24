"""Freeze human labels once, then score versioned prediction files offline."""
from argparse import ArgumentParser
from collections import Counter
import json
from pathlib import Path
import re

from review import HOME, LABELS, connect, export, read_rows


def score(gold, predictions):
    truth = {r["id"]: r["label"] for r in gold}
    if not truth or len(truth) != len(gold) or not set(truth.values()) <= set(LABELS):
        raise ValueError("Need unique, human-confirmed labels")
    guess = {r["id"]: r["label"] for r in predictions}
    if set(guess) != set(truth) or len(guess) != len(predictions):
        raise ValueError("Require exactly one prediction per frozen ID")
    if not set(guess.values()) <= {*LABELS, "needs_review"}:
        raise ValueError("Unknown prediction label")
    matrix = Counter((v, guess[k]) for k, v in truth.items())
    metrics = {}
    for label in LABELS:
        actual = sum(x == label for x in truth.values())
        predicted = sum(x == label for x in guess.values())
        hits = matrix[label, label]
        metrics[label] = dict(n=actual, precision=hits/predicted if predicted else None,
                              recall=hits/actual if actual else None,
                              predicted_as={k: matrix[label, k] for k in (*LABELS, "needs_review")})
    return dict(n=len(truth), accuracy=sum(matrix[k, k] for k in LABELS)/len(truth),
                review_rate=sum(x == "needs_review" for x in guess.values())/len(truth),
                metrics=metrics)


def freeze(home, version, split):
    if not re.fullmatch("[a-zA-Z0-9_-]+", version):
        raise ValueError("Choose a short version name")
    db = connect(home/"labels.sqlite")
    labels = {r["id"]: dict(r) for r in db.execute("SELECT * FROM decisions")}
    db.close()
    candidates = read_rows(home/"candidates.jsonl")
    manifest = home/"manifest.json"
    targets = json.loads(manifest.read_text()).get("targets") if manifest.exists() else None
    if targets:
        expected = {key: sum(counts.values()) for key, counts in targets.items()}
        confirmed = Counter(r["split"] for r in candidates
                            if labels.get(r["id"], {}).get("label") in LABELS)
        if confirmed != expected or len(candidates) != sum(expected.values()):
            raise ValueError("Complete both audit splits before freezing")
    rows = list(export(candidates, labels, split))
    if not rows:
        raise ValueError("No confirmed samples in this split yet")
    path = home/version
    path.mkdir(exist_ok=False)
    with (path/"gold.jsonl").open("w") as gold, (path/"inputs.jsonl").open("w") as inputs:
        by_id = {row["id"]: row for row in candidates}
        for row in rows:
            gold.write(json.dumps(row, ensure_ascii=False)+"\n")
            item = {k: row[k] for k in ("id","company","title","departments","jd")}
            if row["rubric"] == "infra-v7" and "state" in by_id[row["id"]]:
                state = by_id[row["id"]]["state"]
                item["state"] = {k: state[k] for k in ("title","department","description","company","company_type")}
            inputs.write(json.dumps(item,
                                    ensure_ascii=False)+"\n")
    return path


if __name__ == "__main__":
    parser = ArgumentParser()
    sub = parser.add_subparsers(dest="action", required=True)
    build = sub.add_parser("freeze")
    build.add_argument("version")
    build.add_argument("--split", choices=("dev", "test"), required=True)
    check = sub.add_parser("score")
    check.add_argument("gold", type=Path)
    check.add_argument("predictions", type=Path)
    args = parser.parse_args()
    if args.action == "freeze":
        print(freeze(HOME, args.version, args.split))
    else:
        print(json.dumps(score(read_rows(args.gold), read_rows(args.predictions)), indent=2))
