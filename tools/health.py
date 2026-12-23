"""Validate the daily export and report public operational metrics."""
from collections import Counter
from datetime import date
from pathlib import Path
import json
import os

from daily import DAILY, catalog, luna
from model_cache import FILE
from scheduled import report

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
for key in added["luna"]:
    usage = json.loads((luna.OUTPUT / (key + ".json")).read_text())["usage"]
    cost += (usage["input_tokens"] * 0.10 + usage["output_tokens"] * 0.50) / 1e6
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
reused = []
for model, filename in (("jev", "predictions.json"), ("luna", "comparison.json")):
    total = len(json.loads((DAILY / filename).read_text()))
    reused.append(total - len(added[model]))
jev_enabled = "是" if os.getenv("JEV_ENABLED") == "true" else "否"
luna_enabled = "是" if os.getenv("LUNA_ENABLED") == "true" else "否"
with history.open("a") as out:
    out.write(f"| [{feed['updated'][:16]}]({url}) | {trigger} | {count} | {issues or '—'} | "
              f"{len(feed['discoveryErrors'])} | {feed['pending']} | {len(added['jev'])} | "
              f"{len(added['luna'])} | {cost:.6f} | "
              f"{reused[0]} | {reused[1]} | {jev_enabled} | {luna_enabled} |\n")
summary = report(history.read_text(), date.fromisoformat(feed["updated"][:10]))
history.with_name("WEEK.md").write_text(summary)
print("\n" + summary)
