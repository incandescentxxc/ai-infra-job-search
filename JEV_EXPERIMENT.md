# Jev 1.16.0 · 大公司精筛对照实验

**建议保留 950 条候选的增量分类，132 条优先处理。** 额外 818 条贡献了 29 条模型高匹配，包含微软 GPU 控制平面和 Oracle RDMA 网络设计等实质性机会。按标准价多花约 $0.0542。首次全量之后，相同输入命中缓存。

## 真实请求结果

12 家公司，同一份美国岗位快照、同一个[提示词](tools/jev_request.json)。950 条记录共 949 个唯一请求，重复输入复用了响应。输入 Token 来自 API usage，美元按每百万输入 $0.042、输出免费折算，实际扣费以账单为准。[官方定价](https://typesafe.ai/pricing)

| 组别 | 岗位 | 高匹配 | 相邻 | 排除 | 待复核 | 高匹配率 | 输入 Token | 标准价估算 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 优先 | 132 | 53 | 21 | 58 | 0 | 40.2% | 239,008 | $0.01004 |
| 对照 | 818 | 29 | 207 | 546 | 36 | 3.5% | 1,290,542 | $0.05420 |
| 合计 | 950 | 82 | 228 | 604 | 36 | 8.6% | 1,529,550 | $0.06424 |

只跑优先组可节约 84.4% 输入费用，同时会跳过 35.4% 的模型高匹配。对照组每新增一条模型高匹配约 $0.00187。若全部请求适用 1.16.0 半价活动，本轮约 $0.03212。这里衡量的是模型筛出率；未建立独立标注集，无法报告真实准确率或召回率。两个组以外的岗位也未做模型评估。

## 对照组抽查

按职责定向复核，样例不能代表总体误判率。

- [Principal Software Engineer- Copilot, Agents, and Platforms](<https://freehire.me/api/v1/go/principal-software-engineer-copilot-agents-and-platforms-microsoft-zoowaxfo?src=web>)　值得保留。为 Microsoft 365 Copilot 建设全球 GPU 容量控制平面。
- [Senior and/or Principal Software Engineer - AI Frameworks](<https://freehire.me/api/v1/go/senior-and-or-principal-software-engineer-ai-frameworks-microsoft-4qhhx42e?src=web>)　值得保留。为新型 AI 加速器开发模型运行软件栈。
- [Principal Network Developer](<https://freehire.me/api/v1/go/principal-network-developer-oracle-klk4fy2p?src=web>)　值得保留。设计 AI 训练和 HPC 使用的 RDMA 后端网络。
- [Senior Software Engineer, ACDI](<https://freehire.me/api/v1/go/senior-software-engineer-acdi-apple-z2z6pbno?src=web>)　值得保留。建设覆盖机器学习生命周期的分布式平台。
- [Lead Principal Core Infrastructure Engineer](<https://freehire.me/api/v1/go/lead-principal-core-infrastructure-engineer-oracle-zevrbdq2?src=web>)　疑似误推。主要职责涉及直接面向客户部署网络，需区分平台建设与客户交付。
- [Principal Network Developer -AI Network Operations](<https://freehire.me/api/v1/go/principal-network-developer-ai-network-operations-oracle-corporation-o7dlesyu?src=web>)　疑似误推。JD 强调维护和运营既有 RDMA 网络，应复查运维排除条件。

36 条待复核中有 33 条的正文不足 800 字符。优先从官网补全这些 JD 再重跑。后续抽查应同时覆盖高匹配、相邻和排除组，尤其注意客户交付、平台运维、硬件与软件边界。重复职位按记录计数。

## 按公司统计

| 公司 | 优先组高匹配 / 组内总数 | 对照组高匹配 / 组内总数 | 待复核 |
|---|---:|---:|---:|
| AMD | 2 / 4 | 0 / 0 | 0 |
| Apple | 5 / 15 | 9 / 208 | 2 |
| CoreWeave | 17 / 35 | 4 / 47 | 1 |
| Crusoe | 3 / 15 | 6 / 35 | 0 |
| IBM | 1 / 6 | 0 / 48 | 0 |
| Intel | 2 / 5 | 0 / 18 | 2 |
| Microsoft | 11 / 16 | 3 / 125 | 6 |
| Oracle | 6 / 18 | 5 / 176 | 3 |
| Qualcomm | 1 / 4 | 1 / 41 | 1 |
| Salesforce | 1 / 4 | 0 / 75 | 14 |
| Tencent | 2 / 2 | 0 / 0 | 0 |
| TikTok | 2 / 8 | 1 / 45 | 7 |

## 对照组新增的 29 条高匹配

链接来自抓取快照。置信度为 Jev 返回值，未经校准。

- Apple · [Core Compute Engineering Manager - Apple Cloud and Data Intelligence](<https://freehire.me/api/v1/go/core-compute-engineering-manager-apple-cloud-and-data-intelligence-apple-inc-5ehtjvv4?src=web>) · 0.24
- Apple · [Core Compute Engineering Manager - Apple Cloud and Data Intelligence](<https://freehire.me/api/v1/go/core-compute-engineering-manager-apple-cloud-and-data-intelligence-apple-plnhmy6n?src=web>) · 0.27
- Apple · [Senior Software Development Engineer, Production Engineering - Tech Ops](<https://freehire.me/api/v1/go/senior-software-development-engineer-production-engineering-tech-ops-apple-wcxoev2s?src=web>) · 0.51
- Apple · [Senior Software Engineer, ACDI](<https://freehire.me/api/v1/go/senior-software-engineer-acdi-apple-z2z6pbno?src=web>) · 0.96
- Apple · [Senior Software Engineer, Apple Data Platform](<https://freehire.me/api/v1/go/senior-software-engineer-apple-data-platform-apple-yhfjhwlm?src=web>) · 0.41
- Apple · [Software Engineer (Framework Solutions), AI & Data Platforms (AiDP)](<https://freehire.me/api/v1/go/software-engineer-framework-solutions-ai-data-platforms-aidp-apple-sv75bcuo?src=web>) · 0.43
- Apple · [Software Engineer, OS and System Services](<https://freehire.me/api/v1/go/software-engineer-os-and-system-services-apple-5zftcshk?src=web>) · 0.35
- Apple · [Staff Machine Learning Research Engineer, AI Evaluation Platform](<https://freehire.me/api/v1/go/staff-machine-learning-research-engineer-ai-evaluation-platform-apple-xnztyzly?src=web>) · 0.40
- Apple · [Staff Software Engineer, Evaluation Data and Analytics - AI Evaluation Platform](<https://freehire.me/api/v1/go/staff-software-engineer-evaluation-data-and-analytics-ai-evaluation-platform-apple-buglqwoa?src=web>) · 0.19
- CoreWeave · [Senior Specialist Field Engineer - Networking](<https://coreweave.com/careers/job?4568528006&board=coreweave&gh_jid=4568528006>) · 0.85
- CoreWeave · [Senior Software Engineer, Network Datapath Monitoring/Observability](<https://coreweave.com/careers/job?4709398006&board=coreweave&gh_jid=4709398006>) · 0.80
- CoreWeave · [Senior Network Engineer, Data Center](<https://coreweave.com/careers/job?4733490006&board=coreweave&gh_jid=4733490006>) · 0.47
- CoreWeave · [Senior Network Engineer, Data Center](<https://coreweave.com/careers/job?4737856006&board=coreweave&gh_jid=4737856006>) · 0.91
- Crusoe · [Principal Software Engineer](<https://jobs.ashbyhq.com/Crusoe/0cd4972a-f4ea-4e5c-b3e5-d2c04e678887>) · 0.92
- Crusoe · [Vice President, Product Management, Infrastructure as a Service (IaaS)](<https://jobs.ashbyhq.com/Crusoe/2729de87-1483-4ed3-9cab-4557e57f2aaf>) · 0.56
- Crusoe · [Staff Software Engineer (DEM)](<https://jobs.ashbyhq.com/Crusoe/426b5bf7-68d6-4f80-ab6f-2fec0364766f>) · 0.48
- Crusoe · [Staff Network Production Engineer, Deployment](<https://jobs.ashbyhq.com/Crusoe/56994ea6-d28a-442e-8b0f-c2ebe7f5be3f>) · 0.49
- Crusoe · [AI Applied Research PhD Intern, Summer 2027](<https://jobs.ashbyhq.com/Crusoe/8d1d162e-7bed-44fb-aff8-6af75b62937b>) · 0.64
- Crusoe · [Staff Cloud Hypervisor Engineer, Compute](<https://jobs.ashbyhq.com/Crusoe/96e432f0-e731-4bff-8710-ede762fc2993>) · 0.63
- Microsoft · [Principal Software Engineer- Copilot, Agents, and Platforms](<https://freehire.me/api/v1/go/principal-software-engineer-copilot-agents-and-platforms-microsoft-zoowaxfo?src=web>) · 0.99
- Microsoft · [Principal Software Engineer](<https://freehire.me/api/v1/go/principal-software-engineer-microsoft-4fo7wy6d?src=web>) · 0.40
- Microsoft · [Senior and/or Principal Software Engineer - AI Frameworks](<https://freehire.me/api/v1/go/senior-and-or-principal-software-engineer-ai-frameworks-microsoft-4qhhx42e?src=web>) · 0.84
- Oracle · [Director, Network Development](<https://freehire.me/api/v1/go/director-network-development-oracle-pilm2iiy?src=web>) · 0.79
- Oracle · [Lead Principal Core Infrastructure Engineer](<https://freehire.me/api/v1/go/lead-principal-core-infrastructure-engineer-oracle-zevrbdq2?src=web>) · 0.92
- Oracle · [Principal Core Infrastructure Engineer](<https://freehire.me/api/v1/go/principal-core-infrastructure-engineer-oracle-fhkh3wzy?src=web>) · 0.88
- Oracle · [Principal Network Developer -AI Network Operations](<https://freehire.me/api/v1/go/principal-network-developer-ai-network-operations-oracle-corporation-o7dlesyu?src=web>) · 0.69
- Oracle · [Principal Network Developer](<https://freehire.me/api/v1/go/principal-network-developer-oracle-klk4fy2p?src=web>) · 0.96
- Qualcomm · [Machine Learning, Engineer – Model Optimization & Quantization](<https://freehire.me/api/v1/go/machine-learning-engineer-model-optimization-quantization-qualcomm-32rtrips?src=web>) · 0.97
- TikTok · [Machine Learning Engineer - Intern (TikTok BRIC) - 2027 Start (PhD)](<https://freehire.me/api/v1/go/machine-learning-engineer-intern-tiktok-bric-2027-start-phd-tiktok-2as5xzrh?src=web>) · 0.44

## 优先组的 53 条高匹配

链接来自抓取快照。置信度为 Jev 返回值，未经校准。

- AMD · [Lead Software Development Engineer - GPU Libraries](<https://www.adzuna.com/details/6002442061?utm_medium=api&utm_source=aa2b179f>) · 0.97
- AMD · [Senior HPC Systems Engineer – GPU Infrastructure](<https://www.adzuna.com/details/6009588867?utm_medium=api&utm_source=aa2b179f>) · 0.85
- Apple · [AIML - Machine Learning Engineer, Foundation Models](<https://freehire.me/api/v1/go/aiml-machine-learning-engineer-foundation-models-apple-dgyzrhlu?src=web>) · 0.15
- Apple · [Manager, Engineering Program Management - Apple Services Engineering / AI Inference](<https://freehire.me/api/v1/go/manager-engineering-program-management-apple-services-engineering-ai-inference-apple-rheyezgb?src=web>) · 0.96
- Apple · [Mgr, Engineering Program Management, AI Platforms & Infrastructure](<https://freehire.me/api/v1/go/mgr-engineering-program-management-ai-platforms-infrastructure-apple-evbxgeiq?src=web>) · 0.83
- Apple · [Senior Software Engineer, AI/ML Compute Platform](<https://freehire.me/api/v1/go/senior-software-engineer-ai-ml-compute-platform-apple-53mwizjk?src=web>) · 0.71
- Apple · [Sr. Machine Learning Engineer - Apple News](<https://freehire.me/api/v1/go/sr-machine-learning-engineer-apple-news-apple-fui6nfrg?src=web>) · 0.97
- CoreWeave · [Senior Specialist Field Engineer - AI Training and HPC](<https://coreweave.com/careers/job?4412177006&board=coreweave&gh_jid=4412177006>) · 0.56
- CoreWeave · [Senior Software Engineer, Inference](<https://coreweave.com/careers/job?4604832006&board=coreweave&gh_jid=4604832006>) · 1.00
- CoreWeave · [Principal Engineer - Perf and Benchmarking](<https://coreweave.com/careers/job?4627302006&board=coreweave&gh_jid=4627302006>) · 0.95
- CoreWeave · [Senior Software Engineer I, Inference](<https://coreweave.com/careers/job?4647603006&board=coreweave&gh_jid=4647603006>) · 0.89
- CoreWeave · [Principal Engineer, Cluster Orchestration](<https://coreweave.com/careers/job?4658799006&board=coreweave&gh_jid=4658799006>) · 0.99
- CoreWeave · [Senior Software Engineer II, Inference](<https://coreweave.com/careers/job?4681716006&board=coreweave&gh_jid=4681716006>) · 0.83
- CoreWeave · [Senior Specialist Field Engineer - Compute Infrastructure](<https://coreweave.com/careers/job?4688589006&board=coreweave&gh_jid=4688589006>) · 0.72
- CoreWeave · [Senior Software Engineer - Performance Optimization](<https://coreweave.com/careers/job?4692003006&board=coreweave&gh_jid=4692003006>) · 0.93
- CoreWeave · [Senior Software Engineer II, Applied Training](<https://coreweave.com/careers/job?4692028006&board=coreweave&gh_jid=4692028006>) · 0.95
- CoreWeave · [Senior Software Engineer - GPU Kernel Authoring & Optimization](<https://coreweave.com/careers/job?4697100006&board=coreweave&gh_jid=4697100006>) · 1.00
- CoreWeave · [Senior Software Engineer - AI Infrastructure Performance Insights & Observability](<https://coreweave.com/careers/job?4702966006&board=coreweave&gh_jid=4702966006>) · 0.72
- CoreWeave · [Sr. Software Engineer II, Sandboxes & Virtualization](<https://coreweave.com/careers/job?4709392006&board=coreweave&gh_jid=4709392006>) · 0.68
- CoreWeave · [Sr. Software Engineer, Sandboxes & Virtualization](<https://coreweave.com/careers/job?4710738006&board=coreweave&gh_jid=4710738006>) · 0.67
- CoreWeave · [Senior Systems Engineer, Virtualization](<https://coreweave.com/careers/job?4730626006&board=coreweave&gh_jid=4730626006>) · 0.68
- CoreWeave · [Engineering Manager, Object Storage (Caching)](<https://coreweave.com/careers/job?4732097006&board=coreweave&gh_jid=4732097006>) · 0.45
- CoreWeave · [Senior Software Engineer, ML Workflows - W&B](<https://coreweave.com/careers/job?4733505006&board=coreweave&gh_jid=4733505006>) · 0.68
- CoreWeave · [Principal White Space Design Engineer](<https://coreweave.com/careers/job?4734721006&board=coreweave&gh_jid=4734721006>) · 0.40
- Crusoe · [Staff Applied AI Inference Engineer](<https://jobs.ashbyhq.com/Crusoe/0aae94c4-9fe6-4275-be3c-6c397345f7f4>) · 1.00
- Crusoe · [Staff Network Engineer, BOM & Design Automation (Contract)](<https://jobs.ashbyhq.com/Crusoe/791ee0bd-6ce8-4cc3-8464-9ce1076233bc>) · 0.71
- Crusoe · [Senior Staff Optics Engineer, Network Qualification & Strategy](<https://jobs.ashbyhq.com/Crusoe/c0733130-91d2-4efc-be0a-0deb87530f16>) · 0.67
- IBM · [Confluent - Staff Software Engineer - Stream Processing & Analytics](<https://freehire.me/api/v1/go/confluent-staff-software-engineer-stream-processing-analytics-ibm-4xbevajg?src=web>) · 0.92
- Intel · [AI Platforms Engineer](<https://freehire.me/api/v1/go/ai-platforms-engineer-intel-ufcbktbc?src=web>) · 0.95
- Intel · [Research PhD Intern - AI Systems](<https://freehire.me/api/v1/go/research-phd-intern-ai-systems-intel-gfr5pbup?src=web>) · 0.47
- Microsoft · [Principal Software Engineer, AI Gateway (AI Infrastructure & Performance)](<https://freehire.me/api/v1/go/principal-software-engineer-ai-gateway-ai-infrastructure-performance-microsoft-2jla6l7c?src=web>) · 0.52
- Microsoft · [Principal Software Engineer, AI Infrastructure - Performance](<https://freehire.me/api/v1/go/principal-software-engineer-ai-infrastructure-performance-microsoft-c2o5bqno?src=web>) · 0.97
- Microsoft · [Principal Software Engineer](<https://freehire.me/api/v1/go/principal-software-engineer-microsoft-adhhnfnm?src=web>) · 0.96
- Microsoft · [Principal Software Engineer](<https://freehire.me/api/v1/go/principal-software-engineer-microsoft-zksi2ymv?src=web>) · 0.99
- Microsoft · [Research Intern - AI GPU Optimization for Inference](<https://freehire.me/api/v1/go/research-intern-ai-gpu-optimization-for-inference-microsoft-oddzpakh?src=web>) · 0.99
- Microsoft · [Research Intern - AI Systems Architecture & Codesign](<https://freehire.me/api/v1/go/research-intern-ai-systems-architecture-codesign-microsoft-wrzqc7iq?src=web>) · 0.68
- Microsoft · [Research Intern - Compiler and Runtime Optimization of LLM Inference](<https://freehire.me/api/v1/go/research-intern-compiler-and-runtime-optimization-of-llm-inference-microsoft-jvtzlmka?src=web>) · 0.95
- Microsoft · [Senior Principal Software Engineer, AI Infrastructure - Performance](<https://freehire.me/api/v1/go/senior-principal-software-engineer-ai-infrastructure-performance-microsoft-qqlwgf6e?src=web>) · 0.97
- Microsoft · [Senior Security Software Engineer](<https://freehire.me/api/v1/go/senior-security-software-engineer-microsoft-4xvup2rt?src=web>) · 0.95
- Microsoft · [Senior Software Engineer - AI Infrastructure, System Software](<https://freehire.me/api/v1/go/senior-software-engineer-ai-infrastructure-system-software-microsoft-e3xtiwyt?src=web>) · 0.89
- Microsoft · [Senior Software Engineer](<https://freehire.me/api/v1/go/senior-software-engineer-microsoft-7pr343ho?src=web>) · 0.96
- Oracle · [Lead Principal AI Systems Engineer (OCI/AI Infrastructure)](<https://freehire.me/api/v1/go/lead-principal-ai-systems-engineer-oci-ai-infrastructure-oracle-k7drh6aq?src=web>) · 0.89
- Oracle · [Lead Principal Network Developer - AI Infrastructure](<https://freehire.me/api/v1/go/lead-principal-network-developer-ai-infrastructure-oracle-7zuxd3de?src=web>) · 0.99
- Oracle · [Principal Core Infrastructure Engineer, AI Networking](<https://freehire.me/api/v1/go/principal-core-infrastructure-engineer-ai-networking-oracle-qyuxwbtt?src=web>) · 1.00
- Oracle · [Principal Core Infrastructure Engineer, GPU Data Plane](<https://freehire.me/api/v1/go/principal-core-infrastructure-engineer-gpu-data-plane-oracle-7exqzstx?src=web>) · 0.99
- Oracle · [Senior Machine Learning Engineer](<https://freehire.me/api/v1/go/senior-machine-learning-engineer-oracle-orrfcosv?src=web>) · 0.99
- Oracle · [Senior Software Engineer, Core Infrastructure](<https://freehire.me/api/v1/go/senior-software-engineer-core-infrastructure-oracle-mwgsha6a?src=web>) · 0.91
- Qualcomm · [Staff Engineer, AI Platform Development](<https://freehire.me/api/v1/go/staff-engineer-ai-platform-development-qualcomm-kpv5bhic?src=web>) · 0.93
- Salesforce · [Lead AI Engineer - Agent Optimization & RL](<https://freehire.me/api/v1/go/lead-ai-engineer-agent-optimization-rl-salesforce-vtlb7pom?src=web>) · 0.43
- Tencent · [LLM Inference Platform Engineer](<https://freehire.me/api/v1/go/llm-inference-platform-engineer-tencent-lznrz5bn?src=web>) · 0.97
- Tencent · [Principal Multimodal Large Model Data Engineer](<https://freehire.me/api/v1/go/principal-multimodal-large-model-data-engineer-tencent-rmpoloco?src=web>) · 0.52
- TikTok · [AI Infrastructure Engineer - Recommendation & LLM](<https://freehire.me/api/v1/go/ai-infrastructure-engineer-recommendation-llm-tiktok-ausftezr?src=web>) · 1.00
- TikTok · [Research Scientist / AI Software Engineer, LLM/Agent Platform - TikTok - Content Ecology AI Innovation & Platform - TikTok Content Ecology](<https://freehire.me/api/v1/go/research-scientist-ai-software-engineer-llm-agent-platform-tiktok-content-ecology-ai-innovation-platform-tiktok-content-ecology-tiktok-laryh5sl?src=web>) · 0.77
