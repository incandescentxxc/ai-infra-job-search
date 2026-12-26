# Dashboard 技术文档

## 运行边界

Python 任务从公司配置和公开职位源建立快照，先筛美国岗位，再按业务方向分类。列表读取职位摘要，打开详情时通过同源服务读取原始 JD。浏览器不持有模型凭据。

## 数据与恢复

以来源、公司和岗位 ID 定位记录，以输入内容及模型配置决定是否重算。查询不完整时保留上次成功数据并标明来源状态。只在完整招聘板快照中确认岗位消失。部署摘要排除密钥、完整 JD、个人标注和未处理的接口响应。模型只接收公开岗位信息，分歧和内容不足都要可见。

## 验收

执行计划列出每批检查。开发时保留本地实验数据，日更任务要求同一输入重复运行不重复分类。所有时间以 UTC 持久化，界面按浏览器时区呈现。

## 采集和复核

Python 3.11+ 和 curl，无第三方 Python 依赖。入口为 `python3 tools/daily.py`。默认只回放本地快照。加 `--fetch` 刷新公司列表与美国岗位，`--jev N` 限制本次新增模型请求量。设置环境变量 TYPESAFE_API_KEY 和 OPENAI_API_KEY，或使用本机 .env.local。默认零次付费调用。

- 公司集合来自 track_list.json 的 active 项和 phase2.json 的实验公司。每次对 Freehire 执行美国近七天的关键词及 vLLM 技能查询。新公司进入独立候选池，验证后才写进配置。
- 招聘来源由 [公司映射](company-tracker/sources.csv) 和自动入库的 registry.json 决定。Freehire 默认限定美国近 30 天，翻页读取。快照和 SQLite 在 scrape_state/phase2/。空的聚合搜索结果不能证明公司停止招聘。
- 小公司按工程部门或技术标题筛选。大型企业增加专项标题和 JD 技术词召回。无职级排除。日更使用 tools/jev_v7.json，一次 JEV 请求共享职位与公司信息，分别问是否高匹配和是否相关。两项均为是时高匹配，仅相关为是时相关，均否时排除。仅高匹配为是时进入人工复核。日更不调用 Luna，历史实验可以单独回放。缓存按请求内容寻址。实验脚本保留离线回放入口，日更输出在 daily/ 子目录。

## 增量导出

依次运行 `python3 tools/daily.py`、`python3 tools/feed.py`，输出 daily/feed.json。首见时间采用公司快照时间，重新开放时重新计算。详情变动且未重新分类时标记待核实。相同公司、标题和正文生成同一 signature，供界面合并地点。只有完整、同源的招聘板才确认下线，部分结果显示未确认。

跨运行器可先在 daily/ 放入上次的 feed.json 和 labels.json，再运行 `python3 tools/model_cache.py --restore`。导出后运行 `python3 tools/model_cache.py` 保存分类缓存。缓存只保留请求摘要、标签、置信度、输入量、复核理由和证据验证状态。公开分支不可存放原始响应、完整 JD 或个人反馈。

## 浏览器

页面优先读 dashboard-data 分支，失败时回退到部署快照并提醒。相同公司、标题、正文和结论的开放职位合并。roles.js 在前端归并职级，管理岗优先。城市从原始地点提取并合并常用别名，无法识别时保留原地点。选择多个城市时任意一个符合即可。

站点源码目录放入 dashboard/、feed.json 和 boards.json。boards.json 按 tools/daily.py 的 catalog() 以 slug 为键，仅保留各公司的 ashby 和 greenhouse 标识。运行 node dashboard/build.mjs，使用 Sites Worker ESM 模板打包 worker/index.js。/description 只访问指定来源的公开接口，浏览器仅保留文本和基本排版，失败时保留原始链接。完整 JD 不写到公开分支。运行 node --test tests/roles.test.cjs 验证职级与地点。

## 生产环境

