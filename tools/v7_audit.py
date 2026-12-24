"""Local V7 annotation. Sampling uses technical signals, never model answers."""
import argparse
from collections import Counter
import json
import os
import random
import re

from blind_audit import shingles
from daily import catalog, jev, STATE
from evaluate import freeze
from feed import fingerprint, safe_url
from review import HOME, clean, read_rows, serve, split_for

TARGET = {"compute": 20, "boundary": 20, "other": 10}
BOUNDARY = re.compile(
    r"platform|infra|network|storage|orchestrat|operating system|compiler|"
    r"research|recommend|ranking|machine learning|kubernetes|distributed|\bML\b", re.I)


def candidates(companies):
    groups = jev.cohorts(companies, use_v7=True)
    bodies = {(name, row["id"]): body for group in groups.values() for name, row, body in group}
    for company in companies:
        snapshot = json.loads((STATE / (company["slug"] + ".json")).read_text())
        for job in snapshot["jobs"]:
            key = str(job.get("id") or job.get("public_slug"))
            body = bodies.get((company["name"], key))
            if not body:
                continue
            state = json.loads(body)["state"]
            title, jd = state["title"], clean(job)
            url = job.get("jobUrl") or job.get("absolute_url") or job.get("url") or job.get("apply_url")
            if not jd or not url or not safe_url(url):
                continue
            raw = job.get("descriptionPlain") or job.get("content") or job.get("description") or ""
            group = ("compute" if jev.AI_TITLE.search(title) or jev.AI_DESCRIPTION.search(jd)
                     else "boundary" if BOUNDARY.search(title) else "other")
            yield dict(id=fingerprint(company["slug"], title, raw), company=company["name"],
                       title=title.strip(), departments=state["department"], jd=jd, url=url,
                       snapshot=snapshot["fetched"], split=split_for(jd), stratum=group,
                       rubric="infra-v7", state=state)


def select(pool, prior, seed, target=TARGET):
    def title(row):
        return row["company"].casefold(), " ".join(row["title"].casefold().split())

    used = {r["id"] for r in prior}
    titles = {title(r) for r in prior}
    previous = [shingles(r["jd"]) for r in prior]
    rows = sorted(pool, key=lambda r: r["id"])
    rng = random.Random(seed)
    rng.shuffle(rows)
    selected = []
    for split in ("test", "dev"):
        for group, need in target.items():
            for row in rows:
                if row["split"] != split or row["stratum"] != group:
                    continue
                if row["id"] in used or title(row) in titles:
                    continue
                parts = shingles(row["jd"])
                if any(min(len(parts),len(p)) >= .9 * max(len(parts),len(p))
                       and len(parts & p) >= .90 * len(parts | p) for p in previous):
                    continue
                selected.append(row)
                used.add(row["id"])
                titles.add(title(row))
                previous.append(parts)
                need -= 1
                if not need:
                    break
            if need:
                raise ValueError(f"Missing {need} distinct {split} {group} samples")
    return selected


def disagreements(old, gold, predictions):
    actual = {r["id"]:r["label"] for r in gold}
    guesses = {r["id"]:r["label"] for r in predictions}
    if guesses.keys() != actual.keys() or any(r["split"] != "dev" for r in gold):
        raise ValueError("Use matched development data only")
    diff = {k for k in actual if actual[k] != guesses[k]}
    rows = [dict(r, rubric="infra-v7") for r in old if r["id"] in diff and r["split"]=="dev"]
    if len(rows) != len(diff):
        raise ValueError("Missing source jobs")
    return rows


def build(folder, calibration, seed):
    if folder.exists():
        raise FileExistsError(folder)
    if calibration:
        base = HOME/"random-v1"
        rows = disagreements(read_rows(base/"candidates.jsonl"), read_rows(base/"dev-v2/gold.jsonl"),
                             read_rows(base/"dev-v2/prompt-v7/predictions.jsonl"))
        manifest = {"source":"dev-v2 vs V7"}
    else:
        sources = [HOME/"candidates.jsonl", *sorted(HOME.glob("random-*/candidates.jsonl"))]
        prior = [r for path in sources if path.exists() for r in read_rows(path)]
        if not (HOME/"random-v1/candidates.jsonl").exists():
            raise ValueError("Original audit needed for de-duplication")
        available = [c for c in catalog() if (STATE/(c["slug"]+".json")).exists()]
        pool = list(candidates(available))
        rows = select(pool, prior, seed)
        manifest = dict(seed=seed, targets={"dev":TARGET,"test":TARGET},
                        pool=Counter(r["stratum"] for r in pool), prior=len(prior))
    manifest.update(companies=len({r["company"] for r in rows}),
                    split=Counter(r["split"] for r in rows),rubric="infra-v7")
    folder.mkdir(mode=0o700)
    (folder/"manifest.json").write_text(json.dumps(manifest,indent=2))
    (folder/"candidates.jsonl").write_text("".join(json.dumps(r,ensure_ascii=False)+"\n" for r in rows))
    print(folder,manifest)


if __name__ == "__main__":
    os.umask(0o077)
    parser = argparse.ArgumentParser()
    parser.add_argument("action",choices=("build","serve","freeze"))
    parser.add_argument("--batch",choices=("calibration-v7","random-v2"),required=True)
    parser.add_argument("--seed",type=int,default=20261226)
    parser.add_argument("--split",choices=("dev","test"))
    args = parser.parse_args()
    folder = HOME/args.batch
    calibration = args.batch=="calibration-v7"
    if args.action=="build":
        build(folder,calibration,args.seed)
    elif args.action=="serve":
        serve(folder,8773 if calibration else 8772)
    elif args.split and not (calibration and args.split=="test"):
        print(freeze(folder,args.split+"-v1",args.split))
    else:
        parser.error("Specify a valid --split")
