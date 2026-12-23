# 公司发现调研

最新结果见 [Phase 1 美国市场 43 组查询对照](PHASE1_EXPERIMENT.md)，包含按公司去重、训练与推理相关性估计、Triton 翻页实验和 24 家种子公司逐一核对。

## 当前范围 · 仅美国

项目所有 Freehire 查询传 `countries=us`（CLI 用 `--country us`），保留全部职级。实测 LLM inference + vllm、7 天返回总数 46，首屏 25 条均有 us 标签，其中两条地点为 Raanana, Israel 和 Remote, CANADA。核实雇主明确允许在美国工作后才展示，地点冲突或远程范围不明确时标记待核实。以下全球数据用于回顾早期实验。

## 首轮试跑 · 2026-12-22

用 Freehire API 做公司发现，全球、近 7 天，每组只读前两页，每页 25 条。12 次请求共返回 300 条，按 `public_slug` 去重后有 200 条职位记录、157 个 `company_slug`。与 24 家名单初步比对，Meta、NVIDIA、Nebius、Red Hat 已在名单，Amazon 和 DeepMind 暂按 AWS、Google 同集团处理。余下 151 个标识仍含中介、别名和无关公司，不能直接加入追踪名单。

| 查询 | 宽搜总数 → 限技能后 | 前 50 条公司标识数（宽 / 窄） | 前 50 条标题命中数（宽 / 窄） |
|---|---:|---:|---:|
| LLM inference + vllm | 8,522 → 246 | 41 / 38 | 31 / 30 |
| model serving + vllm | 69,687 → 305 | 46 / 47 | 10 / 11 |
| GPU kernel + cuda | 1,504 → 246 | 42 / 39 | 12 / 9 |

标题命中按包含 inference、serving、kernel 或 GPU perf 统计，只作检索信号。宽搜覆盖 118 个公司标识，技能组覆盖 108 个，交集 69 个。受分页和排序影响，技能组额外带来 39 个标识，其中有 Inferact。宽搜独有 49 个。建议保留两路，技能标签用于补充发现。原始响应及查询 URL 保存在本机 `scrape_state/discovery-trial/`。

### 回到官方招聘板核验

针对两个样本，从 Freehire 的 Ashby `external_id` 提取招聘板名和岗位 UUID，核对官方列表中的完整 ID 和公开展示状态。两家公司均在原名单之外。这里只抽查了可直接解析的样本，无法据此估计整体有效率。

