"""Collect a Phase 2 snapshot and replay US job pre-screening locally."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import re
import sqlite3
import subprocess
import threading
import time
from urllib.parse import urlencode

import public_boards
import netflix
import source_map
import workday

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "scrape_state" / "phase2"
DATABASE = STATE / "companies.sqlite"
CATALOG = ROOT / "company-tracker" / "phase2.json"


def has_program(job, program):
    for field in job.get("metadata") or []:
        if field.get("name") == "Program":
            values = field.get("value")
            return program in values if isinstance(values, list) else program == values
    return False


# These public boards are known but cannot be enumerated by the current runner.
EXTENDED_WORKDAY = {"redhat", "intel", "nvidia"}


def active_listing(job, board, now):
    """Keep the recent window. Older listings require fresh evidence from this tenant."""
    if job.get("closed_at"):
        return False

    def age(field):
        try:
            return now - datetime.fromisoformat(job[field].replace("Z", "+00:00"))
        except (AttributeError, KeyError, TypeError, ValueError):
            return timedelta.max

    posted = age("posted_at")
    if timedelta(0) <= posted <= timedelta(days=30):
        return True
    prefix = board.removeprefix("https://").lower() + ":/job/"
    return (job.get("source") == "workday" and job.get("source_type") == "ats"
            and (job.get("external_id") or "").lower().startswith(prefix)
            and timedelta(0) <= age("last_seen_at") <= timedelta(days=14)
            and bool((job.get("description") or "").strip()))


def fetch(company):
    slug = company["slug"]
    sources = []
    if company.get("connector") == "workday":
        sources.append(("workday", company["source_url"]))
    if company.get("connector") == "eightfold" and slug == "netflix":
        sources.append(("eightfold", netflix.INDEX + "0"))
    if company.get("direct"):
        sources.append(("direct", public_boards.listing(slug)))
    if company.get("ashby"):
        sources.append(("ashby", "https://api.ashbyhq.com/posting-api/job-board/" + company["ashby"]))
    if company.get("greenhouse"):
        sources.append(("greenhouse", "https://boards-api.greenhouse.io/v1/boards/" + company["greenhouse"] + "/jobs?content=true"))
    freehire = company.get("freehire", slug)
    params = dict(company_slug=freehire, countries="us", posted_within_days=30, limit=100)
    extended = (slug in EXTENDED_WORKDAY and company.get("platform") == "workday"
                and company.get("connector") == "freehire")
    search = "https://freehire.me/api/v1/agent/jobs/search?"
    recent = search + urlencode(params)
    if extended:
        del params["posted_within_days"]
        sources.append(("freehire", search + urlencode(params)))
    sources.append(("freehire", recent))
    for source, url in sources:
        try:
            if source == "workday":
                from screening import needs_detail
                data = workday.collect(url, needs_detail)
            elif source == "eightfold":
                data = netflix.collect(request)
            elif source == "direct":
                data = {"jobs": public_boards.collect(slug)}
            else:
                data = request(url)
            if source == "freehire":
                jobs = data["data"]
                total = data["meta"]["total"]
                for offset in range(len(jobs), total, 100):
                    page = request(url + "&offset=" + str(offset))
                    if page["meta"]["offset"] != offset or not page["data"]:
                        raise ValueError("incomplete pagination")
                    jobs.extend(page["data"])
                if any(j["company_slug"] != freehire for j in jobs):
                    raise ValueError("company filter failed")
                if extended and url != recent:
                    if len(jobs) != total or len({j["public_slug"] for j in jobs}) != total:
                        raise ValueError("Extended FreeHire listing count changed")
                    now = datetime.now(timezone.utc)
                    jobs = [j for j in jobs if active_listing(j, company["source_url"], now)]
                jobs = list({j["public_slug"]: j for j in jobs}.values())
            else:
                jobs = [j for j in data["jobs"] if j.get("isListed", True)]
                if source == "greenhouse" and company.get("greenhouse_program"):
                    jobs = [j for j in jobs if has_program(j, company["greenhouse_program"])]
                total = len(jobs)
                if not jobs:
                    continue
        except (subprocess.CalledProcessError, ValueError, KeyError, TypeError) as error:
            print(slug, error, flush=True)
            continue
        snapshot = dict(source=source, url=url, total=total, jobs=jobs,
                        fetched=datetime.now(timezone.utc).isoformat())
        if source in ("eightfold", "workday"):
            snapshot.update(complete=data["complete"], total=data["total"])
        target = STATE / (slug + ".json")
        temp = target.with_suffix(".tmp")
        temp.write_text(json.dumps(snapshot, ensure_ascii=False))
        temp.replace(target)
        print(slug, source, len(jobs), total, flush=True)
        return True
    return False


FREEHIRE_LOCK = threading.Lock()


def request(url):
    command = ["curl", "-fsS", "--max-time", "35"]
    if url.startswith("https://freehire.me/"):
        # All workers share the same runner IP. Back off together on 429.
        with FREEHIRE_LOCK:
            time.sleep(1.1)
            return json.loads(subprocess.check_output(command + [
                "--retry", "4", "--retry-max-time", "120", url]))
    return json.loads(subprocess.check_output(command + ["--retry", "1", url]))


DEPARTMENTS = {
    "sales", "marketing", "recruiting", "talent acquisition", "human resources",
    "people", "finance", "accounting", "legal", "facilities", "customer success",
}
TITLE = re.compile(
    r"\b(forward deployed|solutions architect|sales engineer|account executive|"
    r"customer success|security engineer|grc analyst|security operations lead|"
    r"site reliability engineer|sre|product manager|product designer|recruiter)\b"
)
US = re.compile(
    r"\b(?:US|USA|United States|San Francisco|San Mateo|Washington DC|Illinois|California|Ohio|New York)\b|U\.S\.|Washington, D\.C\."
    r"|,\s*(?:AL|AK|AZ|AR|CA|CO|CT|DE|DC|FL|GA|HI|ID|IL|IN|IA|KS|KY|LA|ME|MD|MA|MI|MN|"
    r"MS|MO|MT|NE|NV|NH|NJ|NM|NY|NC|ND|OH|OK|OR|PA|RI|SC|SD|TN|TX|UT|VT|VA|WA|WV|WI|WY)\b"
)
# Observed conflicting locations in Freehire's US results.
CONFLICT = re.compile(
    r"London, UK|Costa Rica|Canada|Vancouver|Thailand|India\b|Gurgaon|Hyderabad|Turkiye|France|Germany|"
    r"United Kingdom|Israel|Mexico City|Singapore|Australia|Brazil|Poland|China|Japan", re.I
)


def posting_locations(job):
    # Some Greenhouse boards put work mode in location and cities in metadata.
    for field in job.get("metadata") or []:
        if field.get("name") == "Job Posting Location" and isinstance(field.get("value"), list):
            return "; ".join(city for city in field["value"] if US.search(city))
    # MAI sometimes gives only city names or "Multiple Locations" in the headline.
    if job.get("company_name") == "Microsoft AI" and not US.search(job["location"]["name"]):
        places = [office.get("location") for office in job.get("offices") or []]
        us = [place for place in places if place and US.search(place)]
        if us:
            return "; ".join(dict.fromkeys(us))
    return job["location"]["name"]


def normalize(job, source):
    if source in ("ashby", "direct", "eightfold", "workday"):
        places = [job, *job.get("secondaryLocations", [])]
        location = "; ".join(place["location"] for place in places)
        countries = [(place.get("address") or {}).get("postalAddress", {}).get("addressCountry")
                     for place in places]
        city_only = {"Santa Clara", "Boston", "South Carolina"}
        eligible = any(country in {"United States", "United States of America", "USA", "US"}
                       or (not country and place["location"] in city_only)
                       for place, country in zip(places, countries)) or bool(US.search(location))
        # Some boards reuse a foreign postal address for all postings.
        if not eligible and job["location"] == "Santa Clara":
            eligible = bool(re.search(r"Santa Clara, (?:CA|California)\b", job.get("descriptionPlain") or ""))
        return job["id"], location, eligible, [job.get("department") or ""], job["jobUrl"]
    if source == "greenhouse":
        location = posting_locations(job)
        departments = [item["name"] for item in job["departments"]]
        return str(job["id"]), location, bool(US.search(location)) or location == "Sunnyvale", departments, job["absolute_url"]
    location = (job.get("location") or "").strip()
    eligible = ("us" in job["countries"] and location.lower() not in {"", "remote", "worldwide"}
                and not CONFLICT.search(location))
    return job["public_slug"], location, eligible, [], job.get("url") or job.get("apply_url")


def classify(title, departments, eligible):
    if not eligible:
        return "location", "outside US or unconfirmed"
    labels = [" ".join(d.lower().split()) for d in departments]
    if labels and all(label in DEPARTMENTS for label in labels):
        return "department", ", ".join(labels)
    normalized = " ".join(re.sub(r"[-_/]+", " ", title.lower()).split())
    match = TITLE.search(normalized)
    if match:
        return "title", match.group()
    return "keep", None


def build(companies):
    db = sqlite3.connect(DATABASE)
    with db:
        db.execute("BEGIN IMMEDIATE")
        db.execute("CREATE TABLE IF NOT EXISTS companies (slug TEXT PRIMARY KEY, name TEXT, category TEXT, source TEXT, url TEXT, fetched TEXT, reported INTEGER)")
        db.execute("""CREATE TABLE IF NOT EXISTS jobs (
            company TEXT REFERENCES companies(slug), id TEXT, title TEXT, location TEXT,
            departments TEXT, url TEXT, stage TEXT, reason TEXT, tech TEXT, category TEXT, PRIMARY KEY(company, id))""")
        db.execute("DELETE FROM jobs")
        db.execute("DELETE FROM companies")
        for company in companies:
            slug = company["slug"]
            snapshot = json.loads((STATE / (slug + ".json")).read_text())
            source = snapshot["source"]
            db.execute("INSERT INTO companies VALUES (?,?,?,?,?,?,?)", (
                slug, company["name"], company["category"], source, snapshot["url"],
                snapshot["fetched"], snapshot["total"]))
            for job in snapshot["jobs"]:
                key, location, eligible, departments, url = normalize(job, source)
                stage, reason = classify(job["title"], departments, eligible)
                db.execute("INSERT INTO jobs VALUES (?,?,?,?,?,?,?,?,?,?)", (
                    slug, key, job["title"], location, json.dumps(departments), url, stage, reason,
                    job.get("is_tech"), job.get("category")))
        db.execute("""CREATE VIEW IF NOT EXISTS screening_summary AS
            SELECT name, source, count(jobs.id) AS fetched_jobs,
                sum(stage != 'location') AS us_jobs,
                sum(stage = 'department') AS department_excluded,
                sum(stage = 'title') AS title_excluded,
                sum(stage = 'keep') AS kept,
                sum(stage = 'keep' AND coalesce(jobs.category, '') IN
                    ('sales','marketing','finance','legal','recruiting','accounting','human_resources')) AS extra_category,
                sum(stage = 'keep' AND coalesce(tech, '') = 'non_tech') AS extra_nontech
            FROM companies LEFT JOIN jobs ON company = slug
            GROUP BY slug""")
    db.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--fetch", action="store_true", help="refresh public listings before screening")
    args = parser.parse_args()
    companies = json.loads(CATALOG.read_text())
    for company in companies:
        source_map.configure(company)
    STATE.mkdir(parents=True, exist_ok=True)
    if args.fetch:
        with ThreadPoolExecutor(3) as pool:
            if not all(pool.map(fetch, companies)):
                raise SystemExit("Refresh incomplete. Database was not replaced.")
    build(companies)