- 前端和详情服务由私有 Sites 部署。公开 GitHub 仓库的独立 dashboard-data 分支仅持久化公开招聘摘要 feed.json 与脱敏分类缓存 labels.json。修改前端后需重新发布站点。日常数据更新无需重新部署。
- [Dashboard refresh](https://github.com/incandescentxxc/ai-infra-job-search/actions/workflows/dashboard.yml) 每天 12:17 UTC 触发，也可在 main 手动运行。并发限制为一次，45 分钟超时。写入前检查来源、ID 和申请链接。任务中断时沿用上次成功的数据。单个来源失败会显示未确认。
- 仓库 Secrets 中配置 TYPESAFE_API_KEY 时，每轮最多新增 500 个 JEV 分类请求，网络重试另计。未配置的服务只读旧缓存，新岗位待精筛，复核不足显示待确认。以 Actions 每次运行摘要追踪覆盖、缓存增量和积压，费用以服务商账单为准。

## 运行验收

Freehire 共用进程锁，每次请求前等待 1.1 秒，遇到限流由 curl 退避重试，最多重试 4 次。招聘板保持并行。每轮成功发布同步追加 dashboard-data/RUNS.md，失败运行查看 Actions 日志。估算依据 MODEL_COST.md 的标准价格，只统计本轮成功写入的新请求。手动运行验证链路，连续七天验收只统计不同 UTC 日期的定时任务。

上线核对时，运行记录的开放数按来源 ID 统计，界面会再合并多地点。2026-12-23 第二轮手动更新两者相差 5 条。排查时先核对 feed.json 的 updated 字段，再比较同一时点和同一筛选范围的数据。

## 共享招聘板

xAI 使用 [SpaceX 招聘板](https://job-boards.greenhouse.io/spacex) 的 Greenhouse 接口，显示名为 xAI / SpaceXSI。保留 xai 标识，仅当 metadata 中 Program 明确包含 SpaceXSI 才进入后续筛选。多个项目共用的岗位可保留。无匹配时尝试 Freehire，空结果不能触发批量关闭。Cursor 保持独立，不能因为正文提到产品名就把其他公司的职位计入。

## 连续七天报告

每轮成功发布时，tools/health.py 将运行记录和 WEEK.md 一起提交到 dashboard-data。tools/scheduled.py 按 UTC 发布日期分组，只计 schedule，同一天保留最后一次。当天尚无定时发布时统计到前一天。失败或缺失的批次需查 Actions，连续天数不代表模型质量或公司覆盖。复用量为本轮已判断记录数减新增唯一请求数，包含同一轮重复输入。模型启用列来自工作流是否启用了对应额度，不显示凭据。历史缺失的字段以破折号标注。

普通看板仅呈现开放且高匹配的职位，用户可加入相关职位。该显示规则在今日、所有职位、公司计数与钻取之间保持一致。公开摘要仍包含机器复核结果，前端过滤不构成权限控制。开发者的人工标签及 JD 样本必须独立存储。

## 开发者数据边界

tools/review.py 在本机 127.0.0.1:8770 单独提供 tools/review.html，校验 Host 和写请求的 Origin。该页面、人工标签和完整 JD 不随用户站点发布。适合个人可信机器，无多用户身份系统。SQLite 与 JSONL 置于 Git 忽略目录。tools/evaluate.py 冻结人工标签和独立输入，按 ID 离线计分。详见 [标注与评测指南](EVALUATION.md)。

rankCities 按当前范围内去重岗位量降序，同数按字母顺序。计算时忽略城市本身的选择，避免多选时列表跳动。matchesTier 仅在单选 Management 时排除未注明职级的岗位。没有把未注明职级改写为某个已知级别。

公司下拉框根据日期、关键词、职级、城市和匹配范围计算可选公司，不受当前选中公司限制。若原选择已无匹配职位则回到所有公司。追踪公司页保留完整来源清单，零岗位行不能跳转。

## 自动入库

dashboard-data/registry.json 与 feed.json 同步提交。手工配置和暂停名单优先。按 slug、名称、板标识去重。每轮从近 14 天候选中优先验证技术标题和多查询命中的最多 24 家，检查 Freehire 跳转目标，仅读取允许的官方板。核对该岗位 ID 和美国地点后，最多试筛 4 家，每家最多追加 12 条技术相关 JD，沿用全局推理限额。未通过者间隔 3 天再验证。至少一个最终 strong_fit 才入库，本轮已判的岗位当日展示，其余在下一轮进入常规抓取。临时失败或岗位下线不会删除已入库雇主。手工停用时可把对应 slug 写入 track_list.json 并设非 active 状态。新公司在详情服务中按线上摘要核对 ID 和招聘板。注册表仅保存公开线索和状态，不含 JD。

## 增量收件

日更在独立临时目录按指纹提取同版待复核 JD。tools/review_sync.py publish 使用 OpenSSL CMS、AES-256-GCM 和公开收件证书，将新样本压缩加密到 dashboard-data/review/。index.json 只记录密文摘要和公开岗位指纹。此目录的历史批次支持关机补收。禁止提交私钥、明文 JD 和标签。首次上线归档当前待确认记录，缺失同版原文会记录警告。

本机运行 tools/review_sync.py sync，通过固定的公开 GitHub 数据地址读取索引，只下载存在缺口的批次。先核对密文摘要、解密结果、ID 和分组，最后在文件锁内原子替换候选文件。手工 prepare 和自动导入共用锁。已有 ID、labels.sqlite 和冻结版本不改写。同步不调用付费 API。私钥位于 scrape_state/phase2/review/recipient.key，需安全备份，丢失后无法解密历史批次。勿把它提交或复制到 GitHub Secrets。

在持有密钥的 Mac 上运行 python3 -B tools/install_sync.py，再执行以下命令加载或检查任务。每个用户会话启动时和每小时执行一次，无需开启浏览器。停止可使用最后一条命令，彻底移除时还需移走对应 plist。

```sh
launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.infrascout.review-sync.plist
launchctl print gui/$(id -u)/com.infrascout.review-sync
launchctl bootout gui/$(id -u)/com.infrascout.review-sync
```

本地日志 sync.log、sync.err、最近成功状态 sync.json 均在标注库目录。已打开的页面每分钟检查新增数量，保存未提交的选择后刷新即可看到新条目。

Jev 将全栈或产品工程职责判为高匹配或相关时，触发定向 Luna 复核。补充提示只影响这类请求，要求引用岗位本身承担的职责。缺少可验证的原文引证或两次判断有分歧时进入开发者队列。原始分类和用户标签分开保存。

## AI Infra Scout · Orbit 2.0

页面通过 orbit.js 的 Canvas 按页头尺寸绘制像素星空，构建时随 Worker 打包。正式看板从 feed.json 计算数量与更新时间。页面可见时每 30 分钟最多读取一次 version.json，比较与 feed.json 同批发布的 updated 字段。失败时等下一轮重试，快照标明来源，当前数据超过 36 小时才显示过期警告。

筛选条件写入 URL 片段，前进后退按历史还原。无片段时只读取本机城市和职级偏好。公司目录独立保存检索词，零结果时保留显式条件。

列表按公司、JD 指纹、状态和分类去重后计算首次发现与发布时间，均取最早有效日期。首次发现和刚发布都按滚动 24 小时统计。已读指纹仅存本机，切回页面发现新版本会提示手动应用。

阅读器沿用筛选顺序，打开时增加一项浏览历史，切换只替换同一项。返回依据最后阅读位置恢复页码与焦点。切换和关闭撤销旧请求，缓存按 JD 指纹复用，正文失败时可重试。

品牌图标来自各公司网站图标（通过 Google S2 获取），域名记录在 dashboard/logos/domains.json。构建后从同源路径加载，缺图回退缩写。新增图标采用公司 slug 命名。

详情抽屉按来源还原段落、标题和项目符号。Ashby 优先使用结构化正文，Greenhouse 解码一次，所有来源只从惰性模板读取文字，再以固定标签重建。跳转按钮仅指向原文存在的明确章节。


## V7 迁移与公司评估

公司类型优先参考 company-tracker/company_types.json，未明确分类时保留 unknown。新公司发现时从招聘简介的明确主营业务语句提取类型，验证招聘板时可再次补充，跨批次保存在 registry.json。仅用公司名称、岗位和类型作为模型输入，不把岗位全文写入注册表。类别只为灰色岗位提供参考，入库仍要求高匹配。

切换版本时重新按请求摘要缓存。每轮最多 500 次新调用。未重算的未变更岗位沿用旧结果，数据源暂不可验证时沿用原有状态逻辑。运行摘要显示版本和待处理数。历史缓存保留，不再导入 Luna 文件或使用其输出做新决策。工作流不再注入 OpenAI 密钥。

日更入口为 daily.py，screening.py 负责候选构建、JEV 批处理和缓存，v7.py 管理模型输入与分类，feed.py 发布。旧版规则仅位于历史实验路径。手动 backfill_v7 对未命中缓存的候选放宽至 10000 个请求，常规定时任务仍为 500。无法取得现行快照或没有 V7 结果的历史记录标记为未确认，不进入公开在招列表。

## 集团内职位去重

每日任务在美国地点、部门、岗位筛选后，调用 tools/job_groups.py。company_group 默认等于公司 slug，Google 和 DeepMind、微软和 MAI、TikTok 和 ByteDance 分别共享集团。AWS 的相关别名保留在分组规则中，分组本身不会开启采集。

只在同一集团内比较。先按同一招聘系统的官方职位 ID，再按去掉已知追踪参数的具体申请链接，最后按规范化标题和完整 JD 相等匹配。FreeHire 的跳转链接及聚合站内部编号不作为官方证据。不会因为标题或城市相同就合并。多个来源相互匹配时归成一组，优先使用直连招聘板，其次官方来源，同等条件下优先较长的 JD，仍使用原 V7 请求缓存。

role_id 用于看板合并，不替代源记录 id 或用于标注的 signature。每个入口保留自己的开放状态、时间和申请地址。总列表只计一次，按公司筛选时只展示该入口的地点和链接。旧数据没有 role_id 时沿用原有公司与签名分组。跨来源的改写、截断和无法解析的聚合链接仍可能导致重复。相同模板也可能对应多份招聘需求，列表统计不代表实际招聘人数。

Netflix 使用 tools/netflix.py 分页读取官方美国职位列表，不限制发布日期。按职位 ID 读取官方页面的 JobPosting JSON-LD。列表重复、计数变化、有效详情不到九成时回退到 FreeHire 美国近 30 天结果。若部分详情不可用，标记 limited，缺席不视作关闭。只有完整、同源的官方快照可确认关闭。

## Netflix 与跨平台转载

Netflix 优先分页读取 Eightfold 美国岗位并校验职位页。官网采集失败时回退到 FreeHire，回退结果仅代表近期可见的岗位。

同一公司组内先匹配职位 ID、申请链接或相同标题与完整正文。对来自不同平台、规范化标题相同的记录，进一步比较正文中的连续五词片段。双方各需至少 120 个不同片段，交集覆盖较短一方至少 92%、较长一方至少 80%。相似度规则不直接合并两条官方记录，也不通过转载串联多个官方职位。模糊匹配有歧义时保留独立记录。不同地点使用相同模板仍可能造成误判。

同组共享一次 V7 判断，优先使用官网正文。看板按 role_id、开放状态和匹配等级合并展示，优先展示官网链接，保留各来源的申请记录与城市。

## 公司招聘平台映射

固定入口按 slug 查 company-tracker/sources.csv。新增固定公司时一起维护此表。自动入库公司使用 registry.json 中已验证的招聘板，无需再抄一遍。运行 python3 -m unittest discover 检查固定名单覆盖、重复项和招聘板地址。

- platform 和 url 记录发布目的地及核查入口。careers 表示只确定了招聘页面，unknown 表示未确认。不能单凭转载数量认定首选平台。
- evidence 标明依据。official 为招聘网站或公司招聘板，registry 为自动入库时验证的招聘板，posting-id 为从职位编号提取的候选地址，directory 为 YC 目录，shared-board 为共用招聘板，unresolved 待核实。
- connector 选择当前可用的采集器。Ashby 和 Greenhouse 从 URL 提取租户。direct 使用 public_boards.py 中已支持的公开页面和 Lever 租户，eightfold 目前只支持 Netflix。接入新平台时还要验证 dashboard/worker.mjs 能读取 JD。
- 每日 Actions 摘要的 Company sources 表和 feed.json 的 companies 区分首选平台、配置的采集器、实际来源和健康状态。首选采集失败或返回空列表时尝试 Freehire。每个入口采用首个可用结果，不拼接多个平台的数据。

Microsoft 主站和 Microsoft AI 分开采集。Modular 的官网当前指向 Qualcomm 的职位，未确认团队范围前不导入整个 Qualcomm 招聘板。Workday 的候选地址仍需验证具体租户和分页。平台已识别不代表采集完整。

## Workday

在 sources.csv 配置已验证的 Workday 租户 URL 和 workday 采集器。列表请求按招聘板返回的美国国家选项或明确标有 US 的地点筛选，按实际页长翻页，检查总数与路径唯一性。列表没有部门字段。仅当标题有可能通过现有粗筛时才请求 JD，包括大公司的工程标题与 AI 技术召回路径。

完整性针对美国索引和所有待筛 JD。快照 total 是索引条数，jobs 仅保存需要后续判断的记录。详情需验证美国地点、在招状态、职位编号与申请链接。遇到重定向、分页异常或候选详情缺失，放弃本轮该板结果并尝试 FreeHire。回退不确认旧职位关闭。每天重新读取候选 JD，Jev 仍按内容复用缓存。

站点构建从 feed.json 提取已启用的租户。新增 Workday 入口时同步重建站点。详情服务按公开职位 ID 查找申请地址，校验域名、招聘板路径与返回的职位编号。

### Workday 招聘板无法直连时的补充

Red Hat、Intel、NVIDIA 继续通过 FreeHire 获取美国岗位。仅对这三个入口取消服务端 30 天限制，分页读取并校验公司和记录数。保留近 30 天岗位。其他记录必须来自对应 Workday 租户、有 JD、未标记关闭，且 FreeHire 在过去 14 天内见过。14 天是本项目的经验阈值，兼顾本次样本中最长约 9 天的观察间隔与过期风险。上游最后看见职位的时间不能证明该职位仍接受申请。

扩展查询失败或分页重复时重试原 30 天窗口。覆盖状态仍为 limited，未出现的岗位不据此确认关闭。NVIDIA 的招聘前台还使用 Eightfold，本次仅扩展能够匹配 Workday 入口的旧记录。