| 公司 | 官方列表中确认的岗位 | 发现方式 |
|---|---|---|
| [Inferact](https://jobs.ashbyhq.com/inferact) | [Member of Technical Staff, Post-Training Infrastructure](https://jobs.ashbyhq.com/inferact/cd7571a3-4c85-4321-aaa0-e9c3134e8b3c) | 仅技能组命中该公司。标题没有 inference，按标题强制匹配会漏掉 |
| [Cerebras](https://jobs.ashbyhq.com/cerebras) | [ML Algorithm Mapping and Performance Engineer, Core ML](https://jobs.ashbyhq.com/cerebras/fe581188-2bc1-4fce-856d-2df0936a7f56) | 两组都命中该公司 |

下一批待核验的公司包括 Majestic Labs、Inworld AI 和 Opera。公司发现阶段保留有相关招聘信号的雇主，即使某一职位因职级不符合个人偏好而被排除。

**建议先试 Freehire 发现公司，回雇主官网确认，再按公司追踪官方招聘板。** 每周人工补看 YC 和 a16z。LinkedIn 保留为人工补漏渠道。第一轮验证重点是新增了多少家有目标岗位的公司、多久发现、能否稳定拿到官方 JD。

## Freehire 能否承担每日发现

2026-12-22 约 18:13 UTC，运行仓库 CLI 并直接请求同一公开接口，未带密钥。固定查询 `LLM inference`，每组取第一页 25 条，按公司名称去重。总数取自服务端 `meta.total`，仅用于比较检索范围。标题包含 inference 是方便复核的粗略信号，相关性仍需读 JD。[原始查询示例](https://freehire.me/api/v1/agent/jobs/search?q=LLM%20inference&limit=25&posted_within_days=7&skills=vllm) · [CLI 参数映射](.agents/skills/freehire-search/cli/src/commands/search.ts)

| 查询附加条件 | API 报告总数 | 首屏公司名数 | 首屏标题含 inference |
|---|---:|---:|---:|
| 无 | 78,069 | 22 | 25/25 |
| 近 7 天 | 8,490 | 22 | 20/25 |
| 近 1 天 | 1,019 | 22 | 1/25 |
| 近 7 天 + skills=vllm | 246 | 21 | 19/25 |
| 近 7 天 + countries=us | 2,613 | 21 | 12/25 |
| 近 7 天 + work_mode=remote | 1,049 | 19 | 7/25 |

**筛选效果。** 在 7 天窗口内，vLLM 标签把总数缩小了 97.1%，首屏仍覆盖 21 个公司名。只看一天时，首屏标题命中率明显下降。两种现象都需要跨日验证。先并行保留宽查询和技能查询，比较双方独有的有效雇主。本次历史实验早于美国限定。

**限流。** 一次 HTTP 200 响应的头部为 `x-ratelimit-limit=300`、`remaining=299`、`reset=60`（后两项同前缀）。按这一观察做容量预估，配额作用范围、长期额度及服务保障尚未确认。先串行，每天 3 个关键词 × 2 组 × 最多 2 页，即最多 12 次列表请求，另计重试和官网核验。遇到 429 按响应提示等待，重复失败时记录缺口。[请求示例](https://freehire.me/api/v1/agent/jobs/search?q=LLM%20inference&limit=1&semantic_ratio=0&include_description=false) · [重试实现](.agents/skills/freehire-search/cli/src/helpers.ts)

**新鲜度。** 近一天首屏最新的 `posted_at` 为 17:20 UTC，距查询约 53 分钟。另查近 7 天加 vLLM 的 25 条记录，`created_at − posted_at` 中位数为 0，最大约 130 小时，另有一条创建时间早于标注发布时间约 106 天。日期可能因重发或字段口径而变化，无法从这次快照确定收录延迟。[时间字段样本查询](https://freehire.me/api/v1/agent/jobs/search?q=LLM%20inference&limit=25&posted_within_days=7&skills=vllm&include_description=true&description_format=markdown&semantic_ratio=0)

**接入前要修的两个问题。**

1. 六组首屏的 `url` 都为空。加 vLLM 的复查中 25 条均有 `apply_url`，样本包含 Freehire 跳转链接。当前 CLI 的搜索结果丢掉了 `source`、`external_id` 和 `apply_url`，现有流程靠 URL 域名识别 ATS 会失败。应保留这些字段，以公司名和官网交叉核验招聘板；验证前只列为候选。禁止用空 URL 去重。[结果映射](.agents/skills/freehire-search/cli/src/helpers.ts) · [现有解析流程](.claude/commands/search-roles.md)
2. 原始响应在 `meta.ignored_params` 中列出 `semantic_ratio` 和 `include_description`。CLI 输出未显示此警告。不能依靠它们保证纯关键词排序或降低网络传输量。应透传警告，分别检查字段与响应体积。[原始响应示例](https://freehire.me/api/v1/agent/jobs/search?q=LLM%20inference&limit=1&semantic_ratio=0&include_description=false) · [CLI 输出](.agents/skills/freehire-search/cli/src/commands/search.ts)

当前美国版命令（与上表历史全球范围不同）：

```sh
bun run .agents/skills/freehire-search/cli/src/cli.ts search --country us -q "LLM inference" --jobage 7 --skill vllm --limit 25 --no-description
curl -i 'https://freehire.me/api/v1/agent/jobs/search?countries=us&q=LLM%20inference&posted_within_days=7&skills=vllm&limit=25&include_description=false&semantic_ratio=0'
```

## 发现公司后怎样追踪

从雇主官网确认招聘板标识后，每天读取一次公开岗位列表。下列文档没有给出可依赖的跨公司搜索、按技术栈检索或固定同步时限。先对每个已确认的招聘板发一次列表请求，记录响应状态，失败时保留上次结果。

| 来源 | 如何读取 | 可以怎样过滤 |
|---|---|---|
| [Greenhouse Job Board](https://docs.greenhouse.io/job-board.html) | `GET /v1/boards/{board_token}/jobs?content=true`，公开 GET 免认证 | content 用于返回正文和部门。客户端可读 departments、title、location，updated_at 记录更新时间 |
| [Ashby Job Postings](https://developers.ashbyhq.com/docs/public-job-posting-api) | `GET /posting-api/job-board/{name}`，可选 includeCompensation | 只展示 isListed 为真的岗位。客户端读取 department、title、workplaceType 等；publishedAt 表示最近发布 |

## 哪些来源值得每周查看

第一版只需维护两个书签。用 YC 找新团队，用 a16z 找已有招聘信号的团队。下列频率是建议的查看节奏，页面上的批次、招聘标记和相对时间均无法证明同步延迟。

### YC · 最近两个批次，每周一次

1. 打开 [Startup Directory](https://www.ycombinator.com/companies)，选择最近两个公开批次，先勾选 Is Hiring，分别搜 `inference`、`GPU`、`serving`。每月去掉招聘条件再查一次，补看尚未发布岗位的团队。[官方筛选说明](https://www.ycombinator.com/blog/the-yc-directory/)
2. 从 [Infrastructure](https://www.ycombinator.com/companies/industry/infrastructure) 和 [Developer Tools](https://www.ycombinator.com/companies/industry/developer-tools) 补看遗漏。比如从 [RunAnywhere](https://www.ycombinator.com/companies/runanywhere) 的推理研究介绍进入公司官网，核实招聘页和岗位职责。只有产品介绍时保留为候选。
3. YC 目录覆盖公开亮相的公司。批次代表参加 YC 的时间，未查到目录更新时限承诺。YC 条款限制未经授权的抓取和数据挖掘，因此采用人工浏览，在雇主官网独立核实并录入招聘入口。[YC 目录范围](https://www.ycombinator.com/blog/the-yc-directory/) · [使用条款](https://www.ycombinator.com/legal)

### a16z · 投资组合招聘页，每周一次

打开 [All Portfolio Jobs](https://jobs.a16z.com/jobs)，用 Posted 选覆盖上次查看以来的时间范围，分别在标题搜 `Inference`、`GPU`、`ML Infrastructure`。再清空标题，选 Focus Areas 中的 Infra，优先浏览早期 Company Stage，补看标题只有 Software Engineer 的团队。点击 Apply 跟到雇主招聘页，按官网域名与已追踪公司去重。

页面可见职位发布时间、公司阶段和申请链接，申请入口可能指向 Ashby、Greenhouse 或自建站。页面显示的时间无法说明招聘信息多久同步一次。本次未确认面向求职者的批量读取 API、配额或更新承诺，先做人工补充。[a16z 招聘页](https://jobs.a16z.com/jobs)

### LinkedIn · 仅用于人工补漏

仓库 CLI 解析访客页面 HTML，支持关键词、地点、时间窗和办公方式，按每页 10 条计算偏移，`--limit` 在本地截断。分钟级时间参数只控制查询窗口，无法保证分钟级收录。LinkedIn 用户协议第 8.2 节限制脚本抓取与自动访问，建议用站内搜索人工发现雇主，后续直接跟踪官网。每日任务无需依赖此 CLI。[本地实现](.agents/skills/linkedin-search/cli/src/commands/search.ts) · [LinkedIn 用户协议](https://www.linkedin.com/legal/user-agreement)

## 一周验证方案

- 每日固定使用 countries=us 查询 LLM inference、model serving、GPU kernel，各跑近 7 天宽查询和加相关技能的窄查询。每组每天最多两页，记录总数、已读页数、忽略参数及失败次数。若一直只看前两页，须报告截断。
- 从已有名单选已验证的 Ashby 和 Greenhouse 公司作对照。用官方岗位 ID 或核实后的链接匹配，同步记录官网首次可见、聚合站首次命中和系统首次发现。将已知公司限定查询与跨公司关键词查询分开统计。
- 对官网观察期内新增的目标岗位，统计 24/48 小时内被发现的比例、双方首次观测时间差和未命中数量。每天采样一次，时间差只精确到采样间隔。观察期结束前不足 48 小时的岗位单列。分页截断、关键词漏检和未收录应分别排查。
- 按来源汇总去重后新增的官网已验证公司、带目标岗位的公司、每家所需请求数和人工分钟数。若窄查询持续漏掉合适雇主，保留宽查询；若无法稳定回到官网，先修复链接解析再扩大查询量。
