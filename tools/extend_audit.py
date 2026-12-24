"""Extend random-v1 without moving any existing job across the holdout boundary."""
import argparse
from collections import Counter
from contextlib import closing
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import sqlite3
import tempfile

from blind_audit import HOME, read_rows, replay, sample, split_for

TARGETS = {
    "dev": {"strong_fit": 25, "adjacent": 13, "excluded": 12},
    "test": {"strong_fit": 25, "adjacent": 12, "excluded": 13},
}


def select_extra(pool, rows, baseline, known, seed, targets=TARGETS):
    labels = {r["id"]: r["label"] for r in baseline}
    if len(labels) != len(rows) or set(labels) != {r["id"] for r in rows}:
        raise ValueError("Candidate and baseline IDs do not match")
    taken = {(r["company"], r["title"].casefold().strip()) for r in rows}
    extra = []
    for split, counts in targets.items():
        old = Counter(labels[r["id"]] for r in rows if r["split"] == split)
        needed = {k: n-old[k] for k, n in counts.items() if n != old[k]}
        if any(n < 0 for n in needed.values()):
            raise ValueError("Cannot meet target without moving existing examples")
        options = [r for r in pool if r["split"] == split and r["fit"] in needed
                   and (r["company"], r["title"].casefold().strip()) not in taken]
        selected = sample(options, known+rows+extra, seed, needed, prior_rows=rows+extra)
        extra.extend(selected)
        taken.update((r["company"], r["title"].casefold().strip()) for r in selected)
    return extra


def extend(folder, cache_path, seed):
    source = cache_path.read_bytes()
    report = json.loads((folder/"manifest.json").read_text())
    if sha256(source).hexdigest() != report["cache_sha256"]:
        raise ValueError("Cache differs from the original batch")
    rows = read_rows(folder/"candidates.jsonl")
    base = read_rows(folder/"baseline.jsonl")
    if len(rows) != 60 or len(base) != 60:
        raise ValueError("Expected the original 60, refusing to overwrite")
    stats = Counter()
    pool = replay(json.loads(source), stats)
    by_id = {r["id"]: r for r in pool}
    if (stats != report["counters"] or Counter(r["fit"] for r in pool) != report["pool"]
            or [min(r["snapshot"] for r in pool), max(r["snapshot"] for r in pool)] != report["snapshot_range"]
            or any(by_id[r["id"]]["fit"] != r["label"] for r in base)
            or any(by_id[r["id"]]["jd"] != r["jd"] for r in rows)):
        raise ValueError("Use the original local snapshots")
    extra = select_extra(pool, rows, base, read_rows(HOME/"candidates.jsonl"), seed)
    for r in extra:
        base.append(dict(id=r["id"], label=r.pop("fit"), jev=r.pop("jev"), luna=r.pop("luna")))
        rows.append(r)
    if (len(set(r["id"] for r in rows)) != 100 or
            any(not r["jd"] or r["split"] != split_for(r["jd"]) for r in rows)):
        raise ValueError("Invalid extended sample")
    report.update(extension_seed=seed, targets=TARGETS, sampled=Counter(r["label"] for r in base),
                  split=Counter(r["split"] for r in rows), companies=len({r["company"] for r in rows}))
    backup = folder/"original-60"
    backup.mkdir(mode=0o700)
    with closing(sqlite3.connect((folder/"labels.sqlite").as_uri()+"?mode=ro", uri=True)) as db:
        with closing(sqlite3.connect(backup/"labels.sqlite")) as copy:
            db.backup(copy)
    files = ("baseline.jsonl", "manifest.json", "candidates.jsonl")
    with tempfile.TemporaryDirectory(dir=folder) as temp:
        stage = Path(temp)
        for name in files:
            shutil.copyfile(folder/name, backup/name)
        for name, records in (("baseline.jsonl", base), ("candidates.jsonl", rows)):
            (stage/name).write_text("".join(json.dumps(r, ensure_ascii=False)+"\n" for r in records))
        (stage/"manifest.json").write_text(json.dumps(report, indent=2))
        # The annotation server notices the new candidate file on its next request.
        for name in files:
            (stage/name).replace(folder/name)
    print(report["sampled"], report["split"], report["companies"], "companies")


if __name__ == "__main__":
    os.umask(0o077)
    parser = argparse.ArgumentParser()
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--seed", type=int, default=20261225)
    args = parser.parse_args()
    extend(HOME/"random-v1", args.cache, args.seed)
