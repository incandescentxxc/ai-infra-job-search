"""Offline comparison against the 27-company manual shortlist."""
import json
import re
import sqlite3

from phase2 import DATABASE, ROOT

ENGINEERING = {
    "engineering", "software", "software engineering", "research & engineering",
    "engineering & science", "cloud engineering", "platform", "infra", "ai stack",
    "ai tooling", "ml systems", "infrastructure",
}
TECHNICAL = re.compile(
    r"\b(inference|serving|kernels?|compiler|runtime|cuda|gpu|hpc|supercomputing|"
    r"distributed|training|ml|machine learning|ai engineer|ai platform|"
    r"software|firmware|backend|devops|infrastructure|infra|platform|networking|"
    r"network|performance|research engineer|engineering manager|mts|member of technical staff)\b",
    re.I,
)
OTHER_FUNCTION = re.compile(
    r"\b(sales|counsel|procurement|sourcing|construction|network security|product security|developer relations|"
    r"program manager|project manager|marketing|business development|partnerships|"
    r"recruiting|accounting|finance|trust & safety|technical writer)\b",
    re.I,
)


def route(title, departments):
    for name in departments:
        label = re.sub(r"^\d+\s*-\s*", "", " ".join(name.lower().split()))
        if label in ENGINEERING:
            return "department"
    if TECHNICAL.search(title):
        return "title"
    return "defer"


def replay():
    reference = (ROOT / "PHASE2_SMALL_COMPANIES.md").read_text()
    urls = set(re.findall(r"\]\(<([^>]+)>\)", reference))
    companies = re.findall(r"^\| ([^|]+?) \| \d+ \|", reference, re.M)
    with sqlite3.connect(DATABASE.as_uri() + "?mode=ro", uri=True) as db:
        db.row_factory = sqlite3.Row
        jobs = db.execute("""SELECT name, company, id, title, departments, jobs.url, stage
            FROM jobs JOIN companies ON company=slug
            WHERE stage != 'location' ORDER BY name, title, id""").fetchall()
    results = []
    for job in jobs:
        if job["name"] not in companies:
            continue
        decision = "old_exclusion"
        if job["stage"] == "keep":
            decision = route(job["title"], json.loads(job["departments"]))
        selected = decision in ("department", "title")
        strict = selected and not OTHER_FUNCTION.search(job["title"])
        results.append(dict(job, route=decision, strict=strict, reference=job["url"] in urls))
    hits = [row for row in results if row["reference"]]
    if len(companies) != 27 or len(urls) != 183 or len(hits) != len(urls) or {r["url"] for r in hits} != urls:
        raise ValueError("Snapshot does not match the manual shortlist")
    return results


def summary(rows):
    groups = {
        "旧版": [r for r in rows if r["stage"] == "keep"],
        "仅部门": [r for r in rows if r["route"] == "department"],
        "部门或标题": [r for r in rows if r["route"] in ("department", "title")],
        "再排除明确职能": [r for r in rows if r["strict"]],
    }
    for label, group in groups.items():
        print(label, len(group), "命中参考清单", sum(r["reference"] for r in group))
    for row in rows:
        if row["reference"] and not row["strict"]:
            print(row["name"], row["title"])


if __name__ == "__main__":
    summary(replay())
