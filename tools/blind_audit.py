"""Offline, reproducible stratified audit. No changes to daily inputs or hard cases."""
import argparse
from collections import Counter
from hashlib import sha256
import json
import os
from pathlib import Path
import random
import re
import tempfile

from daily import catalog, DAILY, STATE
import jev_experiment as jev
import luna_review as luna
from feed import record
from review import HOME, clean, read_rows, serve, split_for
from evaluate import freeze, score

QUOTAS = {"strong_fit": 30, "adjacent": 15, "excluded": 15}


def shingles(text):
    words = re.findall(r"\w+", text.casefold())
    return set(zip(*(words[i:] for i in range(5)))) or {tuple(words)}


def sample(pool, known, seed, quotas=QUOTAS, *, prior_rows=()):
    rng = random.Random(seed)
    blocked = {r["id"] for r in known}
    prior = {" ".join(r["jd"].casefold().split()) for r in known}
    groups = {label: [] for label in quotas}
    for row in sorted(pool, key=lambda x: x["id"]):
        if row["id"] in blocked or " ".join(row["jd"].casefold().split()) in prior:
            continue
        groups[row["fit"]].append(row)
    selected, signatures = [], [shingles(r["jd"]) for r in prior_rows]
    titles = {(r["company"], r["title"].strip().casefold()) for r in prior_rows}
    for label, rows in groups.items():
        rng.shuffle(rows)
        needed = quotas[label]
        for row in rows:
            title = (row.get("company"), row.get("title", "").strip().casefold())
            if prior_rows and title in titles:
                continue
            parts = shingles(row["jd"])
            if any(len(parts & prev) >= 0.90 * len(parts | prev) for prev in signatures):
                continue
            titles.add(title)
            signatures.append(parts)
            selected.append(row)
            needed -= 1
            if not needed:
                break
        if needed:
            raise ValueError(f"Insufficient distinct {label} jobs")
    rng.shuffle(selected)
    return selected


def replay(cache, stats):
    companies = [c for c in catalog() if (STATE/(c["slug"]+".json")).exists()]
    groups = jev.cohorts(companies)
    stats["companies"] = len(companies)
    predictions = {}
    for batch in groups.values():
        for name, row, body in batch:
            stats["coarse"] += 1
            item = cache["jev"].get(sha256(body).hexdigest())
            if item is None:
                stats["missing_jev"] += 1
                continue
            answer = item["answers"]["fit"]
            flags = jev.review_flags(json.loads(body)["state"], answer)
            predictions[name, row["id"]] = dict(company=name, id=row["id"], answer=answer, review_flags=flags)
    reviews = {}
    with tempfile.TemporaryDirectory() as temp:
        path = Path(temp)/"predictions.json"
        path.write_text(json.dumps(list(predictions.values())))
        for pred, _, key in luna.sample(groups, path, controls=0):
            hit = cache["luna"].get(key.stem)
            if hit:
                reviews[pred["company"], pred["id"]] = {"luna": hit["answer"]}
            else:
                stats["missing_luna"] += 1
    unique = {}
    for c in companies:
        snap = json.loads((STATE/(c["slug"]+".json")).read_text())
        for raw in snap["jobs"]:
            key = c["name"], str(raw.get("id") or raw.get("public_slug"))
            if key not in predictions:
                continue
            job = record(c, raw, snap, predictions[key], reviews.get(key), include_excluded=True)
            if not job or job["fit"] not in QUOTAS:
                stats["review_or_ineligible"] += 1
                continue
            jd = clean(raw)
            if not jd:
                stats["missing_jd"] += 1
                continue
            identity = job["signature"]
            unique.setdefault(identity, dict(id=identity, company=c["name"], title=job["title"],
                jd=jd, departments=job["departments"], url=job["url"], snapshot=snap["fetched"],
                split=split_for(jd), fit=job["fit"], jev=job["jev"], luna=job["luna"]))
    return list(unique.values())


def build(folder, cache_path, seed):
    stats = Counter()
    source = cache_path.read_bytes()
    pool = replay(json.loads(source), stats)
    known = read_rows(HOME/"candidates.jsonl")
    rows = sample(pool, known, seed)
    report = dict(seed=seed, cache_sha256=sha256(source).hexdigest(), counters=stats,
                  pool=Counter(r["fit"] for r in pool), sampled=Counter(r["fit"] for r in rows),
                  companies=len({r["company"] for r in rows}), split=Counter(r["split"] for r in rows),
                  snapshot_range=[min(r["snapshot"] for r in pool), max(r["snapshot"] for r in pool)])
    folder.mkdir(mode=0o700, parents=True, exist_ok=False)
    (folder/"manifest.json").write_text(json.dumps(report, indent=2))
    with (folder/"candidates.jsonl").open("w") as data, (folder/"baseline.jsonl").open("w") as labels:
        for row in rows:
            baseline = dict(id=row["id"], label=row.pop("fit"), jev=row.pop("jev"), luna=row.pop("luna"))
            data.write(json.dumps(row, ensure_ascii=False)+"\n")
            labels.write(json.dumps(baseline)+"\n")
    print(json.dumps(report, indent=2))


def baseline(folder, version, split):
    frozen = freeze(folder, version, split)
    gold = read_rows(frozen/"gold.jsonl")
    ids = {r["id"] for r in gold}
    predictions = [r for r in read_rows(folder/"baseline.jsonl") if r["id"] in ids]
    for stage in ("jev", "label"):
        report = score(gold, [{"id": r["id"], "label": r[stage]} for r in predictions])
        (frozen/("jev.json" if stage == "jev" else "pipeline.json")).write_text(json.dumps(report, indent=2))
    print(frozen, len(gold), "confirmed")


if __name__ == "__main__":
    os.umask(0o077)
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=("build", "serve", "freeze"))
    parser.add_argument("--batch", default="random-v1")
    parser.add_argument("--seed", type=int, default=20261224)
    parser.add_argument("--cache", type=Path, default=DAILY/"labels.json")
    parser.add_argument("--port", type=int, default=8771)
    parser.add_argument("--version")
    parser.add_argument("--split", choices=("dev", "test"))
    args = parser.parse_args()
    if not re.fullmatch(r"random-[a-zA-Z0-9_-]+", args.batch):
        parser.error("Use a random- batch name")
    folder = HOME/args.batch
    if args.action == "build":
        build(folder, args.cache, args.seed)
    elif args.action == "serve":
        serve(folder, args.port)
    elif args.version and args.split:
        baseline(folder, args.version, args.split)
    else:
        parser.error("freeze requires --version and --split")
