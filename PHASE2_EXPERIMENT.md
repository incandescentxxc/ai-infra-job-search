# Phase 2 · 39 家候选公司的粗筛回放

2026-12-22 UTC 单次快照。**美国地点初检后有 4,655 条，部门和标题共排除 508 条（10.9%），剩余 4,147 条待精筛。** 建议先给 Freehire 加一层可复核的 category 过滤。保留全部职级与管理方向。

[公司目录](company-tracker/phase2.json) · [抓取与粗筛脚本](tools/phase2.py) · [本地 SQLite](scrape_state/phase2/companies.sqlite) · [筛选规则](SCREENING.md)

## 哪一步起作用

| 来源 | 公司 | 读入 | 美国初检通过 | 部门排除 | 标题再排除 | 待精筛 | 粗筛排除率 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Ashby | 16 | 870 | 776 | 95 | 68 | 613 | 21.0% |
| Greenhouse | 5 | 562 | 498 | 75 | 57 | 366 | 26.5% |
| Freehire | 18 | 3,435 | 3,381 | 0 | 213 | 3,168 | 6.3% |
| 合计 | 39 | 4,867 | 4,655 | 170 | 338 | 4,147 | 10.9% |

部门规则先执行。170 条部门排除中，14 条也会命中标题，部门独立多排除了 156 条。标题排除最多的是 Product Manager（120）、Security Engineer（58）、Account Executive（48）及 Site Reliability Engineer（31）。

- 官方招聘板按公开在列岗位取全量，Freehire 按 company_slug、countries=us 和近 30 天翻页。来源覆盖和公司构成不同，不能据此比较平台质量。各公司快照记录数与当时接口报告数量相符。
- 地点初检剔除 212 条海外或待确认记录。Ashby 读主次地点及国家，Greenhouse 依据地点文字，Freehire 结合国家标签与已观察到的地点冲突。存在模糊城市、远程资格与错误标签，尚未逐一核实 JD。
- 使用来源岗位 ID 去重。4,147 条保留记录按公司、标题和地点合并后有 3,912 组。同名招聘可能对应不同编制，数据库保留原始 ID。尚未运行付费模型，也没有人工真值，排除率仅衡量送入精筛的记录量变化。
- 标题含 Staff 的 228 条保留记录包含 MTS，另有 54 条保留标题含 Engineering Manager。例如 Cerebras 的 Staff Software Engineer, GPU Inference 与 Inferact 的 Engineering Manager 均通过。Staff Product Manager, AI Inference 因产品职能排除。

## 同一份数据上的备选方案

固定当前保留集，每行单独模拟，仅作用于 Freehire。缺失字段继续保留。

| 方案 | 额外排除 | 全部待精筛 | 总排除率 |
|---|---:|---:|---:|
| 当前部门 + 标题 | 0 | 4,147 | 10.9% |
| 再排除明确业务 category | 332 | 3,815 | 18.0% |
| 再排除 is_tech = non_tech | 588 | 3,559 | 23.5% |
| 以上两项取并集 | 618 | 3,529 | 24.2% |

**建议先复核 category。** 332 条包括 sales 151、marketing 86、finance 63、legal 25、recruiting 7。另检查 accounting 和 human_resources，本轮没有新增命中。样例包括 Inworld AI 的 Sales Development Representative / Manager。也会拦到 Systems Engineer, Marketing Cloud Engagement 等边界职位，应抽查完整职责。

**暂缓把 non_tech 作为硬条件。** Apple 的 Graphics (GPU) Driver Development Engineer、AMD 的 Data Center GPU Board Power Validation Engineer 都带此标签。Freehire 通过标题筛选的 3,168 条中还有 970 条缺少技术标签。现有部门规则也有漏网项，例如 Accounting and Treasury 的 18 条记录没有命中完整名称 Accounting。

**大公司值得单独做下一轮对照。** Oracle、Apple、IBM、Microsoft 共留下 2,234 条，占全部待精筛的 53.9%。优先用这四家比较限定技术关键词与全量列表，抽查宽搜独有岗位后决定是否收窄。本轮为了测量粗筛，保留了大公司全量基线。

## 按公司查看

最后两列均相对当前保留集独立计算，存在重叠。零表示没有新增命中或来源未提供该字段。

