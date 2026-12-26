"""Export an incremental dashboard feed. Only public fields leave the runner."""
from datetime import datetime, timezone
import hashlib
import json
import re
from urllib.parse import urlsplit

from daily import DAILY, STATE, catalog, jev
from phase2 import normalize

OUTPUT = DAILY / "feed.json"
LEVELS = [
    ("Senior Staff", r"(?:senior|sr\.?) staff"),
    ("Staff", r"staff"), ("Principal", r"principal"), ("Director", r"director"),
    ("VP", r"vice president|vp"), ("Intern", r"intern(ship)?|co-op"),
    ("Entry", r"junior|new grad(uate)?|entry level|early career"),
    ("Senior", r"senior|sr|lead"), ("Mid", r"mid|ii"),
]
SIGNALS = re.compile(r"\b(inference|model serving|distributed training|training infrastructure|"
                     r"gpu|cuda|kernel[s]?|ml platform|ml infrastructure|hpc|compiler|"
                     r"networking|runtime|cloud|platform|compute|infrastructure)\b", re.I)


def attributes(title):
    clean = re.sub("member of technical staff", "", title, flags=re.I)
    level = next((name for name, pattern in LEVELS if re.search(r"\b(" + pattern + r")\b", clean, re.I)), "Unknown")
    if re.search(r"\b(manager|director|head of|vp|vice president)\b", title, re.I):
        track = "Management"
    elif re.search(r"\b(engineer|developer|scientist|researcher|architect|mts|technical staff)\b", title, re.I):
        track = "IC"
    else:
        track = "Unknown"
    return level, track


def safe_url(url):
    return url if url and urlsplit(url).scheme == "https" and urlsplit(url).hostname else None


def indexed(file):
    return {(row["company"], row["id"]): row for row in json.loads((DAILY / file).read_text())}


def fingerprint(slug, title, description):
    return hashlib.sha256(json.dumps([slug, title.strip().casefold(), description]).encode()).hexdigest()


def record(company, raw, snapshot, prediction, review=None, *, include_excluded=False):
    key, location, eligible, departments, url = normalize(raw, snapshot["source"])
    if not eligible or not safe_url(url):
        return None
    title = raw["title"].strip()
    level, track = attributes(title)
    mode = str(raw.get("workplaceType") or raw.get("work_mode") or "").lower()
    if mode not in ("remote", "hybrid", "onsite"):
        mode = "remote" if raw.get("isRemote") or "remote" in location.lower() else "unknown"
    answer = prediction["answer"]
    flags = prediction["review_flags"]
    if prediction.get("version") == "v7":
        fit, luna = answer["choice"], None
    else:
        from jev_experiment import legacy_fit
        fit, luna = legacy_fit(answer, flags, review)
    if fit == "excluded" and not include_excluded:
        return None
    signals = list(dict.fromkeys(match.lower() for match in SIGNALS.findall(title)))
    description = raw.get("descriptionPlain") or raw.get("content") or raw.get("description") or ""
    signature = fingerprint(company["slug"], title, description)
    return dict(version=prediction.get("version", "v1"), id="/".join([company["slug"], snapshot["source"], key]), company=company["slug"],
                title=title, location=location, departments=list(filter(None, departments)),
                url=url, mode=mode, level=level, track=track, fit=fit, jev=answer["choice"],
                luna=luna["choice"] if luna else None, reason=luna["reason"] if luna else None,
                signals=signals, flags=flags, signature=signature, role_id=prediction.get("role_id"),
                primary_source=prediction.get("primary_source", True),
                published=raw.get("publishedAt") or raw.get("first_published") or raw.get("posted_at"))


def reconcile(old, current, timestamp, complete, active_ids):
    """Keep history on failed or partial reads. Only full boards prove closure."""
    jobs = {j["id"]: dict(j) for j in old}
    for key, job in jobs.items():
        if key in active_ids:
            if job["status"] == "closed":
                job["firstSeen"] = timestamp
            job.update(status="open", lastSeen=timestamp)
        elif complete:
            job["status"] = "closed"
        elif job["status"] != "closed":
            job["status"] = "unverified"
    for job in current:
        previous = jobs.get(job["id"])
        first = previous["firstSeen"] if previous else timestamp
        jobs[job["id"]] = dict(job, firstSeen=first, lastSeen=timestamp, status="open")
    return list(jobs.values())


