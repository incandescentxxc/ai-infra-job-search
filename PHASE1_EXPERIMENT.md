# Phase 1 · Freehire 美国公司发现实验

2026-12-22 · 美国 · 近 7 天 · 不限职级。四轮均在同一天运行，测试查询组合与分页。跨日稳定性仍需复测。

**建议每天先跑 6 次请求。** 分别搜 `inference`、`inference infrastructure`、`GPU cloud` 的前 50 条，再用 `skills=vllm` 无关键词翻完 3 页。这个组合覆盖 38 家初判相关公司，其中 27 家在原名单外，命中本次能找回的全部 11 家种子公司。需要扩展算力公司时加 `GPU cluster`。训练方向单独保留 `distributed training` 作观察组，以免优化种子命中率时忽略新训练团队。

## 结果怎么读

- 共 52 次 API 请求、43 组不同查询，返回 2,299 条记录，按 public_slug 归并为 1,168 个职位标识。美国地点初检后留 1,105 个，归并为约 665 个雇主名称。仍包括中介、别名和无关结果。
- 逐一浏览雇主名，结合业务知识和抽查 JD，保守标记 50 家相关公司，含 11 家种子和 39 家名单外公司。计入模型训练、推理平台、GPU 云和 AI 加速器企业；大型公司存在明确相关业务也计入。只调用模型的应用团队、中介、身份不明的公司暂不计入。文末列出纳入的公司，方便调整判断。
- **强标题信号**是上述相关公司中至少有一条岗位标题明确出现推理、模型服务、分布式训练、预训练或后训练、训练平台、GPU/AI 内核、AI 编译器、LLM 性能、基础模型等词的公司数。剔除明显市场、销售、产品经理、项目经理、安全及前线交付等标题，保留 Staff 和工程经理。共 14 家。此指标只供复核，不能替代 JD 精筛。
- 美国初检要求 countries 含 us，排除明确海外地点、空白地点以及仅写 Remote 等无法定位的记录。城市名仍可能有歧义，未逐条核验官网。DeepMind 归 Google，Modal 归 Modal Labs，Lambda Labs 归 Lambda，DatologyAI 归 Datology AI，2100 NVIDIA USA 归 NVIDIA。Annapurna Labs 或标题明确指向 AWS、Amazon Neuron 的 Amazon 记录计入 AWS，普通 Amazon 和 OpenAI Foundation 不算种子命中。
- 原始请求和响应位于本机 `scrape_state/phase1-us/`。表中链接可复查滚动窗口，结果随时间变化。每个关键词单独发请求，技能通过 skills 传入。[技能词表](https://freehire.me/api/v1/jobs/facets?countries=us&posted_within_days=7)

## 同等预算对比

每组只看首批最多 50 条。总量是 API 报告的原始记录数，公司数和后续列均为美国初检、归并后的样本。相关率 = 初判相关公司 / 样本公司。点击查询名查看请求。

| 关键词 | 技能 | API 总量 | 公司 | 相关 | 相关率 | 强标题信号 | 种子数及名称 |
|---|---|---:|---:|---:|---:|---:|---|
| [inference](https://freehire.me/api/v1/agent/jobs/search?q=inference&countries=us&posted_within_days=7&limit=50&offset=0) | — | 5916 | 34 | 19 | 56% | 11 | 5 AWS,Baseten,Meta,Modal Labs,NVIDIA |
| [inference infrastructure](https://freehire.me/api/v1/agent/jobs/search?q=inference+infrastructure&countries=us&posted_within_days=7&limit=50&offset=0) | — | 5916 | 36 | 18 | 50% | 7 | 5 AWS,Datology AI,Meta,Modal Labs,OpenAI |
| [inference engine](https://freehire.me/api/v1/agent/jobs/search?q=inference+engine&countries=us&posted_within_days=7&limit=50&offset=0) | — | 5916 | 37 | 15 | 41% | 4 | 3 AWS,Datology AI,NVIDIA |
| [仅技能](https://freehire.me/api/v1/agent/jobs/search?q=&countries=us&posted_within_days=7&limit=50&offset=0&skills=sglang) | sglang | 47 | 33 | 13 | 39% | 7 | 2 AWS,NVIDIA |
| [inference optimization](https://freehire.me/api/v1/agent/jobs/search?q=inference+optimization&countries=us&posted_within_days=7&limit=50&offset=0) | — | 5916 | 37 | 12 | 32% | 6 | 4 AWS,Meta,Nebius,OpenAI |
| [LLM inference](https://freehire.me/api/v1/agent/jobs/search?q=LLM+inference&countries=us&posted_within_days=7&limit=50&offset=0) | — | 2634 | 37 | 10 | 27% | 6 | 2 Modal Labs,NVIDIA |
| [GPU cloud](https://freehire.me/api/v1/agent/jobs/search?q=GPU+cloud&countries=us&posted_within_days=7&limit=50&offset=0) | — | 506 | 25 | 10 | 40% | 0 | 4 Google,Lambda,NVIDIA,Nebius |
| [LLM inference](https://freehire.me/api/v1/agent/jobs/search?q=LLM+inference&countries=us&posted_within_days=7&limit=50&offset=0&skills=vllm) | vllm | 46 | 37 | 9 | 24% | 5 | 1 NVIDIA |
| [GPU kernel](https://freehire.me/api/v1/agent/jobs/search?q=GPU+kernel&countries=us&posted_within_days=7&limit=50&offset=0) | — | 506 | 34 | 8 | 24% | 2 | 2 Meta,NVIDIA |
| [distributed training](https://freehire.me/api/v1/agent/jobs/search?q=distributed+training&countries=us&posted_within_days=7&limit=50&offset=0) | — | 7169 | 36 | 8 | 22% | 4 | 4 AWS,Datology AI,Google,Meta |
| [仅技能](https://freehire.me/api/v1/agent/jobs/search?q=&countries=us&posted_within_days=7&limit=50&offset=0&skills=vllm) | vllm | 122 | 38 | 8 | 21% | 4 | 0  |
| [vLLM](https://freehire.me/api/v1/agent/jobs/search?q=vLLM&countries=us&posted_within_days=7&limit=50&offset=0) | — | 47 | 35 | 8 | 23% | 4 | 2 NVIDIA,Red Hat |
| [GPU cluster](https://freehire.me/api/v1/agent/jobs/search?q=GPU+cluster&countries=us&posted_within_days=7&limit=50&offset=0) | — | 506 | 35 | 7 | 20% | 0 | 2 Baseten,Lambda |
| [model serving](https://freehire.me/api/v1/agent/jobs/search?q=model+serving&countries=us&posted_within_days=7&limit=50&offset=0&skills=vllm) | vllm | 95 | 41 | 6 | 15% | 1 | 2 NVIDIA,Red Hat |
| [GPU kernel](https://freehire.me/api/v1/agent/jobs/search?q=GPU+kernel&countries=us&posted_within_days=7&limit=50&offset=0&skills=cuda) | cuda | 80 | 30 | 6 | 20% | 2 | 1 NVIDIA |
| [model training](https://freehire.me/api/v1/agent/jobs/search?q=model+training&countries=us&posted_within_days=7&limit=50&offset=0&skills=triton) | triton | 55 | 34 | 6 | 18% | 2 | 3 AWS,Google,Meta |
| [model serving](https://freehire.me/api/v1/agent/jobs/search?q=model+serving&countries=us&posted_within_days=7&limit=50&offset=0&skills=triton) | triton | 55 | 34 | 6 | 18% | 2 | 3 AWS,Google,Meta |
| [仅技能](https://freehire.me/api/v1/agent/jobs/search?q=&countries=us&posted_within_days=7&limit=50&offset=0&skills=tensorrt) | tensorrt | 79 | 41 | 6 | 15% | 4 | 1 AWS |
| [仅技能](https://freehire.me/api/v1/agent/jobs/search?q=&countries=us&posted_within_days=7&limit=50&offset=0&skills=cuda) | cuda | 164 | 39 | 6 | 15% | 2 | 1 NVIDIA |
| [LLM training](https://freehire.me/api/v1/agent/jobs/search?q=LLM+training&countries=us&posted_within_days=7&limit=50&offset=0) | — | 2634 | 33 | 6 | 18% | 2 | 2 Google,NVIDIA |
| [foundation models](https://freehire.me/api/v1/agent/jobs/search?q=foundation+models&countries=us&posted_within_days=7&limit=50&offset=0) | — | 9352 | 28 | 6 | 21% | 3 | 2 Meta,NVIDIA |
| [model training](https://freehire.me/api/v1/agent/jobs/search?q=model+training&countries=us&posted_within_days=7&limit=50&offset=0&skills=pytorch) | pytorch | 517 | 34 | 5 | 15% | 2 | 2 Google,Meta |
| [AI infrastructure](https://freehire.me/api/v1/agent/jobs/search?q=AI+infrastructure&countries=us&posted_within_days=7&limit=50&offset=0) | — | 33886 | 39 | 5 | 13% | 0 | 1 NVIDIA |
| [LLM serving](https://freehire.me/api/v1/agent/jobs/search?q=LLM+serving&countries=us&posted_within_days=7&limit=50&offset=0) | — | 2634 | 38 | 5 | 13% | 2 | 2 AWS,NVIDIA |
| [GPU kernel](https://freehire.me/api/v1/agent/jobs/search?q=GPU+kernel&countries=us&posted_within_days=7&limit=50&offset=0&skills=triton) | triton | 30 | 22 | 4 | 18% | 2 | 1 Meta |
| [ML systems](https://freehire.me/api/v1/agent/jobs/search?q=ML+systems&countries=us&posted_within_days=7&limit=50&offset=0) | — | 2211 | 34 | 4 | 12% | 2 | 2 AWS,Meta |
| [SGLang](https://freehire.me/api/v1/agent/jobs/search?q=SGLang&countries=us&posted_within_days=7&limit=50&offset=0) | — | 23 | 15 | 4 | 27% | 2 | 1 NVIDIA |
| [training infrastructure](https://freehire.me/api/v1/agent/jobs/search?q=training+infrastructure&countries=us&posted_within_days=7&limit=50&offset=0) | — | 61806 | 39 | 3 | 8% | 1 | 1 AWS |
| [post-training](https://freehire.me/api/v1/agent/jobs/search?q=post-training&countries=us&posted_within_days=7&limit=50&offset=0) | — | 11752 | 38 | 3 | 8% | 2 | 1 Google |
| [pretraining](https://freehire.me/api/v1/agent/jobs/search?q=pretraining&countries=us&posted_within_days=7&limit=50&offset=0) | — | 4603 | 42 | 3 | 7% | 1 | 1 Datology AI |
| [CUDA kernels](https://freehire.me/api/v1/agent/jobs/search?q=CUDA+kernels&countries=us&posted_within_days=7&limit=50&offset=0) | — | 57 | 35 | 3 | 9% | 1 | 1 NVIDIA |
| [LLM inference](https://freehire.me/api/v1/agent/jobs/search?q=LLM+inference&countries=us&posted_within_days=7&limit=50&offset=0&skills=triton) | triton | 15 | 11 | 2 | 18% | 1 | 0  |
| [仅技能](https://freehire.me/api/v1/agent/jobs/search?q=&countries=us&posted_within_days=7&limit=50&offset=0&skills=deepspeed) | deepspeed | 22 | 15 | 2 | 13% | 0 | 0  |
| [仅技能](https://freehire.me/api/v1/agent/jobs/search?q=&countries=us&posted_within_days=7&limit=50&offset=0&skills=jax) | jax | 142 | 39 | 2 | 5% | 1 | 1 Google |
| [Triton](https://freehire.me/api/v1/agent/jobs/search?q=Triton&countries=us&posted_within_days=7&limit=50&offset=0) | — | 110 | 22 | 2 | 9% | 2 | 1 Meta |
| [model serving](https://freehire.me/api/v1/agent/jobs/search?q=model+serving&countries=us&posted_within_days=7&limit=50&offset=0) | — | 24262 | 41 | 1 | 2% | 0 | 1 Google |
| [model training](https://freehire.me/api/v1/agent/jobs/search?q=model+training&countries=us&posted_within_days=7&limit=50&offset=0) | — | 24262 | 40 | 1 | 2% | 1 | 0  |
| [distributed training](https://freehire.me/api/v1/agent/jobs/search?q=distributed+training&countries=us&posted_within_days=7&limit=50&offset=0&skills=deepspeed) | deepspeed | 9 | 9 | 1 | 11% | 0 | 0  |
| [ML infrastructure](https://freehire.me/api/v1/agent/jobs/search?q=ML+infrastructure&countries=us&posted_within_days=7&limit=50&offset=0) | — | 2211 | 41 | 1 | 2% | 0 | 1 Google |
| [仅技能](https://freehire.me/api/v1/agent/jobs/search?q=&countries=us&posted_within_days=7&limit=50&offset=0&skills=triton) | triton | 96 | 25 | 1 | 4% | 1 | 1 Meta |
| [LLM training](https://freehire.me/api/v1/agent/jobs/search?q=LLM+training&countries=us&posted_within_days=7&limit=50&offset=0&skills=jax) | jax | 7 | 6 | 1 | 17% | 0 | 1 Google |
| [reinforcement learning](https://freehire.me/api/v1/agent/jobs/search?q=reinforcement+learning&countries=us&posted_within_days=7&limit=50&offset=0) | — | 441 | 28 | 1 | 4% | 0 | 1 OpenAI |
| [training systems](https://freehire.me/api/v1/agent/jobs/search?q=training+systems&countries=us&posted_within_days=7&limit=50&offset=0) | — | 61806 | 45 | 1 | 2% | 0 | 1 AWS |

## 翻页实验

仅技能查询，翻至当时 API 报告的总量。其余三项 sglang、deepspeed 和 LLM training + jax 首批已取完。

| 关键词 | 技能 | API 总量 | 公司 | 相关 | 相关率 | 强标题信号 | 种子数及名称 |
|---|---|---:|---:|---:|---:|---:|---|
| [仅技能](https://freehire.me/api/v1/agent/jobs/search?q=&countries=us&posted_within_days=7&limit=50&offset=0&skills=vllm) | vllm | 122 | 92 | 21 | 23% | 8 | 4 AWS,Google,NVIDIA,Red Hat |
| [仅技能](https://freehire.me/api/v1/agent/jobs/search?q=&countries=us&posted_within_days=7&limit=50&offset=0&skills=triton) | triton | 96 | 56 | 9 | 16% | 3 | 4 AWS,Google,Meta,NVIDIA |
| [仅技能](https://freehire.me/api/v1/agent/jobs/search?q=&countries=us&posted_within_days=7&limit=50&offset=0&skills=tensorrt) | tensorrt | 79 | 59 | 8 | 14% | 6 | 2 AWS,NVIDIA |
| [仅技能](https://freehire.me/api/v1/agent/jobs/search?q=&countries=us&posted_within_days=7&limit=50&offset=0&skills=cuda) | cuda | 164 | 99 | 10 | 10% | 6 | 2 AWS,NVIDIA |
| [仅技能](https://freehire.me/api/v1/agent/jobs/search?q=&countries=us&posted_within_days=7&limit=50&offset=0&skills=jax) | jax | 142 | 91 | 6 | 7% | 2 | 3 AWS,Google,NVIDIA |

## 组合的边际收益

顺序是事后选出的低请求数组合。新增数取决于加入顺序。后续对照应固定这套组合，在新一周检验。

| 依次加入 | 累计请求 | 累计公司 | 累计相关 | 累计种子 | 新增相关公司 |
|---|---:|---:|---:|---:|---|
| inference | 1 | 34 | 19 | 5 | AWS, Apple, Axelera AI, Baseten, Cerebras, CoreWeave, Crusoe, Groq, Inferact, Inworld AI, Meta, Microsoft, Modal Labs, NVIDIA, OpenRouter, PaleBlueDot AI, Reflection, Tencent, adaption |
| inference infrastructure | 2 | 50 | 26 | 7 | AMD, Datology AI, GMI Cloud, NormalComputing, OpenAI, Oracle, Parasail |
| GPU cloud | 3 | 67 | 31 | 10 | Google, IREN, Lambda, Nebius, Vultr |
| skills=vllm | 6 | 133 | 38 | 11 | Bretton AI, Etched, Intel, Red Hat, ScaleDown, Tenstorrent, true foundry |
| GPU cluster | 7 | 152 | 40 | 11 | TensorWave, The San Francisco Compute Company |
| distributed training | 8 | 172 | 40 | 11 | 无 |
| model training+triton | 9 | 178 | 40 | 11 | 无 |
| skills=triton | 11 | 189 | 40 | 11 | 无 |

## Model training 和 Triton 怎么用

- model training 单搜只认出 1/40 家。加 pytorch 后为 5/34，加 triton 后为 6/34，后者命中 AWS、Google、Meta。distributed training 为 8/36，额外命中 Datology AI。
- model training 和 model serving 加 triton 后首批 50 条里有 49 个相同的岗位标识。只需选择其中一个做对照。直接用 Triton 作关键词还会匹配同名公司，建议优先用 skills=triton。
- 纯 triton 全量取回 96 条后有 9 家初判相关公司，在上述组合之后新增为零。建议每周复测；若出现新训练团队再提高频率。技能标签本身无法区分 Triton 编程语言和 NVIDIA Triton Inference Server。
- 仅搜 vllm 技能，首页种子为零，翻完三页后命中四家。关键词和技能要分开测，首屏漏检也需要单独记录。

## 24 家种子逐一复核

11/24 = 45.8%。样本未命中可能来自 7 天窗口、搜索排序、平台覆盖或地点条件。命中公司只能说明这个雇主出现在结果中。比如 Modal 的记录是市场岗，OpenAI 的记录是技术项目管理岗。

| 种子 | 命中查询组数 | 代表职位（优先显示标题信号） |
|---|---:|---|
| Anthropic | 0 | 未命中 |
| Anyscale | 0 | 未命中 |
| Anysphere (Cursor) | 0 | 未命中 |
| AWS | 17 | Software Engineer - AI/ML Inference |
| Baseten | 2 | Fleet Management, Capacity Supply Operations |
| Databricks | 0 | 未命中 |
| Datology AI | 4 | Software Engineer, Data Infrastructure & Distributed Systems |
| Deep Infra | 0 | 未命中 |
| Fireworks AI | 0 | 未命中 |
| Google | 13 | Staff Technical Program Manager, Model Releases, GeminiApp, DeepMind |
| Lambda | 2 | Senior Storage Engineer |
| Meta | 13 | Software Engineer, Systems ML - AI Compilers |
| Modular | 0 | 未命中 |
| Modal Labs | 3 | Growth Marketing, Inference |
| Nebius | 2 | Logistics Planning Specialist |
| NVIDIA | 21 | Engineering Manager, LLM Performance |
| OpenAI | 3 | Technical Program Manager, AI Infrastructure & Software Optimization |
| Perplexity | 0 | 未命中 |
| PrimeIntellect | 0 | 未命中 |
| Red Hat | 3 | Senior Principal Machine Learning Engineer, Project Lightwell |
| Sail | 0 | 未命中 |
| Runpod | 0 | 未命中 |
| Together AI | 0 | 未命中 |
| xAI | 0 | 未命中 |

## 名单外的 39 家初判相关公司

- **模型研发与训练**　AI21 Labs、Reflection、adaption、Prior Labs、Bretton AI、Snorkel AI
- **推理与服务平台**　Inferact、Inworld AI、PaleBlueDot AI、true foundry、OpenRouter、ScaleDown、Parasail
- **算力与 GPU 云**　CoreWeave、Crusoe、GMI Cloud、IREN、TensorWave、The San Francisco Compute Company、Vultr
- **芯片与加速系统**　AMD、Intel、Cerebras、Groq、Tenstorrent、Qualcomm、Etched、MatX、DensityAI、Axelera AI、Velaura AI、NormalComputing
- **大型模型或云平台团队**　Microsoft、Apple、Tencent、IBM、Oracle、Salesforce、TikTok

## 优先核实的名单外岗位

以下 11 家有强标题信号，先回官网核验职位状态和完整职责。

| 公司 | 样本职位 | 地点 |
|---|---|---|
| Apple | AIML - Machine Learning Engineer, Foundation Models | Cupertino |
| Bretton AI | Founding Research Engineer, Synthetic Data and Post-Training | San Francisco, CA |
| Cerebras | Senior Inference ML API SDET | Sunnyvale, CA |
| Crusoe | Staff Applied AI Inference Engineer | San Francisco, CA - US |
| Inferact | Member of Technical Staff, Post-Training Infrastructure | San Francisco |
| Inworld AI | Principal Software Engineer, Inference | Mountain View, CA |
| Microsoft | Research Intern - Algorithms for Inference Acceleration | United States, California, Mountain View |
| PaleBlueDot AI | AI Inference Optimization Engineer | San Francisco Bay Area |
| Reflection | Member of Technical Staff - Pre-Training Evals Infra (Inference) | New York City, New York |
| Tencent | LLM Inference Platform Engineer | US-California-Palo Alto |
| adaption | Inference Engineer | San Francisco |

## 每组命中的相关公司

包括翻页，便于检查重叠。

- **LLM inference**　Apple、IREN、Inferact、Intel、Inworld AI、Microsoft、Modal Labs、NVIDIA、PaleBlueDot AI、Tencent
- **LLM inference+vllm**　Inferact、Intel、Inworld AI、Microsoft、NVIDIA、PaleBlueDot AI、Tencent、Tenstorrent、true foundry
- **model serving**　Google
- **model serving+vllm**　Bretton AI、Inworld AI、Microsoft、NVIDIA、Red Hat、ScaleDown
- **GPU kernel**　Cerebras、DensityAI、Inferact、Intel、Meta、Microsoft、NVIDIA、Qualcomm
- **GPU kernel+cuda**　Cerebras、DensityAI、GMI Cloud、Microsoft、NVIDIA、PaleBlueDot AI
- **model training**　Reflection
- **model training+pytorch**　Apple、Cerebras、Google、Meta、Microsoft
- **model training+triton**　AWS、Cerebras、Google、Meta、Microsoft、true foundry
- **LLM inference+triton**　PaleBlueDot AI、true foundry
- **GPU kernel+triton**　Cerebras、Meta、Microsoft、PaleBlueDot AI
- **model serving+triton**　AWS、Cerebras、Google、Meta、Microsoft、true foundry
- **distributed training**　AWS、Cerebras、Datology AI、Google、Inferact、Meta、Oracle、Reflection
- **distributed training+deepspeed**　Oracle
- **training infrastructure**　AWS、Inferact、Oracle
- **post-training**　Bretton AI、Google、Inferact
- **pretraining**　Apple、Datology AI、Reflection
- **inference engine**　AI21 Labs、AWS、Cerebras、Crusoe、Datology AI、Etched、GMI Cloud、IBM、Inferact、Intel、NVIDIA、PaleBlueDot AI、Parasail、Tencent、Velaura AI
- **ML infrastructure**　Google
- **+sglang**　AMD、AWS、Crusoe、Etched、GMI Cloud、Inferact、Microsoft、NVIDIA、PaleBlueDot AI、ScaleDown、Tencent、adaption、true foundry
- **+vllm**　AMD、AWS、Apple、Bretton AI、Crusoe、Etched、GMI Cloud、Google、Inferact、Intel、Inworld AI、Microsoft、NVIDIA、NormalComputing、PaleBlueDot AI、Red Hat、ScaleDown、Tencent、Tenstorrent、adaption、true foundry
- **+triton**　AWS、Apple、Cerebras、Google、Meta、Microsoft、NVIDIA、PaleBlueDot AI、true foundry
- **+deepspeed**　Oracle、Salesforce
- **+tensorrt**　AWS、GMI Cloud、Inferact、NVIDIA、NormalComputing、PaleBlueDot AI、Tencent、adaption
- **GPU cluster**　AMD、Baseten、IREN、Lambda、Oracle、TensorWave、The San Francisco Compute Company
- **CUDA kernels**　DensityAI、Inworld AI、NVIDIA
- **LLM training+jax**　Google
- **+cuda**　AWS、Cerebras、Crusoe、DensityAI、GMI Cloud、Inworld AI、Microsoft、NVIDIA、PaleBlueDot AI、adaption
- **inference optimization**　AWS、Apple、Cerebras、Crusoe、Intel、Inworld AI、Meta、Microsoft、Nebius、OpenAI、PaleBlueDot AI、Tencent
- **AI infrastructure**　AMD、Axelera AI、Microsoft、NVIDIA、Oracle
- **LLM training**　Google、IREN、Inferact、Microsoft、NVIDIA、Snorkel AI
- **ML systems**　AWS、Cerebras、MatX、Meta
- **+jax**　AWS、Apple、Cerebras、Google、NVIDIA、Oracle
- **inference**　AWS、Apple、Axelera AI、Baseten、Cerebras、CoreWeave、Crusoe、Groq、Inferact、Inworld AI、Meta、Microsoft、Modal Labs、NVIDIA、OpenRouter、PaleBlueDot AI、Reflection、Tencent、adaption
- **SGLang**　NVIDIA、PaleBlueDot AI、ScaleDown、Tencent
- **vLLM**　Inferact、Inworld AI、NVIDIA、PaleBlueDot AI、Red Hat、ScaleDown、Tencent、Tenstorrent
- **Triton**　Meta、PaleBlueDot AI
- **LLM serving**　AWS、Inworld AI、Microsoft、NVIDIA、PaleBlueDot AI
- **foundation models**　AI21 Labs、Apple、Meta、NVIDIA、Prior Labs、TikTok
- **reinforcement learning**　OpenAI
- **GPU cloud**　CoreWeave、GMI Cloud、Google、IREN、Lambda、Microsoft、NVIDIA、Nebius、Oracle、Vultr
- **training systems**　AWS
- **inference infrastructure**　AMD、AWS、Axelera AI、Cerebras、CoreWeave、Crusoe、Datology AI、GMI Cloud、Inferact、Inworld AI、Meta、Modal Labs、NormalComputing、OpenAI、Oracle、PaleBlueDot AI、Parasail、Reflection
