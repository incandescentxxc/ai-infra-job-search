# 大公司粗筛 · 12 家美国招聘快照回放

建议先用 132 条验证模型和规则，另留 818 条工程候选做对照。两组共 950 条。大公司的 Software Engineer 标题信息少，先在已有正文里找技术证据，避免因为标题笼统而漏掉岗位。

## 结果

沿用 2026-12-22 Phase 2 的美国地点初检与基础排除，保留所有职级。CoreWeave 和 Crusoe 使用当时的官方在列岗位，其他 10 家使用 Freehire 美国近 30 天数据。共 3,844 条，旧版保留 3,473 条。小公司规则独立运行保留 916 条。下表优先组和第二组互斥，最后一列是优先组中小公司规则漏掉的部分。

| 公司 | 美国初检 | 旧版 | 小公司规则 | 标题命中 | 正文补回 | 优先组 | 第二组 | 优先组中小公司规则漏掉 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| AMD | 9 | 9 | 4 | 4 | 0 | 4 | 0 | 0 |
| Apple | 609 | 574 | 221 | 4 | 11 | 15 | 208 | 2 |
| CoreWeave | 328 | 227 | 70 | 9 | 26 | 35 | 47 | 12 |
| Crusoe | 225 | 165 | 48 | 3 | 12 | 15 | 35 | 2 |
| IBM | 558 | 543 | 50 | 1 | 5 | 6 | 48 | 4 |
| Intel | 180 | 177 | 20 | 2 | 3 | 5 | 18 | 3 |
| Microsoft | 568 | 514 | 139 | 8 | 8 | 16 | 125 | 2 |
| Oracle | 650 | 603 | 190 | 8 | 10 | 18 | 176 | 4 |
| Qualcomm | 140 | 136 | 45 | 4 | 0 | 4 | 41 | 0 |
| Salesforce | 300 | 259 | 77 | 0 | 4 | 4 | 75 | 2 |
| Tencent | 8 | 8 | 1 | 1 | 1 | 2 | 0 | 1 |
| TikTok | 269 | 258 | 51 | 1 | 7 | 8 | 45 | 2 |
| 合计 | 3844 | 3473 | 916 | 45 | 87 | 132 | 818 | 34 |

## 具体策略

1. 复用原始招聘快照。先执行旧版部门和职位排除，再应用[小公司实验](tools/phase2_replay.py)的 OTHER_FUNCTION。按空格整理正文，忽略大小写，按完整单词或短语匹配。所有 3,844 条都有可读正文。
2. 优先组 A 有 45 条标题直接命中，B 有 87 条工程类标题在正文找到技术信号。两路相加 132 条。直接对旧版候选运行这两路，避免小公司规则先过滤掉其中 34 条。
3. 第二组为其余通过小公司规则的 818 条。首次评估可全部送入同一个低价分类模型，统计它们贡献的额外 Strong Fit。另从旧版保留、两路都未入选的 2,523 条中按公司抽样，检查未覆盖的团队和术语。
4. 后续优先处理新增或正文有变化的 JD。按公司和岗位 ID 缓存，保留同名不同 ID 的记录。缺少正文的岗位先补抓。当前为一次离线实验，尚无独立人工标签。

### 本次匹配式

A · 标题

```text
\b(inference|model serving|distributed training|training infrastructure|ML infrastructure|ML platform|ML systems|AI infrastructure|AI platform|GPU|CUDA|ML compiler|AI compiler|LLM systems|HPC|accelerated computing|AI networking|machine learning platform)\b
```

B · 标题满足第一行，正文满足第二行

```text
\b(engineer\w*|developer|scientist|architect|MTS|technical staff|software|systems|researcher|programmer|platform|compute)\b
\b(vllm|sglang|tensorrt|nccl|rocm|deepspeed|fsdp|megatron[- ]lm|model serving|distributed training|inference (?:engine|platform|infrastructure|optimization|runtime|server|serving)|training (?:cluster|infrastructure|platform)|gpu (?:cluster|kernel|scheduling|orchestration|networking|infrastructure)|cuda kernels?|ml infrastructure|model parallelism|tensor parallelism|kv cache)\b
```

## 为什么需要读正文

