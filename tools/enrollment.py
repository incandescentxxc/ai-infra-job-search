"""Persistent Freehire leads. Promote only verified US boards with a strong match."""
from datetime import date, timedelta
import json
import re
import subprocess
import time
from urllib.parse import urlsplit

from v7 import assess
from phase2 import ROOT, STATE, normalize

REGISTRY = STATE / "daily/registry.json"
SAFE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,149}")
BLOCKED = {"hiringcafe", "jobgether", "clera", "us-prog-agency-appcast-ecp-cpa",
           "advanced-micro-devices", "annapurna-labs", "annapurna-labs-u-s"}


def read():
    return json.loads(REGISTRY.read_text()) if REGISTRY.exists() else {}


def write(registry):
    path = REGISTRY.with_suffix(".tmp")
    path.write_text(json.dumps(registry, ensure_ascii=False, sort_keys=True))
    path.replace(REGISTRY)


def tokens(company):
    def norm(value):
        return re.sub("[^a-z0-9]", "", value.lower())
    return {norm(company[k]) for k in ("slug", "name", "ashby", "greenhouse", "freehire")
            if company.get(k) and norm(company[k])}


def occupied(companies):
    reserved = set()
    for slug, row in json.loads((ROOT/"company-tracker/track_list.json").read_text())["companies"].items():
        reserved |= tokens(dict(slug=slug, name=row["name"]))
    for company in companies:
        reserved |= tokens(company)
    return reserved


def board_url(url):
    parts = urlsplit(url)
    path = parts.path.strip("/").split("/")
    if parts.scheme != "https" or not SAFE.fullmatch(path[0]):
        return None
    if parts.hostname == "jobs.ashbyhq.com" and len(path) == 2 and SAFE.fullmatch(path[1]):
        return "ashby", path[0], path[1]
    if (parts.hostname in {"boards.greenhouse.io", "job-boards.greenhouse.io",
                          "job-boards.eu.greenhouse.io"} and len(path) == 3
            and path[1] == "jobs" and path[2].isdigit()):
        return "greenhouse", path[0], path[2]


def resolve(url):
    if not re.fullmatch(r"https://freehire[.]me/api/v1/go/[A-Za-z0-9_-]+(?:[?][^\s]*)?", url):
        return board_url(url)
    time.sleep(1.1)
    # Inspect only the Location header. Never fetch an arbitrary redirect.
    dest = subprocess.check_output(["curl", "-fsSI", "--max-time", "10", "-o", "/dev/null",
                                    "-w", "%{redirect_url}", url], text=True)
    return board_url(dest)


def company(row):
    source = row["source"]
    if (source not in ("greenhouse","ashby") or not SAFE.fullmatch(row["slug"])
            or not SAFE.fullmatch(row["board"])):
        raise ValueError("Invalid persisted board")
    return dict(slug=row["slug"], name=row["name"], category="自动发现",
                company_type=assess(row["slug"], row["name"], [], row.get("company_type")),
                careers=row["careers"], large_company=True, **{source:row["board"]})


def tracked(companies):
    reserved = occupied(companies)
    result = []
    for row in read().values():
        if row["status"] != "tracked":
            continue
        item = company(row)
        if not tokens(item) & reserved:
            result.append(item)
            reserved |= tokens(item)
    return result


def probe(companies, discovery, collect, today=None):
    today = today or date.today()
    registry = read()
    reserved = occupied(companies)
    for item in discovery["candidates"]:
        slug = item["slug"]
        if (not SAFE.fullmatch(slug) or slug in BLOCKED or not item["url"]
                or re.search(r"\b(staffing|recruiting|recruitment|talent|headhunter|jobs board)\b",item["name"],re.I)
                or tokens(item) & reserved or not item["name"].strip()):
            continue
        row = registry.setdefault(slug, dict(status="candidate", first=today.isoformat()))
        if row["status"] == "candidate":
            prior_type = row.get("company_type", "unknown")
            row.update(item, last=today.isoformat())
            row["company_type"] = assess(slug, item["name"], [], (
                prior_type if prior_type != "unknown" else item.get("company_type")))
    for r in registry.values():
        r.setdefault("company_type", "unknown")
    pool = [r for r in registry.values() if r["status"] == "candidate"
            and r["last"] >= (today-timedelta(days=14)).isoformat()
            and r.get("retry", "") <= today.isoformat() and not tokens(r) & reserved]
    pool.sort(key=lambda r: (not bool(re.search(r"inference|gpu|model serving|distributed training",
                                               r["title"], re.I)), -len(r["queries"]), r["slug"]))
    probes = []
    for row in pool[:24]:
        if len(probes) >= 4:
            break
        row["retry"] = (today+timedelta(days=3)).isoformat()
        try:
            info = resolve(row["url"])
            if not info:
                continue
            source, board, job_id = info
            base = "https://jobs.ashbyhq.com/" if source == "ashby" else "https://job-boards.greenhouse.io/"
            row.update(source=source, board=board, careers=base+board)
            c = company(row)
            if tokens(c) & reserved or not collect(c):
                continue
            raw = json.loads((STATE/(c["slug"]+".json")).read_text())
            if raw["source"] != source or not any(str(j["id"]) == job_id and normalize(j,source)[2]
                                                  for j in raw["jobs"]):
                continue
            row["verified"] = today.isoformat()
            c["company_type"] = row["company_type"] = assess(
                row["slug"], row["name"], raw["jobs"], row["company_type"])
            probes.append(c)
            reserved |= tokens(c)
        except (OSError, subprocess.SubprocessError, KeyError, TypeError, ValueError):
            print("Candidate verification failed:",row["slug"])
    for c in companies:
        row = registry.get(c["slug"])
        path = STATE / (c["slug"] + ".json")
        if row and row["status"] == "tracked" and path.exists():
            row["company_type"] = c["company_type"] = assess(
                c["slug"], c["name"], json.loads(path.read_text())["jobs"], row.get("company_type"))
    write(registry)
    return probes


def promote(probes, predictions, reviews, record):
    registry = read()
    for c in probes:
        row = registry[c["slug"]]
        snapshot = json.loads((STATE/(c["slug"]+".json")).read_text())
        for raw in snapshot["jobs"]:
            pair = c["name"], str(raw["id"])
            if pair not in predictions:
                continue
            job = record(c, raw, snapshot, predictions[pair], reviews.get(pair))
            if job and job["fit"] == "strong_fit":
                row.update(status="tracked", admitted=row["verified"], evidence=job["id"])
                print("Auto-enrolled",c["slug"],row["source"])
                break
    write(registry)
