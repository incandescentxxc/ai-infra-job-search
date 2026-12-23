# Phase 2 · 小公司岗位数量复核

**27 家观察组中，23 家粗筛留存不超过 50 条，中位数 14 条。** 811 条美国初检记录中，旧规则保留 674 条。逐条看标题后，我建议优先读其中 183 条的完整 JD。按公司和规范化标题归并后为 176 组。这个人工复核结果供比较过滤方案，尚未验证每份 JD。

## 范围与分母

使用 [Phase 2 同一份快照](PHASE2_EXPERIMENT.md)。先搁置 10 家大型科技企业（Apple、Microsoft、Oracle、IBM、Salesforce、TikTok、Tencent、AMD、Intel、Qualcomm），它们共占 3,081 条留存。再单列招聘量较大的 CoreWeave（227）和 Crusoe（165）。其余 27 家作为观察组，包含芯片公司及云厂商，未按实际员工人数认定规模。只搁置前 10 家时，余下 29 家共 1,066 条。

## 为什么有四家超过 50 条

- **Etched** 的 108 条中，Software 部门有 23 条，Operations 21 条、ASIC 20 条、Production 9 条。CNC Machinist 和 Commercial Counsel 也通过了粗筛。
- **Cerebras** 的 93 条中，Software Engineering 有 37 条，Hardware 有 25 条、Datacenters 有 12 条。保留记录里还能找到 Accounting Manager。
- **Tenstorrent** 的 79 条含大量 CPU 验证、物理设计、供应链和法务职位。例如 Operations: Legal 部门无法命中 Legal 的精确匹配。
- **IREN** 的 52 条来自 Freehire，缺少部门字段。包括机房施工、现场安全和仓库岗位。

## 重复发布的影响

按同公司、同标题（忽略大小写和多余空格）合并，674 条变成 651 组。再要求正文也一致，仅找到 8 条重复记录（MatX 5、GMI Cloud 2、Tenstorrent 1）。所有 674 条都有超过 200 字符的正文，正文仅做大小写和空白归一，未识别不同模板下的近似文案。不能从记录数推断实际招聘人数。

## 按公司核对

“优先读 JD”是根据标题人工挑选的推理、训练、软件平台、GPU 内核、编译器、网络和相邻系统岗位，含管理和 Staff。纯芯片电路、机械、施工和商业职能暂缓。未入选的泛技术标题可能有漏选，不能据此直接自动淘汰。

| 公司 | 美国初检 | 原粗筛保留 | 不同标题 | 标题和正文均重复的多余记录 | 优先读 JD |
|---|---:|---:|---:|---:|---:|
| Etched | 122 | 108 | 102 | 0 | 26 |
| Cerebras | 101 | 93 | 90 | 0 | 34 |
| Tenstorrent | 87 | 79 | 76 | 1 | 6 |
| IREN | 54 | 52 | 49 | 0 | 10 |
| MatX | 52 | 47 | 42 | 5 | 8 |
| TensorWave | 47 | 34 | 34 | 0 | 15 |
| Snorkel AI | 41 | 33 | 33 | 0 | 7 |
| Reflection | 40 | 32 | 32 | 0 | 16 |
| NormalComputing | 32 | 31 | 31 | 0 | 6 |
| DensityAI | 32 | 25 | 25 | 0 | 2 |
| Inferact | 28 | 21 | 20 | 0 | 13 |
| GMI Cloud | 35 | 19 | 17 | 2 | 8 |
| OpenRouter | 28 | 17 | 17 | 0 | 3 |
| Prior Labs | 20 | 14 | 14 | 0 | 6 |
| Groq | 11 | 11 | 11 | 0 | 3 |
| The San Francisco Compute Company | 15 | 11 | 11 | 0 | 3 |
| Vultr | 10 | 10 | 10 | 0 | 2 |
| adaption | 10 | 8 | 8 | 0 | 3 |
| Axelera AI | 6 | 6 | 6 | 0 | 0 |
| PaleBlueDot AI | 6 | 6 | 6 | 0 | 4 |
| Parasail | 10 | 4 | 4 | 0 | 1 |
| Bretton AI | 5 | 3 | 3 | 0 | 2 |
| Inworld AI | 3 | 3 | 3 | 0 | 1 |
| Velaura AI | 3 | 3 | 3 | 0 | 0 |
| ScaleDown | 2 | 2 | 2 | 0 | 2 |
| true foundry | 10 | 2 | 2 | 0 | 2 |
| AI21 Labs | 1 | 0 | 0 | 0 | 0 |
| **合计** | **811** | **674** | **651** | **8** | **183** |

## 建议的下一轮验证

以公司为单位维护少量部门映射，例如 Etched 的 Software、Cerebras 的 Software Engineering 直接进入候选。对 Hardware、Research、Platform、无部门和其他混合部门，使用职位名称补选系统软件、内核、推理、训练、编译器及相关管理岗位。抽查暂缓组的 JD，优先检查含糊的 MTS 和软硬件交叉岗位，量化误排后再修改正式规则。

## 优先阅读清单

标题相同的多条记录按原始申请入口列出。链接来自当时快照，可能随时间失效。

### Etched

