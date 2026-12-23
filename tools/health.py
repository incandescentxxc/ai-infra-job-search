"""Validate the daily export and report public operational metrics."""
from collections import Counter
from pathlib import Path
import json

from daily import DAILY, catalog
from model_cache import FILE

feed = json.loads((DAILY / "feed.json").read_text())
companies = feed["companies"]
jobs = feed["jobs"]
if {c["slug"] for c in companies} != {c["slug"] for c in catalog()}:
    raise SystemExit("Incomplete catalog")
if not any(c["health"] == "ok" for c in companies):
    raise SystemExit("No verified boards")
if len(jobs) != len({j["id"] for j in jobs}):
    raise SystemExit("Duplicate job ID")
if any(not j["url"].startswith("https://") for j in jobs):
    raise SystemExit("Invalid application link")
print("##", feed["updated"])
print("Open records:", dict(Counter(j["fit"] for j in jobs if j["status"] == "open")))
print("\nSources:", dict(Counter(c["health"] for c in companies)))
print("\nCheck:", ", ".join(c["slug"] for c in companies if c["health"] in ("failed", "unverified")) or "none")
print("\nPending:", feed["pending"], "Discovery errors:", len(feed["discoveryErrors"]))
old = json.loads(Path("published/labels.json").read_text())
new = json.loads(FILE.read_text())
for model in new:
    print("\n", model, "cached:", len(old[model]), "new:", len(new[model].keys() - old[model].keys()))
