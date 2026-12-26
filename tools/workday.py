"""US Workday public boards. Fail over on denied access or incomplete pagination."""
import json
import re
import subprocess
import time
from urllib.parse import urlsplit

from public_boards import plain

US = {"United States", "United States of America", "USA", "US"}
PATH = re.compile(r"/job/(?:[\w.-]+/)?[\w.-]+")


def endpoint(board):
    url = urlsplit(board)
    if (url.scheme != "https" or not re.fullmatch(r"[a-z0-9-]+\.wd\d+\.myworkdayjobs\.com", url.netloc)
            or not re.fullmatch(r"/[\w-]+", url.path) or url.query or url.fragment):
        raise ValueError("Invalid Workday board")
    return "https://" + url.netloc + "/wday/cxs/" + url.netloc.split(".")[0] + url.path


def request(url, body=None):
    time.sleep(.55)
    cmd = ["curl", "-sS", "--max-time", "20", "-H", "Accept: application/json", "-w", "%{http_code}"]
    if body is not None:
        cmd.extend(["-H", "Content-Type: application/json", "-d", json.dumps(body)])
    result = subprocess.check_output(cmd + [url], text=True)
    if result[-3:] != "200":
        raise ValueError("Workday HTTP " + result[-3:])
    return json.loads(result[:-3])


def us_filter(facets):
    locations = []
    for group in facets:
        values = group["values"]
        if group["facetParameter"] == "locationMainGroup":
            for nested in values:
                if nested["facetParameter"] == "locations":
                    locations = nested["values"]
                elif nested["facetParameter"] == "locationCountry":
                    for value in nested["values"]:
                        if value.get("descriptor") in US:
                            return {nested["facetParameter"]: [value["id"]]}
        elif group.get("descriptor") == "Country" or group["facetParameter"] == "locationCountry":
            for value in values:
                if value["descriptor"] in US:
                    return {group["facetParameter"]: [value["id"]]}
    ids = [v["id"] for v in locations if v["descriptor"].startswith("US ")]
    if not ids:
        raise ValueError("No verified US location filter")
    return {"locations": ids}


def positions(base, read):
    def page(filters, offset):
        return read(base + "/jobs", dict(appliedFacets=filters, limit=20, offset=offset, searchText=""))

    filters = us_filter(page({}, 0)["facets"])
    rows = {}
    total = None
    for _ in range(150):
        data = page(filters, len(rows))
        if total is None:
            total = int(data["total"])
        if not data["jobPostings"] or data.get("total") not in (None, 0, total):
            raise ValueError("Inconsistent Workday count")
        for item in data["jobPostings"]:
            path = item["externalPath"]
            if not PATH.fullmatch(path) or ".." in path or path in rows:
                raise ValueError("Invalid or repeated Workday path")
            rows[path] = item
        if len(rows) == total:
            return list(rows.values())
        if len(rows) > total:
            break
    raise ValueError("Incomplete Workday pagination")


def detail(board, row, data):
    info = data["jobPostingInfo"]
    key = info["jobReqId"]
    path = row["externalPath"]
    url = info["externalUrl"]
    if (not re.fullmatch(r"[a-zA-Z0-9_-]+", key) or not re.search("_" + re.escape(key) + r"(?:-\d+)?$", path)
            or url.lower() != (board + path).lower() or not info.get("posted") or not info.get("canApply")):
        raise ValueError("Invalid or inactive Workday detail")
    if info["country"]["descriptor"] not in US:
        raise ValueError("Unconfirmed US location")
    text = plain(info["jobDescription"])
    if not text:
        raise ValueError("Missing Workday description")
    places = [info["location"], *(info.get("additionalLocations") or [])]
    return dict(id=key, title=info["title"], descriptionPlain=text, jobUrl=url,
                location="; ".join(dict.fromkeys(places)), publishedAt=info.get("startDate"),
                address={"postalAddress": {"addressCountry": "US"}})


def collect(board, needs_detail, read=request):
    base = endpoint(board)
    rows = positions(base, read)
    jobs = {}
    for row in rows:
        if not needs_detail(row["title"]):
            continue
        job = detail(board, row, read(base + row["externalPath"]))
        if job["id"] in jobs:
            raise ValueError("Repeated Workday requisition")
        jobs[job["id"]] = job
    return dict(jobs=list(jobs.values()), total=len(rows), complete=True)
