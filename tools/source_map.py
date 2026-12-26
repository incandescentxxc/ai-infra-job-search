"""Route static employers and verified auto-enrollments through the same source map."""
import csv
from functools import lru_cache
from pathlib import Path
import re
from urllib.parse import urlsplit

import public_boards
import workday

FILE = Path(__file__).resolve().parents[1] / "company-tracker/sources.csv"
HOST = {"ashby": "jobs.ashbyhq.com", "greenhouse": "job-boards.greenhouse.io"}


@lru_cache(None)
def mappings():
    result = {}
    with FILE.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            slug = row["slug"]
            if slug in result or not re.fullmatch(r"[a-z0-9-]+", slug):
                raise ValueError(f"Invalid or repeated employer: {slug}")
            result[slug] = row
    return result


def configure(company):
    slug = company["slug"]
    row = mappings().get(slug)
    if not row:
        # New admissions already carry a validated ATS tenant in the registry.
        for source in HOST:
            if company.get(source):
                company.update(platform=source, connector=source, evidence="registry",
                               source_url=company["careers"])
                return
        raise ValueError(f"Missing source mapping: {slug}")
    connector, platform = row["connector"], row["platform"]
    url = urlsplit(row["url"])
    if url.scheme != "https" or not url.hostname or not platform:
        raise ValueError(f"Invalid source URL or platform: {slug}")
    if connector in HOST:
        board = url.path.strip("/")
        if (connector != platform or url.hostname != HOST[connector]
                or not re.fullmatch(r"[a-zA-Z0-9_-]+", board)):
            raise ValueError(f"Invalid ATS tenant: {slug}")
        company[connector] = board
    elif connector == platform == "workday":
        workday.endpoint(row["url"])
    elif connector == "direct":
        public_boards.listing(slug)  # require a supported public adapter
        company["direct"] = True
    elif connector != "freehire" and (slug, platform, connector) != ("netflix", "eightfold", "eightfold"):
        raise ValueError(f"Unsupported connector: {slug}")
    company.update(platform=platform, connector=connector, evidence=row["evidence"], source_url=row["url"])
    if not company.get("careers") and row["evidence"] not in {"unresolved", "posting-id"}:
        company["careers"] = row["url"]


def report(companies):
    """Compare intended routing with the last collection, including fallback and failure."""
    lines = ["## Company sources", "",
             "| Employer | Platform | Evidence | Connector | Actual | Health |",
             "|---|---|---|---|---|---|"]
    for c in sorted(companies, key=lambda item: item["slug"]):
        actual = "failed" if c["health"] == "failed" else c["source"]
        if actual == "freehire" and c["connector"] != actual:
            actual += " (fallback)"
        lines.append(f"| [{c['slug']}]({c['source_url']}) | {c['platform']} | {c['evidence']} | "
                     f"{c['connector']} | {actual} | {c['health']} |")
    return "\n".join(lines)