- Microsoft 的 Software Engineer 在正文中描述了大规模分布式训练，单看标题很难发现。
- Apple 的 Senior Software Engineer, AI/ML Compute Platform 在资格要求里提到 GPU 调度，仍需确认实际职责。
- Oracle 的 Lead Principal Data Center Low Voltage Engineer 命中 GPU infrastructure，负责的是机房弱电系统。建议在下一轮记录命中位置，区分职责、任职要求和公司简介。

## 132 条优先候选

按公司排序。命中词仅用于解释入选原因，原链接来自快照。
- AMD · [Data Center GPU Board Power Validation Engineer](<https://freehire.me/api/v1/go/data-center-gpu-board-power-validation-engineer-amd-lfjwi5nv?src=web>) · 标题 · GPU
- AMD · [Lead Software Development Engineer - GPU Libraries](<https://www.adzuna.com/details/6002442061?utm_medium=api&utm_source=aa2b179f>) · 标题 · GPU
- AMD · [Senior Engineer, Power Systems Design - Data Center GPU](<https://freehire.me/api/v1/go/senior-engineer-power-systems-design-data-center-gpu-amd-2tritpem?src=web>) · 标题 · GPU
- AMD · [Senior HPC Systems Engineer – GPU Infrastructure](<https://www.adzuna.com/details/6009588867?utm_medium=api&utm_source=aa2b179f>) · 标题 · HPC
- Apple · [AI and Data Engineering Architect, Media](<https://freehire.me/api/v1/go/ai-and-data-engineering-architect-media-apple-yczvdq4d?src=web>) · 正文 · ML infrastructure
- Apple · [AIML - Machine Learning Engineer, Foundation Models](<https://freehire.me/api/v1/go/aiml-machine-learning-engineer-foundation-models-apple-dgyzrhlu?src=web>) · 正文 · Distributed training
- Apple · [AIML - Machine Learning Researcher, Mid-Training for Foundation Models](<https://freehire.me/api/v1/go/aiml-machine-learning-researcher-mid-training-for-foundation-models-apple-75ntqkpw?src=web>) · 正文 · distributed training
- Apple · [AIML Search Architect - Services Special Projects](<https://freehire.me/api/v1/go/aiml-search-architect-services-special-projects-apple-453a5no3?src=web>) · 正文 · TensorRT
- Apple · [Graphics (GPU) Architectural Modeling Engineer](<https://freehire.me/api/v1/go/graphics-gpu-architectural-modeling-engineer-apple-s7f45syh?src=web>) · 标题 · GPU
- Apple · [Graphics (GPU) Driver Development Engineer](<https://freehire.me/api/v1/go/graphics-gpu-driver-development-engineer-apple-al427q2v?src=web>) · 标题 · GPU
- Apple · [Manager, Engineering Program Management - Apple Services Engineering / AI Inference](<https://freehire.me/api/v1/go/manager-engineering-program-management-apple-services-engineering-ai-inference-apple-rheyezgb?src=web>) · 标题 · Inference
- Apple · [Mgr, Engineering Program Management, AI Platforms & Infrastructure](<https://freehire.me/api/v1/go/mgr-engineering-program-management-ai-platforms-infrastructure-apple-evbxgeiq?src=web>) · 正文 · ML infrastructure
- Apple · [Staff Backend Software Engineer, Platform Engineering](<https://freehire.me/api/v1/go/senior-backend-software-engineer-platform-engineering-apple-ilqorsea?src=web>) · 正文 · ML infrastructure
- Apple · [Senior Data Engineering Manager - Service Special Projects](<https://freehire.me/api/v1/go/senior-data-engineering-manager-service-special-projects-apple-bg2fnb6o?src=web>) · 正文 · vLLM
- Apple · [Senior Machine Learning Engineer, Multi-Modal Agentic Engineering](<https://freehire.me/api/v1/go/senior-ml-engineer-multi-modal-agentic-engineering-apple-vbj6urv2?src=web>) · 正文 · ML infrastructure
- Apple · [Senior Software Engineer, AI/ML Compute Platform](<https://freehire.me/api/v1/go/senior-software-engineer-ai-ml-compute-platform-apple-53mwizjk?src=web>) · 正文 · GPU scheduling
- Apple · [Sr. Machine Learning Engineer - Apple News](<https://freehire.me/api/v1/go/sr-machine-learning-engineer-apple-news-apple-fui6nfrg?src=web>) · 正文 · model serving
- Apple · [Sr Machine Learning Engineer, Proactive - ML Systems Engineering](<https://freehire.me/api/v1/go/sr-machine-learning-engineer-proactive-ml-systems-engineering-apple-nmbtztau?src=web>) · 标题 · ML Systems
- Apple · [WW Consulting Engineer – AI/ML](<https://freehire.me/api/v1/go/ww-consulting-engineer-ai-ml-apple-opxvxdlb?src=web>) · 正文 · model serving
- CoreWeave · [Senior Specialist Field Engineer - AI Training and HPC](<https://coreweave.com/careers/job?4412177006&board=coreweave&gh_jid=4412177006>) · 标题 · HPC
- CoreWeave · [Senior Operations Engineer, MetalDev](<https://coreweave.com/careers/job?4603505006&board=coreweave&gh_jid=4603505006>) · 正文 · GPU infrastructure
- CoreWeave · [Senior Software Engineer, Inference](<https://coreweave.com/careers/job?4604832006&board=coreweave&gh_jid=4604832006>) · 标题 · Inference
- CoreWeave · [Staff Software Engineer, Performance- Weights & Biases](<https://coreweave.com/careers/job?4617013006&board=coreweave&gh_jid=4617013006>) · 正文 · ML infrastructure
- CoreWeave · [Principal Engineer - Perf and Benchmarking](<https://coreweave.com/careers/job?4627302006&board=coreweave&gh_jid=4627302006>) · 正文 · Megatron-LM
- CoreWeave · [Senior Software Engineer I, Inference](<https://coreweave.com/careers/job?4647603006&board=coreweave&gh_jid=4647603006>) · 标题 · Inference
- CoreWeave · [Principal Engineer, Cluster Orchestration](<https://coreweave.com/careers/job?4658799006&board=coreweave&gh_jid=4658799006>) · 正文 · ML infrastructure
- CoreWeave · [Engineering Manager, Launch & Sandboxes](<https://coreweave.com/careers/job?4667333006&board=coreweave&gh_jid=4667333006>) · 正文 · ML infrastructure
- CoreWeave · [Senior Software Engineer II, Inference](<https://coreweave.com/careers/job?4681716006&board=coreweave&gh_jid=4681716006>) · 标题 · Inference
- CoreWeave · [Account Solution Architect](<https://coreweave.com/careers/job?4686696006&board=coreweave&gh_jid=4686696006>) · 正文 · VLLM
- CoreWeave · [Account Solution Architect - Financial Services](<https://coreweave.com/careers/job?4687145006&board=coreweave&gh_jid=4687145006>) · 正文 · VLLM
- CoreWeave · [Senior Specialist Field Engineer - Compute Infrastructure](<https://coreweave.com/careers/job?4688589006&board=coreweave&gh_jid=4688589006>) · 正文 · GPU cluster
- CoreWeave · [Senior Software Engineer - Performance Optimization](<https://coreweave.com/careers/job?4692003006&board=coreweave&gh_jid=4692003006>) · 正文 · NCCL
- CoreWeave · [Senior Software Engineer II, Applied Training](<https://coreweave.com/careers/job?4692028006&board=coreweave&gh_jid=4692028006>) · 正文 · ML infrastructure
- CoreWeave · [Senior Software Engineer, W&B Agent - W&B](<https://coreweave.com/careers/job?4695106006&board=coreweave&gh_jid=4695106006>) · 正文 · ML infrastructure
- CoreWeave · [Senior Software Engineer - GPU Kernel Authoring & Optimization](<https://coreweave.com/careers/job?4697100006&board=coreweave&gh_jid=4697100006>) · 标题 · GPU
- CoreWeave · [Senior Software Engineer - AI Infrastructure Performance Insights & Observability](<https://coreweave.com/careers/job?4702966006&board=coreweave&gh_jid=4702966006>) · 标题 · AI Infrastructure
- CoreWeave · [Principal Solutions Specialist, Inference](<https://coreweave.com/careers/job?4706070006&board=coreweave&gh_jid=4706070006>) · 标题 · Inference
- CoreWeave · [Senior Specialist Field Engineer, Federal Security](<https://coreweave.com/careers/job?4709343006&board=coreweave&gh_jid=4709343006>) · 正文 · GPU infrastructure
- CoreWeave · [Sr. Software Engineer II, Sandboxes & Virtualization](<https://coreweave.com/careers/job?4709392006&board=coreweave&gh_jid=4709392006>) · 正文 · GPU infrastructure
- CoreWeave · [Sr. Software Engineer, Sandboxes & Virtualization](<https://coreweave.com/careers/job?4710738006&board=coreweave&gh_jid=4710738006>) · 正文 · GPU infrastructure
- CoreWeave · [Senior Specialist Field Engineer - Kubernetes](<https://coreweave.com/careers/job?4712768006&board=coreweave&gh_jid=4712768006>) · 正文 · GPU scheduling
- CoreWeave · [Software Engineer, Weave - W&B](<https://coreweave.com/careers/job?4718129006&board=coreweave&gh_jid=4718129006>) · 正文 · ML infrastructure
- CoreWeave · [Knowledge Architect](<https://coreweave.com/careers/job?4722452006&board=coreweave&gh_jid=4722452006>) · 正文 · ML infrastructure
- CoreWeave · [Product Strategy Lead - AI Developer Platform](<https://coreweave.com/careers/job?4726973006&board=coreweave&gh_jid=4726973006>) · 正文 · model serving
- CoreWeave · [Engineering Manager, Security Infrastructure](<https://coreweave.com/careers/job?4729255006&board=coreweave&gh_jid=4729255006>) · 正文 · ML infrastructure
- CoreWeave · [Senior Systems Engineer, Virtualization](<https://coreweave.com/careers/job?4730626006&board=coreweave&gh_jid=4730626006>) · 正文 · GPU infrastructure
- CoreWeave · [Engineering Manager, Object Storage (Caching)](<https://coreweave.com/careers/job?4732097006&board=coreweave&gh_jid=4732097006>) · 正文 · KV Cache
- CoreWeave · [Senior Software Engineer, ML Workflows - W&B](<https://coreweave.com/careers/job?4733505006&board=coreweave&gh_jid=4733505006>) · 正文 · ML infrastructure
- CoreWeave · [Senior Manager, Security Engineering, Offensive Security](<https://coreweave.com/careers/job?4734097006&board=coreweave&gh_jid=4734097006>) · 正文 · GPU infrastructure
- CoreWeave · [Hardware Engineering Manager](<https://coreweave.com/careers/job?4734112006&board=coreweave&gh_jid=4734112006>) · 正文 · GPU infrastructure
- CoreWeave · [Senior Engineer II, Storage](<https://coreweave.com/careers/job?4734487006&board=coreweave&gh_jid=4734487006>) · 正文 · KV cache
- CoreWeave · [Principal White Space Design Engineer](<https://coreweave.com/careers/job?4734721006&board=coreweave&gh_jid=4734721006>) · 正文 · GPU Cluster
- CoreWeave · [Senior Software Engineer II, Inference – Support / FDE](<https://coreweave.com/careers/job?4735208006&board=coreweave&gh_jid=4735208006>) · 标题 · Inference
- CoreWeave · [Senior Software Engineer I, Inference – Support / FDE](<https://coreweave.com/careers/job?4735211006&board=coreweave&gh_jid=4735211006>) · 标题 · Inference
- Crusoe · [Senior Manager, Solutions Engineering](<https://jobs.ashbyhq.com/Crusoe/08d46c47-9fa4-46b5-af0b-89aa8dc289eb>) · 正文 · GPU infrastructure
- Crusoe · [Staff Applied AI Inference Engineer](<https://jobs.ashbyhq.com/Crusoe/0aae94c4-9fe6-4275-be3c-6c397345f7f4>) · 标题 · Inference
- Crusoe · [Senior Cloud Support Engineer - Managed Inference](<https://jobs.ashbyhq.com/Crusoe/36b25aed-0e53-4a38-9dab-b4593f142b23>) · 标题 · Inference
- Crusoe · [Senior Staff Data Center Readiness Engineer](<https://jobs.ashbyhq.com/Crusoe/4b2b006b-9ce8-4b36-bfc1-9be25164ced2>) · 正文 · GPU cluster
- Crusoe · [Senior Staff Solutions Engineer](<https://jobs.ashbyhq.com/Crusoe/4d32d262-c91a-4a1e-ae51-b1c71d1d3e4d>) · 正文 · distributed training
- Crusoe · [Staff Software Engineer, Platform Engineering](<https://jobs.ashbyhq.com/Crusoe/60071b80-d9b6-4dc7-bae2-077e1e0137a4>) · 正文 · GPU infrastructure
- Crusoe · [Senior Staff Software Engineer, DC Infrastructure](<https://jobs.ashbyhq.com/Crusoe/77fd5b64-e64a-4620-a115-fadf37f25e89>) · 正文 · NCCL
- Crusoe · [Staff Network Engineer, BOM & Design Automation (Contract)](<https://jobs.ashbyhq.com/Crusoe/791ee0bd-6ce8-4cc3-8464-9ce1076233bc>) · 正文 · GPU cluster
- Crusoe · [Senior Infrastructure Engineer](<https://jobs.ashbyhq.com/Crusoe/9a183c7b-31d0-4814-8f0f-b0beecfd4922>) · 正文 · NCCL
- Crusoe · [Senior Software Engineer (DCIE)](<https://jobs.ashbyhq.com/Crusoe/a3b40100-cb00-41cb-ac93-fe81bd614c9d>) · 正文 · NCCL
- Crusoe · [Engineering Manager, Data Platform](<https://jobs.ashbyhq.com/Crusoe/a603f157-4346-42a4-82ea-7bd67c11548f>) · 正文 · GPU infrastructure
- Crusoe · [Senior Network Engineer, Network Architecture (Contract)](<https://jobs.ashbyhq.com/Crusoe/bf236466-dee0-482d-bc28-0f8671227aa0>) · 正文 · GPU cluster
- Crusoe · [Senior Staff Optics Engineer, Network Qualification & Strategy](<https://jobs.ashbyhq.com/Crusoe/c0733130-91d2-4efc-be0a-0deb87530f16>) · 正文 · GPU cluster
- Crusoe · [Staff Network Production Engineer, Operations](<https://jobs.ashbyhq.com/Crusoe/db7c5f9a-019f-4bda-8186-14a6716a1b8d>) · 正文 · GPU cluster
- Crusoe · [Senior Cloud Support Engineer - Managed Inference](<https://jobs.ashbyhq.com/Crusoe/f5961d4a-cd6f-49ca-b3cc-e68272fd94e7>) · 标题 · Inference
- IBM · [Backend & AI Infrastructure Engineer (Python, C++)](<https://freehire.me/api/v1/go/backend-ai-infrastructure-engineer-python-c-ibm-opx6p32e?src=web>) · 标题 · AI Infrastructure
- IBM · [Confluent - Staff Software Engineer - Stream Processing & Analytics](<https://freehire.me/api/v1/go/confluent-staff-software-engineer-stream-processing-analytics-ibm-4xbevajg?src=web>) · 正文 · model serving
- IBM · [Managing Consultant, Data Architect](<https://freehire.me/api/v1/go/managing-consultant-data-architect-ibm-egq6pl5f?src=web>) · 正文 · model serving
- IBM · [Managing Consultant, Data Architect](<https://freehire.me/api/v1/go/managing-consultant-data-architect-ibm-ke2qbao7?src=web>) · 正文 · model serving
- IBM · [Senior Consultant, Data Architect](<https://freehire.me/api/v1/go/senior-consultant-data-architect-ibm-aqyejepb?src=web>) · 正文 · model serving
- IBM · [Sr. Consultant, Data Architect](<https://freehire.me/api/v1/go/sr-consultant-data-architect-ibm-lk4uxho3?src=web>) · 正文 · model serving
- Intel · [AI Platforms Engineer](<https://freehire.me/api/v1/go/ai-platforms-engineer-intel-ufcbktbc?src=web>) · 正文 · Inference Platform
- Intel · [AI RnD Engineer, XeSS and Neural Graphics](<https://freehire.me/api/v1/go/ai-rnd-engineer-xess-and-neural-graphics-intel-xnmyrjlt?src=web>) · 正文 · training infrastructure
- Intel · [GPU Design Verification Engineer](<https://freehire.me/api/v1/go/gpu-design-verification-engineer-intel-6zzbsbos?src=web>) · 标题 · GPU
- Intel · [GPU Design Verification Engineer](<https://freehire.me/api/v1/go/gpu-design-verification-engineer-intel-vjl2ujzy?src=web>) · 标题 · GPU
- Intel · [Research PhD Intern - AI Systems](<https://freehire.me/api/v1/go/research-phd-intern-ai-systems-intel-gfr5pbup?src=web>) · 正文 · vLLM
- Microsoft · [Principal Machine Learning Engineer](<https://freehire.me/api/v1/go/principal-machine-learning-engineer-microsoft-thcne2wl?src=web>) · 正文 · distributed training
- Microsoft · [Principal Software Engineer, AI Gateway (AI Infrastructure & Performance)](<https://freehire.me/api/v1/go/principal-software-engineer-ai-gateway-ai-infrastructure-performance-microsoft-2jla6l7c?src=web>) · 标题 · AI Infrastructure
- Microsoft · [Principal Software Engineer, AI Infrastructure - Performance](<https://freehire.me/api/v1/go/principal-software-engineer-ai-infrastructure-performance-microsoft-c2o5bqno?src=web>) · 标题 · AI Infrastructure
- Microsoft · [Principal Software Engineer](<https://freehire.me/api/v1/go/principal-software-engineer-microsoft-adhhnfnm?src=web>) · 正文 · NCCL
- Microsoft · [Principal Software Engineer](<https://freehire.me/api/v1/go/principal-software-engineer-microsoft-zksi2ymv?src=web>) · 正文 · Inference Platform
- Microsoft · [Research Intern - AI GPU Optimization for Inference](<https://freehire.me/api/v1/go/research-intern-ai-gpu-optimization-for-inference-microsoft-oddzpakh?src=web>) · 标题 · GPU
- Microsoft · [Research Intern - AI Systems Architecture & Codesign](<https://freehire.me/api/v1/go/research-intern-ai-systems-architecture-codesign-microsoft-wrzqc7iq?src=web>) · 正文 · CUDA kernels
- Microsoft · [Research Intern - Algorithms for Inference Acceleration](<https://freehire.me/api/v1/go/research-intern-algorithms-for-inference-acceleration-microsoft-53jrarxg?src=web>) · 标题 · Inference
- Microsoft · [Research Intern - Compiler and Runtime Optimization of LLM Inference](<https://freehire.me/api/v1/go/research-intern-compiler-and-runtime-optimization-of-llm-inference-microsoft-jvtzlmka?src=web>) · 标题 · Inference
- Microsoft · [Senior Applied Scientist](<https://freehire.me/api/v1/go/senior-applied-scientist-microsoft-tiweq2sh?src=web>) · 正文 · inference optimization
- Microsoft · [Senior Principal Software Engineer, AI Infrastructure - Performance](<https://freehire.me/api/v1/go/senior-principal-software-engineer-ai-infrastructure-performance-microsoft-qqlwgf6e?src=web>) · 标题 · AI Infrastructure
- Microsoft · [Senior Security Software Engineer](<https://freehire.me/api/v1/go/senior-security-software-engineer-microsoft-4xvup2rt?src=web>) · 正文 · GPU infrastructure
- Microsoft · [Senior Software Engineer - AI Infrastructure, System Software](<https://freehire.me/api/v1/go/senior-software-engineer-ai-infrastructure-system-software-microsoft-e3xtiwyt?src=web>) · 标题 · AI Infrastructure
- Microsoft · [Senior Software Engineer](<https://freehire.me/api/v1/go/senior-software-engineer-microsoft-7pr343ho?src=web>) · 正文 · NCCL
- Microsoft · [Software Engineer II - AI Infrastructure](<https://freehire.me/api/v1/go/software-engineer-ii-ai-infrastructure-microsoft-3jh7ccvy?src=web>) · 标题 · AI Infrastructure
- Microsoft · [Software Engineer](<https://freehire.me/api/v1/go/software-engineer-microsoft-hshx3ei3?src=web>) · 正文 · distributed training
- Oracle · [Director, Data Center GPU Handover](<https://freehire.me/api/v1/go/director-data-center-gpu-handover-oracle-jrywwk4b?src=web>) · 标题 · GPU
- Oracle · [Director, Strategic Customer Engineering](<https://freehire.me/api/v1/go/director-strategic-customer-engineering-oracle-4rizh75x?src=web>) · 正文 · GPU infrastructure
- Oracle · [Lead Principal AI Systems Engineer (OCI/AI Infrastructure)](<https://freehire.me/api/v1/go/lead-principal-ai-systems-engineer-oci-ai-infrastructure-oracle-k7drh6aq?src=web>) · 标题 · AI Infrastructure
- Oracle · [Lead Principal Data Center Low Voltage Engineer](<https://freehire.me/api/v1/go/lead-principal-data-center-low-voltage-engineer-oracle-yyoyppqo?src=web>) · 正文 · GPU Infrastructure
- Oracle · [Lead Principal Electrical Engineer, GPU Systems](<https://freehire.me/api/v1/go/lead-principal-electrical-engineer-gpu-systems-oracle-db3asa6y?src=web>) · 标题 · GPU
- Oracle · [Lead Principal Network Developer - AI Infrastructure](<https://freehire.me/api/v1/go/lead-principal-network-developer-ai-infrastructure-oracle-7zuxd3de?src=web>) · 标题 · AI Infrastructure
- Oracle · [Manager, Site Reliability Engineering](<https://freehire.me/api/v1/go/manager-site-reliability-engineering-oracle-cbnr6i2g?src=web>) · 正文 · ML infrastructure
- Oracle · [Principal Core Infrastructure Engineer, AI Networking](<https://freehire.me/api/v1/go/principal-core-infrastructure-engineer-ai-networking-oracle-qyuxwbtt?src=web>) · 标题 · AI Networking
- Oracle · [Principal Core Infrastructure Engineer, GPU Data Plane](<https://freehire.me/api/v1/go/principal-core-infrastructure-engineer-gpu-data-plane-oracle-7exqzstx?src=web>) · 标题 · GPU
- Oracle · [Principal Core Infrastructure Engineer - Nashville](<https://freehire.me/api/v1/go/principal-core-infrastructure-engineer-nashville-oracle-xutb4kdg?src=web>) · 正文 · GPU infrastructure
- Oracle · [Principal Core Infrastructure Engineer](<https://freehire.me/api/v1/go/principal-core-infrastructure-engineer-oracle-crki3lrn?src=web>) · 正文 · inference infrastructure
- Oracle · [Principal Data Center Low Voltage Engineer](<https://freehire.me/api/v1/go/principal-data-center-low-voltage-engineer-oracle-cs4thk2w?src=web>) · 正文 · GPU Infrastructure
- Oracle · [Principal Software Engineer - AI Infrastructure](<https://freehire.me/api/v1/go/principal-software-engineer-ai-infrastructure-oracle-muv2ksie?src=web>) · 标题 · AI Infrastructure
- Oracle · [Senior Core Infrastructure Engineer](<https://freehire.me/api/v1/go/senior-core-infrastructure-engineer-oracle-p34um4ji?src=web>) · 正文 · model serving
- Oracle · [Senior Machine Learning Engineer](<https://freehire.me/api/v1/go/senior-machine-learning-engineer-oracle-orrfcosv?src=web>) · 正文 · model serving
- Oracle · [Senior Manager, Core Infrastructure Engineering](<https://freehire.me/api/v1/go/senior-manager-core-infrastructure-engineering-oracle-yqekek4q?src=web>) · 正文 · inference infrastructure
- Oracle · [Senior Network Developer (AI Infrastructure)](<https://freehire.me/api/v1/go/senior-network-developer-ai-infrastructure-oracle-6xpwikex?src=web>) · 标题 · AI Infrastructure
- Oracle · [Senior Software Engineer, Core Infrastructure](<https://freehire.me/api/v1/go/senior-software-engineer-core-infrastructure-oracle-mwgsha6a?src=web>) · 正文 · GPU infrastructure
- Qualcomm · [Director, GPU Product Management](<https://freehire.me/api/v1/go/director-gpu-product-management-qualcomm-k6jbpzlg?src=web>) · 标题 · GPU
- Qualcomm · [GPU ASICS Engineer, Principal](<https://freehire.me/api/v1/go/gpu-asics-engineer-principal-qualcomm-s3hq3krw?src=web>) · 标题 · GPU
- Qualcomm · [GPU DE Engineer](<https://freehire.me/api/v1/go/gpu-de-engineer-qualcomm-6lcldeia?src=web>) · 标题 · GPU
- Qualcomm · [Staff Engineer, AI Platform Development](<https://freehire.me/api/v1/go/staff-engineer-ai-platform-development-qualcomm-kpv5bhic?src=web>) · 标题 · AI Platform
- Salesforce · [Lead AI Engineer - Agent Optimization & RL](<https://freehire.me/api/v1/go/lead-ai-engineer-agent-optimization-rl-salesforce-vtlb7pom?src=web>) · 正文 · distributed training
- Salesforce · [Senior Director, Architect (Availability & Resiliency)](<https://freehire.me/api/v1/go/senior-director-architect-availability-resiliency-salesforce-jtclcoue?src=web>) · 正文 · inference infrastructure
- Salesforce · [Senior Member of Technical Staff - AI Research (SMTS)](<https://freehire.me/api/v1/go/senior-member-of-technical-staff-ai-research-smts-salesforce-ksq2cjz2?src=web>) · 正文 · distributed training
- Salesforce · [Sr. Director, Architect - Availability & Resiliency](<https://freehire.me/api/v1/go/sr-director-architect-availability-resiliency-salesforce-3z65fto7?src=web>) · 正文 · inference infrastructure
- Tencent · [LLM Inference Platform Engineer](<https://freehire.me/api/v1/go/llm-inference-platform-engineer-tencent-lznrz5bn?src=web>) · 标题 · Inference
- Tencent · [Principal Multimodal Large Model Data Engineer](<https://freehire.me/api/v1/go/principal-multimodal-large-model-data-engineer-tencent-rmpoloco?src=web>) · 正文 · GPU scheduling
- TikTok · [AI Infrastructure Engineer - Recommendation & LLM](<https://freehire.me/api/v1/go/ai-infrastructure-engineer-recommendation-llm-tiktok-ausftezr?src=web>) · 标题 · AI Infrastructure
- TikTok · [Applied Scientist - Trust and Safety (Multimodal Foundation Model) - Global Frontier Tech Recruitment Program - 2027 Start (PhD)](<https://www.adzuna.com/details/6011088412?utm_medium=api&utm_source=aa2b179f>) · 正文 · deepspeed
- TikTok · [Research Engineer Graduate (Privacy Innovation Lab) - 2027 Start (PhD)](<https://freehire.me/api/v1/go/research-engineer-graduate-privacy-innovation-lab-2027-start-phd-tiktok-4u3yhdlf?src=web>) · 正文 · distributed training
- TikTok · [Research Engineer Graduate (Privacy Innovation Lab) - 2027 Start (PhD)](<https://freehire.me/api/v1/go/research-engineer-graduate-privacy-innovation-lab-2027-start-phd-tiktok-yznur2jq?src=web>) · 正文 · distributed training
- TikTok · [Research Scientist / AI Software Engineer, LLM/Agent Platform - TikTok - Content Ecology AI Innovation & Platform - TikTok Content Ecology](<https://freehire.me/api/v1/go/research-scientist-ai-software-engineer-llm-agent-platform-tiktok-content-ecology-ai-innovation-platform-tiktok-content-ecology-tiktok-laryh5sl?src=web>) · 正文 · ML infrastructure
- TikTok · [Research Scientist - TikTok E-Commerce Recommendation Foundation](<https://freehire.me/api/v1/go/research-scientist-tiktok-e-commerce-recommendation-foundation-tiktok-jzuzggnd?src=web>) · 正文 · inference optimization
- TikTok · [Senior Machine Learning Engineer (Multiple Positions)](<https://freehire.me/api/v1/go/senior-machine-learning-engineer-multiple-positions-tiktok-e42a5cfi?src=web>) · 正文 · distributed training
- TikTok · [Senior Software Engineer, LLM Post-Training (Multimedia Arch)](<https://freehire.me/api/v1/go/senior-software-engineer-llm-post-training-multimedia-arch-tiktok-rs6zxurp?src=web>) · 正文 · distributed training
