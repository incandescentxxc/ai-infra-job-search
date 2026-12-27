"""Read public listings with structured JobPosting data and Lever boards."""
from datetime import datetime, timezone
import html
import json
import re
import subprocess
import time

YC = {"dreamscale-labs", "isoquant", "pipeshift", "cactus-compute", "routerplus",
      "rightnow", "unsloth-ai"}
LEVER = {"mythic-ai": "mythic-ai.com", "velaura-ai": "velaura"}


def page(url):
    return subprocess.check_output(["curl", "-fsS", "--max-time", "20", "--retry", "1", url], text=True)


def listing(slug):
    if slug in LEVER:
        return "https://api.lever.co/v0/postings/" + LEVER[slug] + "?mode=json"
    if slug in YC:
        return "https://www.ycombinator.com/companies/" + slug + "/jobs"
    return {"nuance-labs": "https://www.nuancelabs.ai/careers",
            "sima-ai": "https://jobs.jobvite.com/simaai/jobs?nl=1",
            "openrelay": "https://openrelay.inc/about"}[slug]


def links(slug, body):
    if slug in YC:
        prefix = "/companies/" + slug + "/jobs/"
        host = "https://www.ycombinator.com"
    elif slug == "nuance-labs":
        host, prefix = "", "https://careers.kula.ai/nuance-labs/"
    elif slug == "openrelay":
        prefix, host = "/careers/", "https://openrelay.inc"
    else:
        prefix, host = "/simaai/job/", "https://jobs.jobvite.com"
    keys = dict.fromkeys(re.findall(r'href="' + re.escape(prefix) + r'([A-Za-z0-9_-]+)"', body))
    if len(keys) > 100:
        raise ValueError("Unexpected board size")
    for key in keys:
        if slug == "nuance-labs" and not re.fullmatch(r"[0-9]+-[a-z0-9-]+", key):
            continue
        yield key, host + prefix + key + ("?nl=1" if slug == "sima-ai" else "")


def plain(value):
    value = re.sub(r"<(?:br|/p|/li|/h[1-6])\b[^>]*>", "\n", value, flags=re.I)
    return html.unescape(re.sub(r"<[^>]*>", " ", value)).strip()


def posting(key, url, body):
    for item in re.findall(r'<script[^>]+type="application/ld\+json"[^>]*>(.*?)</script>', body, re.S):
        data = json.loads(item, strict=False)
        for job in data.get("@graph", [data]):
            if job.get("@type") != "JobPosting":
                continue
            places = job["jobLocation"]
            locations = []
            for place in places if isinstance(places, list) else [places]:
                address = place["address"]
                if address.get("addressCountry") in ("US", "United States", "USA"):
                    locations.append(", ".join(filter(None, (address.get("addressLocality"),
                                                           address.get("addressRegion"), "US"))))
            if not locations:
                return None
            description = job["description"]
            if url.startswith("https://openrelay.inc/"):
                # OpenRelay's structured description is a one-line summary.
                description = re.search(r"<main\b[^>]*>(.*?)</main>", body, re.S)[1]
            return dict(id=key, title=job["title"], location="; ".join(locations), jobUrl=url,
                        publishedAt=job.get("datePosted"), descriptionPlain=plain(description))
    raise ValueError("No structured job posting")


def lever(job):
    text = [job.get("descriptionPlain", "")]
    text.extend(section["text"] + "\n" + plain(section["content"]) for section in job["lists"])
    text.append(job.get("additionalPlain", ""))
    return dict(id=job["id"], title=job["text"], location=job["categories"]["location"],
                department=job["categories"].get("department"), jobUrl=job["hostedUrl"],
                publishedAt=datetime.fromtimestamp(job["createdAt"]/1000, timezone.utc).isoformat(),
                descriptionPlain="\n".join(text))


def collect(slug):
    body = page(listing(slug))
    if slug in LEVER:
        return [lever(job) for job in json.loads(body) if job.get("country") == "US"]
    jobs = []
    for key, url in links(slug, body):
        time.sleep(.35)
        try:
            job = posting(key, url, page(url))
            if job and job["descriptionPlain"]:
                jobs.append(job)
        except (KeyError, TypeError, ValueError, subprocess.CalledProcessError):
            print("Incomplete listing", slug, key)
    return jobs