| 公司 | 来源 | 读入 | 美国 | 部门排除 | 标题排除 | 待精筛 | category 可再排 | non_tech 可再排 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Oracle | freehire | 651 | 650 | 0 | 47 | 603 | 63 | 120 |
| Apple | freehire | 612 | 609 | 0 | 35 | 574 | 31 | 89 |
| IBM | freehire | 573 | 558 | 0 | 15 | 543 | 17 | 53 |
| Microsoft | freehire | 574 | 568 | 0 | 54 | 514 | 62 | 98 |
| Salesforce | freehire | 304 | 300 | 0 | 41 | 259 | 47 | 47 |
| TikTok | freehire | 269 | 269 | 0 | 11 | 258 | 75 | 83 |
| CoreWeave | greenhouse | 334 | 328 | 66 | 35 | 227 | 0 | 0 |
| Intel | freehire | 204 | 180 | 0 | 3 | 177 | 10 | 37 |
| Crusoe | ashby | 236 | 225 | 44 | 16 | 165 | 0 | 0 |
| Qualcomm | freehire | 141 | 140 | 0 | 4 | 136 | 14 | 30 |
| Etched | ashby | 128 | 122 | 12 | 2 | 108 | 0 | 0 |
| Cerebras | ashby | 108 | 101 | 0 | 8 | 93 | 0 | 0 |
| Tenstorrent | greenhouse | 139 | 87 | 0 | 8 | 79 | 0 | 0 |
| IREN | freehire | 54 | 54 | 0 | 2 | 52 | 2 | 12 |
| MatX | ashby | 55 | 52 | 0 | 5 | 47 | 0 | 0 |
| TensorWave | ashby | 47 | 47 | 13 | 0 | 34 | 0 | 0 |
| Snorkel AI | greenhouse | 41 | 41 | 0 | 8 | 33 | 0 | 0 |
| Reflection | ashby | 40 | 40 | 5 | 3 | 32 | 0 | 0 |
| NormalComputing | ashby | 32 | 32 | 0 | 1 | 31 | 0 | 0 |
| DensityAI | greenhouse | 32 | 32 | 6 | 1 | 25 | 0 | 0 |
| Inferact | ashby | 38 | 28 | 4 | 3 | 21 | 0 | 0 |
| GMI Cloud | ashby | 60 | 35 | 7 | 9 | 19 | 0 | 0 |
| OpenRouter | ashby | 29 | 28 | 1 | 10 | 17 | 0 | 0 |
| Prior Labs | ashby | 27 | 20 | 0 | 6 | 14 | 0 | 0 |
| Groq | freehire | 11 | 11 | 0 | 0 | 11 | 3 | 3 |
| The San Francisco Compute Company | ashby | 15 | 15 | 1 | 3 | 11 | 0 | 0 |
| Vultr | freehire | 10 | 10 | 0 | 0 | 10 | 2 | 7 |
| AMD | freehire | 9 | 9 | 0 | 0 | 9 | 1 | 3 |
| adaption | ashby | 10 | 10 | 2 | 0 | 8 | 0 | 0 |
| Tencent | freehire | 8 | 8 | 0 | 0 | 8 | 3 | 4 |
| Axelera AI | ashby | 28 | 6 | 0 | 0 | 6 | 0 | 0 |
| PaleBlueDot AI | freehire | 6 | 6 | 0 | 0 | 6 | 1 | 1 |
| Parasail | ashby | 12 | 10 | 4 | 2 | 4 | 0 | 0 |
| Bretton AI | ashby | 5 | 5 | 2 | 0 | 3 | 0 | 0 |
| Inworld AI | freehire | 3 | 3 | 0 | 0 | 3 | 1 | 1 |
| Velaura AI | freehire | 3 | 3 | 0 | 0 | 3 | 0 | 0 |
| ScaleDown | freehire | 2 | 2 | 0 | 0 | 2 | 0 | 0 |
| true foundry | greenhouse | 16 | 10 | 3 | 5 | 2 | 0 | 0 |
| AI21 Labs | freehire | 1 | 1 | 0 | 1 | 0 | 0 | 0 |

## 在本地复核

数据库和原始响应都在 Git 忽略的 scrape_state/phase2/。companies 保存来源 URL、抓取时间和平台总数，jobs 保存标题、地点、部门、链接、筛选结论及原因。原始 JD 可按公司 slug 和岗位 ID 回查同目录 JSON。数据库是可重建的实验快照，刷新会替换本轮数据。

```sh
# 使用本地快照复算
python3 tools/phase2.py
# 重新联网抓取并重建
python3 tools/phase2.py --fetch
# 查看按公司汇总
sqlite3 -header -column scrape_state/phase2/companies.sqlite 'SELECT * FROM screening_summary ORDER BY kept DESC;'
```