- [MTS, Supercomputing Networking](<https://jobs.ashbyhq.com/Etched/57f67bcc-7913-4ecd-8224-40e560163202>) · San Jose
- [Accelerator Software Engineer](<https://jobs.ashbyhq.com/Etched/8e280db7-f954-4467-b3ea-b9b4386d6632>) · San Jose
- [Accelerator Software Engineer, Diagnostics and Debug](<https://jobs.ashbyhq.com/Etched/b03b607d-88ef-4871-8496-98cfee9cef4b>) · San Jose; Taipei
- [Build Engineer](<https://jobs.ashbyhq.com/Etched/4020db7a-1ec0-48e3-9bbd-f1337c63a403>) · San Jose
- [Chip Simulation Software Engineer](<https://jobs.ashbyhq.com/Etched/29b303b2-f1a5-4799-a0b2-e86e28289a9b>) · San Jose
- [Chip Simulation Software Intern](<https://jobs.ashbyhq.com/Etched/27e5bd6b-9357-45f0-9e79-cfa2bf4eeba8>) · San Jose
- [Core Engineering Intern](<https://jobs.ashbyhq.com/Etched/494546ec-de37-46a2-b450-692c23b7b0c8>) · San Jose
- [Developer Experience Engineer](<https://jobs.ashbyhq.com/Etched/3f83fd5f-5e50-403a-9a03-7ddb56502f49>) · San Jose
- [Firmware Engineer](<https://jobs.ashbyhq.com/Etched/a735c757-7d39-47de-9329-77d6362b5547>) · Austin
- [Firmware Intern](<https://jobs.ashbyhq.com/Etched/699f3ab2-07e4-466c-9d76-3d4a3abb4ebc>) · San Jose
- [Head of Inference Performance Visibility](<https://jobs.ashbyhq.com/Etched/6c60c888-1b0e-4fc8-b78a-31b9c994a0f4>) · San Jose
- [Head of Performance Benchmarking](<https://jobs.ashbyhq.com/Etched/356c6ae0-d591-48a2-adf4-05f271b64937>) · San Jose
- [IA Research Engineer Intern](<https://jobs.ashbyhq.com/Etched/05d67dff-a7a4-4ece-a809-3200d95e7440>) · San Jose
- [Inference Intern](<https://jobs.ashbyhq.com/Etched/6f23713f-5409-45b7-aae8-adb8710cdbc3>) · San Jose
- [Inference Software Engineer](<https://jobs.ashbyhq.com/Etched/0f9c0162-97c6-4be6-9cb7-d9afdcf0fa7c>) · San Jose
- [Infrastructure Engineer - Labs](<https://jobs.ashbyhq.com/Etched/b4ad6323-3d69-4881-a2db-e3967afbae65>) · San Jose
- [Infrastructure Engineer, Factory Acceleration](<https://jobs.ashbyhq.com/Etched/38d0fd18-2ac1-4825-8182-5d235b266ea3>) · San Jose; Taipei
- [Infrastructure Software Engineer](<https://jobs.ashbyhq.com/Etched/1c03c13b-6f2e-44e7-b5bd-b7628412f8b9>) · San Jose
- [Kernel Driver Software Engineer](<https://jobs.ashbyhq.com/Etched/283c88a9-0031-4232-a5b3-1103c2af4100>) · San Jose
- [Performance Modeling Engineer](<https://jobs.ashbyhq.com/Etched/69e75a95-6476-452d-bb41-86ac7ce52a98>) · San Jose
- [Performance Tools Intern](<https://jobs.ashbyhq.com/Etched/f02e8035-7dc9-4b0c-aab7-75bbb4e975b8>) · San Jose
- [Silicon Validation Engineer, Software](<https://jobs.ashbyhq.com/Etched/82622c6f-9b8f-44d1-b8fc-2d4634f5abbf>) · San Jose
- [Software Engineer, Inference Profiling Tools](<https://jobs.ashbyhq.com/Etched/610c3836-9798-46ea-931a-02bb95b29467>) · San Jose
- [Supercomputing Engineer, Fleet Software](<https://jobs.ashbyhq.com/Etched/5726311f-4db2-4c95-8628-d9c8f0f9639d>) · San Jose
- [Systems Engineer, Datacenter Networking](<https://jobs.ashbyhq.com/Etched/b3df12eb-21b0-4111-8c2b-983747fed89e>) · San Jose
- [Systems Engineer, Deployment and Automation](<https://jobs.ashbyhq.com/Etched/37798f2c-d2d8-4911-bd5a-41b0f6f7c238>) · San Jose

### Cerebras

- [AI Engineer](<https://jobs.ashbyhq.com/cerebras/c6f607ce-306c-4deb-8825-4175201a7cd4>) · Sunnyvale, CA
- [AI Fleet Platform Software Engineer](<https://jobs.ashbyhq.com/cerebras/89ed36d3-d7e4-4c41-b466-2e39a30a84f4>) · Sunnyvale, CA; Toronto, CAN
- [AI Inference Core - Senior SDET, Release Integration Testing](<https://jobs.ashbyhq.com/cerebras/08ffd14b-cb60-4916-9946-735e49594308>) · Sunnyvale, CA; Toronto, CAN
- [AI Inference Core - Software Integration Engineer](<https://jobs.ashbyhq.com/cerebras/90879967-1071-4d05-9180-6e18023ed887>) · Sunnyvale, CA; Toronto, CAN
- [AI Inference Core - Technical Lead Manager, Release Qual & Integration](<https://jobs.ashbyhq.com/cerebras/af87f29d-7ae1-4306-b6b0-61b21971b456>) · Sunnyvale, CA; Toronto, CAN
- [Cloud Infrastructure Engineer](<https://jobs.ashbyhq.com/cerebras/315e96ea-e64d-4096-b9ba-c0025cf796f6>) · Sunnyvale, CA
- [Cluster Operations Software Engineer](<https://jobs.ashbyhq.com/cerebras/f25b9677-32fa-41ed-84d1-0ed704a98533>) · Sunnyvale, CA; Toronto, CAN; Bengaluru, IND
- [CoDesign & NextGen - New College Grad](<https://jobs.ashbyhq.com/cerebras/987d7f64-c957-4c8f-b89d-2f9d64738507>) · Sunnyvale, CA
- [CoDesign & NextGen Performance Engineer](<https://jobs.ashbyhq.com/cerebras/6c6a842b-0061-4424-ad90-12a926acb30f>) · Sunnyvale, CA; Toronto, CAN
- [Infrastructure Systems Engineer – Linux, Storage & Automation](<https://jobs.ashbyhq.com/cerebras/dbb21f89-1e93-4142-99da-8fe7c5d62e8b>) · Sunnyvale, CA
- [Kernel Engineer](<https://jobs.ashbyhq.com/cerebras/1fd0045d-8469-4dc6-ab13-d4fd0bf26f8b>) · Sunnyvale, CA
- [Kernel Engineer](<https://jobs.ashbyhq.com/cerebras/9c7da4b8-446b-4bf2-8d07-23241590bf2e>) · Sunnyvale, CA
- [ML Algorithm Mapping and Performance Engineer, Core ML](<https://jobs.ashbyhq.com/cerebras/fe581188-2bc1-4fce-856d-2df0936a7f56>) · Sunnyvale, CA
- [ML Runtime and Kernel Engineer - Core ML](<https://jobs.ashbyhq.com/cerebras/d6df4a44-a05f-4fac-b012-6d2e8bb981f6>) · Sunnyvale, CA; Toronto, CAN
- [Senior Backend Engineer, Inference Cloud](<https://jobs.ashbyhq.com/cerebras/2e8dc5fb-ffe2-44d7-ad37-6fb2f1a88351>) · Sunnyvale, CA; Toronto, CAN
- [Senior Inference ML API SDET](<https://jobs.ashbyhq.com/cerebras/cf45f13c-b6a9-4df2-b6c3-eefea14a024f>) · Sunnyvale, CA; Toronto, CAN
- [Senior Software Development Engineer in Test (SDET)  - AI Cluster](<https://jobs.ashbyhq.com/cerebras/708b4906-c873-40a1-9b6d-71b6fdda326e>) · Sunnyvale, CA
- [Senior Software Engineer, Inference Cloud](<https://jobs.ashbyhq.com/cerebras/5f0910ab-d750-4dd4-af43-21446237b45c>) · Sunnyvale, CA
- [Senior Software Engineer, ML API – AI Inference](<https://jobs.ashbyhq.com/cerebras/e391dd3c-5908-4533-93f3-fe471187dfa9>) · Toronto, CAN; Sunnyvale, CA
- [Senior Staff AI Accelerator Performance Architect](<https://jobs.ashbyhq.com/cerebras/d1754f03-8011-40ff-b85c-691abf23d59c>) · Sunnyvale, CA
- [Senior Staff AWS Platform Engineer](<https://jobs.ashbyhq.com/cerebras/8318fcc4-cda9-426c-8ff5-9c8c01408268>) · Sunnyvale, CA; Toronto, CAN
- [Software Engineer - Host and Network IO](<https://jobs.ashbyhq.com/cerebras/e62f91e4-3079-45aa-87ff-b848b56c54e6>) · Sunnyvale, CA; Toronto, CAN
- [Software Engineer, Cluster Deployment](<https://jobs.ashbyhq.com/cerebras/63b9c135-ce5d-4898-8e4d-9422d39e4ca6>) · Sunnyvale, CA
- [Software Engineer, GPU Inference](<https://jobs.ashbyhq.com/cerebras/1c8cdbc4-bd74-46df-9645-bb910eaa7a37>) · Sunnyvale, CA; Toronto, CAN
- [Software Engineer, Inference Platform](<https://jobs.ashbyhq.com/cerebras/80775253-7fba-4a3b-87ee-0e70ce8e995c>) · Sunnyvale, CA; Toronto, CAN
- [Sr. Network Development Engineer](<https://jobs.ashbyhq.com/cerebras/b1026ed1-1134-48cc-a8ad-780241ca7651>) · Sunnyvale, CA; Norway; Toronto, CAN; Finland
- [Staff AWS Platform Engineer](<https://jobs.ashbyhq.com/cerebras/2b22599f-b1ee-46ef-8684-1475bc49bac0>) · Sunnyvale, CA; Toronto, CAN
- [Staff GPU Inference SDET](<https://jobs.ashbyhq.com/cerebras/74abc38e-f2c8-4c9b-bda2-945dea2c365d>) · Sunnyvale, CA; Toronto, CAN
- [Staff Software Engineer - Tools & Infrastructure / DevOps](<https://jobs.ashbyhq.com/cerebras/bc6bb81e-6ade-49a7-b76e-5123d87bcbba>) · Sunnyvale, CA; Toronto, CAN
- [Staff Software Engineer - Tools & Infrastructure / DevOps](<https://jobs.ashbyhq.com/cerebras/c0d8fa46-fd9e-49b5-80c9-040bbd0da916>) · Sunnyvale, CA; Toronto, CAN
- [Staff Software Engineer, GPU Inference](<https://jobs.ashbyhq.com/cerebras/b418fbca-9a33-4ac5-adb3-24dd57b1c678>) · Toronto, CAN; Sunnyvale, CA
- [Staff Software Engineer, Inference API](<https://jobs.ashbyhq.com/cerebras/78f1098a-6022-40ba-b7a0-948711921de2>) · Sunnyvale, CA; Toronto, CAN
- [Staff Software Engineer, Inference Platform](<https://jobs.ashbyhq.com/cerebras/ef15b7be-2fa3-4343-81aa-47ef65171af0>) · Sunnyvale, CA; Toronto, CAN
- [Staff Software Engineer, Observability](<https://jobs.ashbyhq.com/cerebras/022da778-f070-4f97-9c6b-b2622ef8b7b7>) · Sunnyvale, CA

### Tenstorrent

- [Datacenter & Agentic AI Workload Performance Optimization Engineer](<https://job-boards.greenhouse.io/tenstorrent/jobs/5257063007>) · Santa Clara, California, United States; Toronto, Ontario, Canada
- [Infrastructure Automation Engineer, Metal](<https://job-boards.greenhouse.io/tenstorrent/jobs/5105201007>) · Austin, Texas, United States; Santa Clara, California, United States; Toronto, Ontario, Canada
- [RISC-V AI / HPC & Agentic Software Engineering Lead](<https://job-boards.greenhouse.io/tenstorrent/jobs/5056085007>) · Santa Clara, California, United States
- [Senior Linux Platform Engineer, RISC-V](<https://job-boards.greenhouse.io/tenstorrent/jobs/5324520007>) · Austin, Texas, United States; Boston, Massachusetts, United States; Santa Clara, California, United States; Toronto, Ontario, Canada
- [Software Engineer, Acceleration Kernel Development](<https://job-boards.greenhouse.io/tenstorrent/jobs/4155609007>) · Santa Clara, California, United States; Toronto, Ontario, Canada
- [Sr. Engineer, Performance Infrastructure (RISC-V)](<https://job-boards.greenhouse.io/tenstorrent/jobs/5248013007>) · Australia; Santa Clara, California, United States

### IREN

- [Director, Cloud Platform Operations](<https://freehire.me/api/v1/go/director-cloud-platform-operations-iren-gi2cejht?src=web>) · Remote, Texas, United States
- [Operations Engineer I, HPC](<https://freehire.me/api/v1/go/operations-engineer-i-hpc-iren-63c4xt6k?src=web>) · Fort Worth, Texas, United States
- [Operations Engineer I, Network](<https://freehire.me/api/v1/go/operations-engineer-i-network-iren-gjsj4ate?src=web>) · Fort Worth, Texas, United States
- [Operations Engineer II, HPC](<https://freehire.me/api/v1/go/technical-operations-engineer-systems-fabric-iren-acl2wpff?src=web>) · Remote, Texas, United States
- [Senior Manager, Chaos Engineering](<https://freehire.me/api/v1/go/senior-manager-chaos-engineering-iren-xcay7ivt?src=web>) · Remote, Texas, United States
- [Senior Network Engineer (AI HPC)](<https://freehire.me/api/v1/go/senior-network-engineer-ai-hpc-iren-krixbcni?src=web>) · Childress, Texas, United States
- [Senior Network Engineer (AI HPC)](<https://freehire.me/api/v1/go/senior-network-engineer-ai-hpc-iren-nu3dlnei?src=web>) · Seattle, Washington, United States
- [Software Development Manager, Platform Engineering (Kubernetes Platform)](<https://freehire.me/api/v1/go/software-development-manager-platform-engineering-kubernetes-platform-iren-dlmaroar?src=web>) · US
- [Software Development Manager, Platform Engineering (Kubernetes Platform)](<https://freehire.me/api/v1/go/software-development-manager-platform-engineering-kubernetes-platform-iren-lwumanc4?src=web>) · Seattle, WA
- [Staff Network Engineer (AI HPC)](<https://freehire.me/api/v1/go/staff-network-engineer-ai-hpc-iren-bv4qpko3?src=web>) · Seattle, WA

### MatX

- [Firmware Engineer - Platform & Board Management](<https://jobs.ashbyhq.com/matx/7684942f-9486-4f8e-a0d1-8749901ae48c>) · Mountain View
- [Infrastructure Engineer, AI Tooling](<https://jobs.ashbyhq.com/matx/f63c692f-297c-4bf1-955d-cc0e808289bf>) · Remote
- [Lead Software Engineer, Kernels](<https://jobs.ashbyhq.com/matx/251357c8-6176-4a12-bac4-2d85fcc87e24>) · Mountain View
- [Runtime Engineer](<https://jobs.ashbyhq.com/matx/83eeb688-261b-4723-8f3f-90475a6e10cf>) · Mountain View
- [Rust SW-Silicon Co-verification Engineer](<https://jobs.ashbyhq.com/matx/54a20839-9e7f-49c2-9f22-198cee29b590>) · Mountain View
- [Software Engineer - Kernels](<https://jobs.ashbyhq.com/matx/8b70cc48-860a-45e9-9683-513a17e6f3d9>) · Mountain View; Remote
- [Software Engineer, AI Tooling](<https://jobs.ashbyhq.com/matx/4d6a4a63-2430-4ada-86b7-4c17cecad6b5>) · Mountain View
- [System Software Engineer, Linux Driver and Driver Adjacent](<https://jobs.ashbyhq.com/matx/22b757ee-40cd-455e-8b66-4334abf8fbc8>) · Mountain View

### TensorWave

- [ML Engineer, Developer Ecosystem](<https://jobs.ashbyhq.com/TensorWave/ae435bd5-fe8e-49c7-9d64-53034dc0ff45>) · Remote (Bay Area)
- [ML Performance Engineer](<https://jobs.ashbyhq.com/TensorWave/e0ca2ee5-4419-4e7f-b7d6-e90996970809>) · Las Vegas, Nevada
- [Network Monitoring - Senior Software Engineer](<https://jobs.ashbyhq.com/TensorWave/3faa0ab0-5fdd-4f67-a21f-54359e8246fd>) · Remote
- [Operations Engineer](<https://jobs.ashbyhq.com/TensorWave/29520054-32ae-4adf-a746-82059bcf1a12>) · Las Vegas, Nevada
- [Principal Network Engineer](<https://jobs.ashbyhq.com/TensorWave/8e093bc7-8760-4130-8202-b9614df24ca8>) · Remote
- [Senior Machine Learning Engineer](<https://jobs.ashbyhq.com/TensorWave/a8d30c84-6cda-4504-ae3d-f427b46d42c3>) · Las Vegas, Nevada; Remote
- [Senior Manager, Network Monitoring](<https://jobs.ashbyhq.com/TensorWave/313be161-1708-4c1b-8b77-94028c64d6ae>) · Remote
- [Senior Network Automation Engineer](<https://jobs.ashbyhq.com/TensorWave/f9f4e544-5a00-468f-b684-60b0908cc63f>) · Las Vegas, Nevada
- [Senior Network Development Engineer, Edge](<https://jobs.ashbyhq.com/TensorWave/e018850e-457b-4890-9b96-005e7edff603>) · Remote
- [Senior Network Engineer - Operations](<https://jobs.ashbyhq.com/TensorWave/c6f45513-a616-457a-9e4e-d0bcbbcf8882>) · Remote
- [Senior Staff Infrastructure Engineer - Virtualization](<https://jobs.ashbyhq.com/TensorWave/8d51aebf-8184-452c-bff0-fbfe20ee7040>) · Remote
- [Senior Staff Infrastructure Engineer – Kubernetes Platform](<https://jobs.ashbyhq.com/TensorWave/4932c835-6d13-4770-b3e6-802bb48cfc57>) · Remote
- [Staff Database Engineer](<https://jobs.ashbyhq.com/TensorWave/05cf7bbf-7dfc-475d-96fe-fd4da15a2564>) · Remote
- [Staff Network Engineer](<https://jobs.ashbyhq.com/TensorWave/ffbb8ec2-16e8-4f5c-91ff-bf60786e4f47>) · Remote
- [WAN & Backbone Senior Network Engineer](<https://jobs.ashbyhq.com/TensorWave/b16e3691-95fa-4f92-8f68-1659556282a8>) · Remote

### Snorkel AI

- [Engineering Manager, Backend API](<https://job-boards.greenhouse.io/snorkelai/jobs/6300799004?gh_jid=6300799004>) · New York City, NY (Hybrid); San Francisco, CA (Hybrid)
- [Engineering Manager, Data Delivery](<https://job-boards.greenhouse.io/snorkelai/jobs/6254371004?gh_jid=6254371004>) · New York City, NY (Hybrid); San Francisco, CA (Hybrid)
- [Senior / Staff Software Engineer — AI / ML](<https://job-boards.greenhouse.io/snorkelai/jobs/6208931004?gh_jid=6208931004>) · New York City, NY (Hybrid); San Francisco, CA (Hybrid)
- [Senior / Staff Software Engineer — Product (Backend-Focused)](<https://job-boards.greenhouse.io/snorkelai/jobs/6204036004?gh_jid=6204036004>) · San Francisco, CA (Hybrid)
- [Senior Software Engineer](<https://job-boards.greenhouse.io/snorkelai/jobs/6254291004?gh_jid=6254291004>) · United States (Remote)
- [Staff / Principal Software Engineer — Platform](<https://job-boards.greenhouse.io/snorkelai/jobs/6148958004?gh_jid=6148958004>) · New York City, NY (Hybrid); San Francisco, CA (Hybrid)
- [Staff Software Engineer — AI Platform](<https://job-boards.greenhouse.io/snorkelai/jobs/6185944004?gh_jid=6185944004>) · New York City, NY (Hybrid); San Francisco, CA (Hybrid)

### Reflection

- [Member of Technical Staff - Engineering Lead, Compute Platform](<https://jobs.ashbyhq.com/reflectionai/09d9bfdb-2aa7-4fe7-b133-3d3d3fe2a0cb>) · San Francisco, CA; London; New York, NY
- [Member of Technical Staff - Engineering Lead, Data Acquisition](<https://jobs.ashbyhq.com/reflectionai/90f44c78-5612-40ca-91b8-71575d774cf9>) · San Francisco, CA; London; New York, NY
- [Member of Technical Staff - Engineering Lead, Data Platform](<https://jobs.ashbyhq.com/reflectionai/b8aa9e15-39c1-416d-bdca-9f06244ac5af>) · San Francisco, CA; London; New York, NY
- [Member of Technical Staff - Engineering Lead, Platform Foundations](<https://jobs.ashbyhq.com/reflectionai/4c20bdab-01ff-4ed8-9a75-d258465ba14f>) · San Francisco, CA; London; New York, NY
- [Member of Technical Staff - Engineering Lead, Shared Services](<https://jobs.ashbyhq.com/reflectionai/349b9229-a122-4d63-9f9e-835fbef1063a>) · San Francisco, CA; London; New York, NY
- [Member of Technical Staff - Evaluations](<https://jobs.ashbyhq.com/reflectionai/075f746b-df26-4738-a44a-82e6d1d615dc>) · San Francisco, CA; London; New York, NY
- [Member of Technical Staff - Platform Foundations](<https://jobs.ashbyhq.com/reflectionai/99cd3069-dd01-4008-9a0f-a36aee1e45fc>) · New York, NY; San Francisco, CA; London
- [Member of Technical Staff - Post-Training](<https://jobs.ashbyhq.com/reflectionai/13e02dca-e042-4ad0-bbbe-be6b09a98211>) · San Francisco, CA; London; New York, NY
- [Member of Technical Staff - Pre-Training](<https://jobs.ashbyhq.com/reflectionai/2c2b06f0-7897-4d22-9669-ec39e706d17a>) · San Francisco, CA; London; New York, NY
- [Member of Technical Staff - Pre-Training  Data](<https://jobs.ashbyhq.com/reflectionai/2b0b0fbf-0e82-4212-be2e-36e4ca37756c>) · San Francisco, CA
- [Member of Technical Staff - Pre-Training Evals Infra](<https://jobs.ashbyhq.com/reflectionai/5c9835ae-4424-41ab-8585-16aefcce5a7a>) · New York, NY; San Francisco, CA; London
- [Member of Technical Staff - Pre-Training Evals Infra (Inference)](<https://jobs.ashbyhq.com/reflectionai/9d237af4-40fe-42e5-a43f-bb221ad2a7b5>) · New York, NY; San Francisco, CA; London
- [Member of Technical Staff - Pre-Training Infra](<https://jobs.ashbyhq.com/reflectionai/5f773a1e-fee2-427d-88f5-0eee11b76d77>) · San Francisco, CA; London; New York, NY
- [Member of Technical Staff, Data Flywheel](<https://jobs.ashbyhq.com/reflectionai/266c76bf-7353-40e1-a2e6-8dd3187ec52c>) · New York, NY; San Francisco, CA; London
- [Member of Technical Staff, Data Ingestion Engineer](<https://jobs.ashbyhq.com/reflectionai/d85b167c-10cb-4ae6-b792-09afe8a6d3c2>) · San Francisco, CA; London; New York, NY
- [Member of Technical Staff, Web Crawl Engineer](<https://jobs.ashbyhq.com/reflectionai/ee258570-a3f9-4276-9bf4-35b2b70dbc61>) · San Francisco, CA

### NormalComputing

- [Compiler Backend Engineer](<https://jobs.ashbyhq.com/NormalComputing/3499a660-f4fd-4e5c-af40-51fa9eea7fdc>) · Mountain View, CA; New York, NY
- [Compiler Frontend Engineer](<https://jobs.ashbyhq.com/NormalComputing/ca0beabb-b825-4285-a292-3b8d0db44338>) · Mountain View, CA; New York, NY
- [Engineering Manager, Compiler & Runtime](<https://jobs.ashbyhq.com/NormalComputing/8debab16-85c9-47f5-8002-aef83e8e4828>) · Mountain View, CA; New York, NY
- [Firmware Engineer](<https://jobs.ashbyhq.com/NormalComputing/804fdbc0-7670-4ec7-b6d6-a059a78813d7>) · Mountain View, CA; London, UK; New York, NY
- [Runtime Engineer](<https://jobs.ashbyhq.com/NormalComputing/2d03f84a-5b39-44e5-8010-39be87eb2e2f>) · Mountain View, CA; New York, NY
- [Simulator & Debug Tools Lead](<https://jobs.ashbyhq.com/NormalComputing/433256ca-a4d9-4339-9613-fb205442bebc>) · Mountain View, CA; New York, NY

### DensityAI

- [Firmware Engineer](<https://job-boards.greenhouse.io/densityai/jobs/4303667009>) · Mountain View, CA
- [Member of Technical Staff, Software](<https://job-boards.greenhouse.io/densityai/jobs/4371933009>) · Mountain View, CA

### Inferact

- [Engineering Manager](<https://jobs.ashbyhq.com/inferact/98837c38-33a9-4085-97e7-1974dcf234a1>) · San Francisco
- [Inference Engineering, Co-op](<https://jobs.ashbyhq.com/inferact/2b6032f9-12a5-4083-b5e6-4bec5376cbaa>) · San Francisco
- [Member of Technical Staff, AMD GPU Kernel Engineering](<https://jobs.ashbyhq.com/inferact/1d87c80a-0e58-4745-a51f-8bd48bc73ca8>) · San Francisco
- [Member of Technical Staff, Cloud Orchestration](<https://jobs.ashbyhq.com/inferact/3fc0dd9b-14d5-4068-b597-7ec2014e07c1>) · San Francisco
- [Member of Technical Staff, Cloud Orchestration (Remote)](<https://jobs.ashbyhq.com/inferact/c0f52cce-53fc-478c-894e-1ee601148cc6>) · Remote
- [Member of Technical Staff, Exceptional Generalist (Remote)](<https://jobs.ashbyhq.com/inferact/f0d2619d-28e0-4b25-8d30-3ac555071abb>) · Remote
- [Member of Technical Staff, Inference](<https://jobs.ashbyhq.com/inferact/ef7198da-ad0a-4c02-963f-6250a15e3534>) · Remote
- [Member of Technical Staff, Inference](<https://jobs.ashbyhq.com/inferact/43c0ca54-fcf5-41fa-83a1-38800c75ccc0>) · San Francisco
- [Member of Technical Staff, Kernel Engineering](<https://jobs.ashbyhq.com/inferact/384d9db8-c712-4caa-8091-444b4189e161>) · San Francisco
- [Member of Technical Staff, Performance and Scale](<https://jobs.ashbyhq.com/inferact/7f934a1b-1845-4f25-8fe4-1def2b039f60>) · San Francisco
- [Member of Technical Staff, Post-Training Infrastructure](<https://jobs.ashbyhq.com/inferact/cd7571a3-4c85-4321-aaa0-e9c3134e8b3c>) · San Francisco
- [Member of Technical Staff, Supercomputing Infrastructure](<https://jobs.ashbyhq.com/inferact/595cbea0-7099-4416-a87c-efcc2876e654>) · San Francisco
- [Member of Technical Staff, TPU Kernel Engineering](<https://jobs.ashbyhq.com/inferact/24ea1266-bc29-4838-9a61-8adc1d5bb2c6>) · San Francisco

### GMI Cloud

- [GPU Cloud Platform Director](<https://jobs.ashbyhq.com/gmi-cloud/6b03e3fc-1902-421d-a968-9b23a270ce66>) · Seattle, WA
- [GPU Cloud Platform Director](<https://jobs.ashbyhq.com/gmi-cloud/728b2e7d-d103-4be5-886a-0a9622390afb>) · Mountain View, CA
- [Infra DevOps and Backend Engineer](<https://jobs.ashbyhq.com/gmi-cloud/f3625075-b45c-4538-8d1b-cb23525e1205>) · Remote (US)
- [Infra Network Operation Engineer](<https://jobs.ashbyhq.com/gmi-cloud/f16dc634-cee3-4ccf-af48-03213f2dea8d>) · Remote (US)
- [Senior Data Engineer](<https://jobs.ashbyhq.com/gmi-cloud/ee781c63-056d-48b6-bb85-03d2d4792c2e>) · Mountain View, CA
- [Senior Software Engineer, GPU Cloud Platform](<https://jobs.ashbyhq.com/gmi-cloud/c270981b-2378-4490-a799-6c2cf22f2d9b>) · Mountain View, CA
- [Senior Software Engineer, GPU Cloud Platform](<https://jobs.ashbyhq.com/gmi-cloud/f5005dc0-c078-4ab1-9cc3-f7e58980aa94>) · Seattle, WA
- [Software Engineer - Cloud Infrastructure & Distributed Systems](<https://jobs.ashbyhq.com/gmi-cloud/dd30d5cb-bcef-48e4-b21e-b6125d85ea31>) · Mountain View, CA

### OpenRouter

- [Engineering Manager, Provider Ecosystem](<https://jobs.ashbyhq.com/openrouter/3dc7b628-b92b-45e4-a13b-43621f3056a9>) · Remote (US)
- [Software Engineer, Platform](<https://jobs.ashbyhq.com/openrouter/47c2bcd2-f71c-47a6-831f-a4130d607a7b>) · Remote (US)
- [Software Engineer, Provider Ecosystem](<https://jobs.ashbyhq.com/openrouter/13d6e707-57b9-4381-a716-0cdd9d26b4a0>) · Remote (US)

### Prior Labs

- [Backend Software Engineer, ML Inference](<https://jobs.ashbyhq.com/prior-labs/8a264570-fc81-4234-9487-f74d27f81601>) · Berlin; Freiburg; New York
- [Full Stack Engineer, ML Platform](<https://jobs.ashbyhq.com/prior-labs/e8eb37eb-4c7a-4967-b2fc-5850b90dad7b>) · Berlin; Freiburg; New York
- [Infrastructure Engineer](<https://jobs.ashbyhq.com/prior-labs/bd4fe067-0e99-4268-b5ad-d1f8e36c6976>) · Berlin; Freiburg; New York
- [Infrastructure Engineer, GPU Clusters](<https://jobs.ashbyhq.com/prior-labs/885bf4f6-e68c-4fc5-8385-e8d3615093fe>) · Berlin; Freiburg; New York
- [ML Engineer, Backend](<https://jobs.ashbyhq.com/prior-labs/93ef6100-091d-46f5-8f73-3843fe993ede>) · Berlin; Freiburg; New York
- [Research Engineer, Foundation Model](<https://jobs.ashbyhq.com/prior-labs/a1d005f1-732d-41c1-bd23-4e37b4ecdc7b>) · Berlin; Freiburg; New York

### Groq

- [Compute Engineer, AI/HPC Design](<https://freehire.me/api/v1/go/compute-engineer-ai-hpc-design-groq-vykykfbo?src=web>) · Dallas, USA
- [Sr. Data Engineer](<https://freehire.me/api/v1/go/sr-data-engineer-groq-3sppq7bf?src=web>) · San Francisco Bay Area, CA
- [Sr. DevOps Engineer](<https://freehire.me/api/v1/go/sr-devops-engineer-groq-tvxylzry?src=web>) · San Francisco Bay Area, CA

### The San Francisco Compute Company

- [HPC Data Center Ops Engineer](<https://jobs.ashbyhq.com/sfcompute/2134c7b5-0190-41ea-be7c-3d827d52b4f1>) · San Francisco, CA
- [Network Software Engineer](<https://jobs.ashbyhq.com/sfcompute/a0e769eb-48d9-4a34-95e2-c15d69a821a1>) · San Francisco, CA
- [Principal/Staff HPC Network Engineer](<https://jobs.ashbyhq.com/sfcompute/1b83badf-94ec-4563-88e9-bdae81e70626>) · San Francisco, CA

### Vultr

- [Senior Network Engineer - Peering & Interconnection](<https://freehire.me/api/v1/go/senior-network-engineer-peering-interconnection-vultr-drgpbfgf?src=web>) · USA Only
- [Senior Software Engineer, Cloud Networking](<https://freehire.me/api/v1/go/senior-software-engineer-cloud-networking-vultr-mpliys76?src=web>) · Remote - United States

### adaption

- [Agent Systems Engineer](<https://jobs.ashbyhq.com/adaption/23ae2f19-4917-4e6a-8e0d-0e928c531019>) · San Francisco
- [Inference Engineer](<https://jobs.ashbyhq.com/adaption/8dae2814-dcde-4dd4-ae08-720825b8ae7e>) · San Francisco
- [Platform Engineer, APIs and Security](<https://jobs.ashbyhq.com/adaption/75df104c-b7c0-4337-a324-0d472da34153>) · San Francisco

### PaleBlueDot AI

- [AI Inference Engineer](<https://freehire.me/api/v1/go/ai-inference-engineer-palebluedot-ai-y3rbhcjm?src=web>) · Palo Alto, CA
- [AI Inference Optimization Engineer](<https://freehire.me/api/v1/go/ai-inference-optimization-engineer-palebluedot-ai-sx3asxbs?src=web>) · San Francisco Bay Area
- [Inference Optimization Engineer](<https://freehire.me/api/v1/go/inference-optimization-engineer-palebluedot-ai-f3w2wgws?src=web>) · Palo Alto, CA
- [Inference Platform Engineer](<https://freehire.me/api/v1/go/inference-platform-engineer-palebluedot-ai-npixp4pm?src=web>) · Palo Alto, CA

### Parasail

- [Senior Software Engineer, Distributed Systems](<https://jobs.ashbyhq.com/parasail/ed1dc7fe-031e-40be-b61d-7153aa7a094a>) · San Mateo

### Bretton AI

- [Founding Research Engineer, Synthetic Data and Post-Training](<https://jobs.ashbyhq.com/brettonai/26419ad7-1ed2-4856-b8ca-dc1207be29a2>) · San Francisco, CA
- [Software Engineer, Infrastructure](<https://jobs.ashbyhq.com/brettonai/4216c365-eaff-4334-9e17-1554d8db80d3>) · San Francisco, CA

### Inworld AI

- [Principal Software Engineer, Inference](<https://freehire.me/api/v1/go/principal-software-engineer-inference-inworld-ai-6c4h636a?src=web>) · Mountain View, CA

### ScaleDown

- [DevOps Engineer](<https://freehire.me/api/v1/go/devops-engineer-scaledown-k6kwpoun?src=web>) · New York, NY
- [Platform Engineer](<https://freehire.me/api/v1/go/platform-engineer-scaledown-upk7ci7l?src=web>) · New York, NY

### true foundry

- [Senior AI/ML Engineer — LLM & Agent Stack (Customer Facing)](<https://app.careerpuck.com/job-board/truefoundry/job/4884548008?gh_jid=4884548008>) · San Francisco, California
- [Software Engineer – EO Team](<https://app.careerpuck.com/job-board/truefoundry/job/5513429008?gh_jid=5513429008>) · San Francisco, CA (Hybrid)
