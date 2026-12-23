"""Summarize the most recent seven UTC publication dates from the run ledger."""
from datetime import date, timedelta
import re


def report(ledger, today):
    rows = {}
    for line in ledger.splitlines():
        match = re.match(r"^\| \[(\d{4}-\d\d-\d\d)T\d\d:\d\d\]\(https://github\.com/[^)]+/actions/runs/\d+\) \| schedule \|", line)
        if match:
            rows[date.fromisoformat(match[1])] = line
    end = today if today in rows else today - timedelta(days=1)
    days = [end - timedelta(days=i) for i in range(7)]
    streak = next((i for i, day in enumerate(days) if day not in rows), 7)
    header = [line for line in ledger.splitlines() if line.startswith(("| 时间 |", "|---"))]
    lines = [
        "# Dashboard 定时发布验收", "",
        f"截至 {end} UTC，连续定时发布 **{streak}/7 天**。", "",
        "仅统计已发布的 schedule 批次。同一天展示最后一次，手动执行不补缺失日期。"
        "缺失日期请对照 Actions 日志。连续发布不代表分类已启用或所有公司抓取成功。", "",
        *header,
    ]
    for day in reversed(days):
        lines.append(rows.get(day, f"| {day} | 无定时发布记录 |" + " — |" * (header[0].count("|") - 3)))
    return "\n".join(lines) + "\n"
