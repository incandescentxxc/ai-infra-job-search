"""Collect US openings, discover employers and classify new content."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import fcntl
import json
from urllib.parse import urlencode

import enrollment
import jev_experiment as jev
import luna_review as luna
from phase2 import CATALOG, ROOT, STATE, build, fetch, request

DAILY = STATE / "daily"
ASHBY = {
    "openai": "openai", "anysphere": "cursor", "fireworks-ai": "fireworks",
    "baseten": "baseten", "modal": "modal", "anyscale": "anyscale", "sail": "sail",
    "perplexity": "perplexity", "primeintellect": "PrimeIntellect", "lambda": "lambda",
    "datology": "datologyai", "runpod": "runpod", "modular": "modular",
}
GREENHOUSE = {
    "anthropic": "anthropic", "databricks": "databricks", "together-ai": "togetherai",
    "nebius": "nebius", "xai": "spacex",
}
LARGE = {"aws", "google", "meta", "nvidia", "redhat", "databricks", "openai", "anthropic", "xai"}
ALIASES = {"redhat": "red-hat", "aws": "amazon", "datology": "datologyai", "anysphere": "cursor"}


def catalog():
    companies = json.loads(CATALOG.read_text())
    seeds = json.loads((ROOT / "company-tracker/track_list.json").read_text())["companies"]
    for slug, seed in seeds.items():
        if seed["status"] != "active":
            continue
        company = dict(slug=slug, name=seed["name"], category="Seed", large_company=slug in LARGE,
                       careers=seed["careers_url"], freehire=ALIASES.get(slug, slug))
        for source, boards in (("ashby", ASHBY), ("greenhouse", GREENHOUSE)):
            if slug in boards:
                company[source] = boards[slug]
        if slug == "xai":
            company.update(name="xAI / SpaceXSI", greenhouse_program="SpaceXSI",
                           careers="https://job-boards.greenhouse.io/spacex")
        if slug == "anysphere":
            company["careers"] = "https://cursor.com/careers"
        companies.append(company)
    if len({c["slug"] for c in companies}) != len(companies):
        raise ValueError("Duplicate company slug")
    return companies + enrollment.tracked(companies)


def discover(companies):
    known = {c["slug"] for c in companies} | set(ALIASES.values())
    known.update({"lambda-labs", "modal-labs", "deepmind", "2100-nvidia-usa"})
    found = {}
    errors = []
    queries = [("inference", ""), ("inference infrastructure", ""), ("GPU cloud", ""),
               ("GPU cluster", ""), ("distributed training", ""), ("", "vllm")]
    for query, skill in queries:
        for offset in range(0, 500 if skill else 50, 50):
            params = dict(countries="us", posted_within_days=7, limit=50, offset=offset)
            if query:
                params["q"] = query
            if skill:
                params["skills"] = skill
            try:
                data = request("https://freehire.me/api/v1/agent/jobs/search?" + urlencode(params))
                for job in data["data"]:
                    slug = job.get("company_slug")
                    if not slug or slug in known or not job.get("company") or "us" not in (job.get("countries") or []):
                        continue
                    candidate = found.setdefault(slug, dict(name=job["company"], slug=slug, queries=[],
                                                            title=job["title"], url=job.get("url") or job.get("apply_url")))
                    if (query or skill) not in candidate["queries"]:
                        candidate["queries"].append(query or skill)
                if offset + 50 >= data["meta"]["total"]:
                    break
            except Exception as exc:
                errors.append(query or skill)
                print("Discovery failed", query or skill, type(exc).__name__)
                break
    return dict(candidates=list(found.values()), errors=errors)


def collect(company):
    try:
        return fetch(company)
    except Exception as exc:
        print(company["slug"], type(exc).__name__)
        return False


def prepare(refresh, limit, reviews):
    companies = catalog()
    trials = []
    if refresh:
        discovery = discover(companies)
        (DAILY / "discovery.json").write_text(json.dumps(discovery))
        with ThreadPoolExecutor(3) as pool:
            results = list(pool.map(collect, companies))
        trials = enrollment.probe(companies, discovery, collect)
        failed = [c["slug"] for c, ok in zip(companies, results) if not ok]
        (DAILY / "failed.json").write_text(json.dumps(failed))
    available = [c for c in companies if (STATE / (c["slug"] + ".json")).exists()]
    if not available:
        raise SystemExit("No snapshots. Run with --fetch.")
    build(available + trials)
    groups = jev.cohorts(available)
    if trials:
        candidates = jev.cohorts(trials)
        for c in trials:
            batch = [r for group in candidates.values() for r in group
                     if r[0] == c["name"] and (jev.AI_TITLE.search(r[1]["title"])
                     or jev.AI_DESCRIPTION.search(json.loads(r[2])["state"]["description"]))]
            groups["priority"].extend(batch[:12])
    predictions = DAILY / "predictions.json"
    predictions.write_text("[]")
    jev.run(groups, limit, DAILY)
    (DAILY / "comparison.json").write_text("[]")
    luna.run(reviews, luna.sample(groups, predictions, controls=0), DAILY)
    if trials:
        from feed import indexed, record
        enrollment.promote(trials, indexed("predictions.json"), indexed("comparison.json"), record)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--jev", type=int, default=0)
    parser.add_argument("--luna", type=int, default=0)
    args = parser.parse_args()
    if min(args.jev, args.luna) < 0:
        parser.error("Request counts must be nonnegative")
    for directory in (DAILY, jev.CACHE, luna.OUTPUT):
        directory.mkdir(parents=True, exist_ok=True)
    with (DAILY / "run.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        prepare(args.fetch, args.jev, args.luna)
