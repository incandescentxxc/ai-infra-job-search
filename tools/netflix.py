"""Netflix's public US job index and JobPosting descriptions."""
from concurrent.futures import ThreadPoolExecutor
import json
import re
import subprocess
import time

from public_boards import page, plain

INDEX = "https://explore.jobs.netflix.net/api/apply/v2/jobs?domain=netflix.com&location=United%20States&start="
DETAIL = "https://explore.jobs.netflix.net/careers/job/"


def positions(request):
    rows = {}
    start = 0
    count = None
    for _ in range(150):
        data = request(INDEX + str(start) + "&num=100")
        if count is None:
            count = int(data["count"])
        batch = data["positions"]
        if not batch or int(data["count"]) != count:
            raise ValueError("Unstable Netflix pagination")
        for row in batch:
            key = str(row["id"])
            if not re.fullmatch("[0-9]+", key) or key in rows:
                raise ValueError("Invalid or repeated Netflix ID")
            rows[key] = row
        start += len(batch)
        if start == count:
            return [row for row in rows.values() if not row.get("isPrivate")]
        time.sleep(.4)
    raise ValueError("Incomplete Netflix index")


def detail(row):
    key = str(row["id"])
    locations = [city for city in row["locations"] if "United States" in city]
    if not locations:
        return None
    url = DETAIL + key + "?domain=netflix.com"
    time.sleep(.45)
    body = page(url)
    for block in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', body, re.S | re.I):
        data = json.loads(block)
        if data.get("@type") != "JobPosting":
            continue
        text = plain(data["description"])
        if not text:
            break
        return dict(id=key, title=row["name"], jobUrl=url, location="; ".join(locations),
                    descriptionPlain=text, department=row.get("department"),
                    publishedAt=data.get("datePosted"), workplaceType=row.get("work_location_option"))
    raise ValueError("Missing Netflix JobPosting")


def collect(request):
    rows = positions(request)
    def read(row):
        try:
            return detail(row)
        except (ValueError, KeyError, TypeError, subprocess.CalledProcessError):
            print("Netflix detail unavailable", row["id"])
            return None

    with ThreadPoolExecutor(3) as pool:
        jobs = [j for j in pool.map(read, rows) if j]
    if not jobs or len(jobs) < .9 * len(rows):
        raise ValueError("Insufficient Netflix details")
    return dict(jobs=jobs, complete=len(jobs)==len(rows), total=len(rows))
