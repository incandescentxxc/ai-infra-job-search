"""Validate the daily export and report public operational metrics."""
from collections import Counter
from datetime import date
from pathlib import Path
import json
import os

from daily import DAILY, catalog
from model_cache import FILE
from scheduled import report
from source_map import report as source_report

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
if any(job.get("version") != "v7" for job in jobs if job["status"] == "open"):
    raise SystemExit("Non-V7 opening in published feed")
print("##", feed["updated"])
prior = json.loads(Path("published/feed.json").read_text())
new_companies = {c["slug"] for c in companies} - {c["slug"] for c in prior["companies"]}
print("New companies:", ", ".join(sorted(new_companies)) or "none")
print("Open records:", dict(Counter(j["fit"] for j in jobs if j["status"] == "open")))
print("\nSources:", dict(Counter(c["health"] for c in companies)))
print("\nCheck:", ", ".join(c["slug"] for c in companies if c["health"] in ("failed", "unverified")) or "none")
print("\nPending:", feed["pending"], "Discovery errors:", len(feed["discoveryErrors"]))
old = json.loads(Path("published/labels.json").read_text())
new = json.loads(FILE.read_text())
for model in new:
    print("\n", model, "cached:", len(old[model]), "new:", len(new[model].keys() - old[model].keys()))

# Price snapshot and limitations are documented in MODEL_COST.md.
added = {m: new[m].keys() - old[m].keys() for m in new}
jev_tokens = sum(new["jev"][k]["usage"]["input_tokens"] for k in added["jev"])
cost = jev_tokens * 0.042 / 1e6
print("Open roles by classifier:", dict(Counter(
    j.get("version", "legacy") for j in jobs if j["status"] == "open")))
print("Company types:", dict(Counter(c["company_type"] for c in companies)))
print(f"\nEstimated new API cost: USD {cost:.6f}")
history = Path("published/RUNS.md")
if not history.exists():
    history.write_text("""# Dashboard 更新记录

按 UTC 记录成功发布的批次。手动执行不计入连续七天定时运行。失败批次见 Actions。费用基于 MODEL_COST.md 的标准价和成功请求用量估算，不含重试。新增调用按唯一请求计数。

| 时间 | 触发 | 开放记录 | 异常或空来源 | 发现查询失败数 | 待精筛 | Jev 新增 | Luna 新增 | 估算美元 |
|---|---|---:|---|---:|---:|---:|---:|---:|
""")
run_id = os.environ.get("GITHUB_RUN_ID", "")
url = "https://github.com/incandescentxxc/ai-infra-job-search/actions/runs/" + run_id
trigger = os.environ.get("GITHUB_EVENT_NAME", "local")
issues = ", ".join(c["slug"] for c in companies if c["health"] in ("failed", "unverified"))
count = sum(j["status"] == "open" for j in jobs)
# Extend earlier ledger rows without guessing their cache counts or settings.
ledger = history.read_text()
if "Jev 复用" not in ledger:
    columns = " Jev 复用 | Luna 复用 | Jev 启用 | Luna 启用 |"
    lines = []
    for line in ledger.splitlines():
        if line.startswith("| 时间"):
            line += columns
        elif line.startswith("|---"):
            line += "---:|---:|---|---|"
        elif line.startswith("| ["):
            line += " — |" * 4
        lines.append(line)
    history.write_text("\n".join(lines) + "\n")
reused = len(json.loads((DAILY / "predictions.json").read_text())) - len(added["jev"])
jev_enabled = "是" if os.getenv("JEV_ENABLED") == "true" else "否"

with history.open("a") as out:
    out.write(f"| [{feed['updated'][:16]}]({url}) | {trigger} | {count} | {issues or '—'} | "
              f"{len(feed['discoveryErrors'])} | {feed['pending']} | {len(added['jev'])} | "
              f"0 | {cost:.6f} | "
              f"{reused} | 0 | {jev_enabled} | 否 |\n")
summary = report(history.read_text(), date.fromisoformat(feed["updated"][:10]))
history.with_name("WEEK.md").write_text(summary)
print("\n" + summary)

print("\n" + source_report(companies))