def export():
    previous = json.loads(OUTPUT.read_text()) if OUTPUT.exists() else {}
    previous_companies = {c["slug"]: c for c in previous.get("companies", [])}
    predictions = indexed("predictions.json")
    failures = DAILY / "failed.json"
    failed = set(json.loads(failures.read_text())) if failures.exists() else set()
    companies, jobs = [], []
    for company in catalog():
        slug = company["slug"]
        old = [j for j in previous.get("jobs", []) if j["company"] == slug]
        path = STATE / (slug + ".json")
        info = dict(slug=slug, company_group=company["company_group"], name=company["name"], category=company["category"], company_type=company["company_type"],
                    careers=safe_url(company.get("careers")), source=None, fetched=None,
                    platform=company.get("platform"), connector=company.get("connector"),
                    evidence=company.get("evidence"), source_url=safe_url(company.get("source_url")),
                    board=company.get("ashby") or company.get("greenhouse"))
        if slug in failed or not path.exists():
            prior = previous_companies.get(slug, {})
            companies.append(dict(info, source=prior.get("source"), fetched=prior.get("fetched"), health="failed"))
            jobs.extend(reconcile(old, [], None, False, set()))
            continue
        snapshot = json.loads(path.read_text())
        source = snapshot["source"]
        fetched = snapshot["fetched"]
        complete = source in ("ashby", "greenhouse") or (source in ("eightfold", "workday") and snapshot.get("complete", False))
        current = []
        active_ids = set()
        decided = set()
        previous_by_id = {j["id"]: j for j in old}
        changed = set()
        for raw in snapshot["jobs"]:
            key = str(raw.get("id") or raw.get("public_slug"))
            identity = "/".join([slug, source, key])
            previous_job = previous_by_id.get(identity)
            if previous_job:
                description = raw.get("descriptionPlain") or raw.get("content") or raw.get("description") or ""
                if previous_job["signature"] != fingerprint(slug, raw["title"], description):
                    changed.add(identity)
            active_ids.add(identity)
            pair = company["name"], key
            if pair in predictions:
                decided.add(identity)
                job = record(company, raw, snapshot, predictions[pair])
                if job:
                    current.append(job)
        visible = {c["id"] for c in current}
        old = [j for j in old if j["id"] not in decided or j["id"] in visible]
        for job in old:
            if job["id"] in changed - decided:
                job.update(fit="needs_review", reason=None, flags=["JD changed"], luna=None)
        same_source = previous_companies.get(slug, {}).get("source", source) == source
        jobs.extend(reconcile(old, current, fetched, complete and same_source, active_ids))
        health = "ok" if complete else "limited" if snapshot["jobs"] else "unverified"
        companies.append(dict(info, source=source, fetched=fetched, health=health))
    discovery = DAILY / "discovery.json"
    found = json.loads(discovery.read_text()) if discovery.exists() else {}
    available = [c for c in catalog() if (STATE / (c["slug"] + ".json")).exists()]
    pending = sum((name, row["id"]) not in predictions for group in jev.cohorts(available).values()
                  for name, row, _ in group)
    # Old summaries without a matching current request must not be advertised as V7.
    for job in jobs:
        if job["status"] == "open" and job.get("version") != "v7":
            job["status"] = "unverified"
    feed = dict(pending=pending, updated=datetime.now(timezone.utc).isoformat(), companies=companies, jobs=jobs,
                discoveryErrors=found.get("errors", []), discovered=len(found.get("candidates", [])))
    temp = OUTPUT.with_suffix(".tmp")
    temp.write_text(json.dumps(feed, ensure_ascii=False, separators=(",", ":")))
    temp.replace(OUTPUT)
    OUTPUT.with_name("version.json").write_text(json.dumps({"updated": feed["updated"]}) + "\n")
    print(len(companies), "companies,", len(jobs), "job records")


if __name__ == "__main__":
    export()
