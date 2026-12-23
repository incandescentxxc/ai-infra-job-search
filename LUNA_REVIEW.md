# Jev 与 GPT-6 Luna 独立复核

**建议保留 Jev 初判，优先把低置信度和标题冲突交给 Luna 复核，正文不足的岗位先补抓。** 标记组里有 60 条涉及高匹配的分歧，未标记抽样里还有 2 条。建议先核查这 62 条，再决定是否改标签。本轮保留 Jev 原判断。

- GMI Cloud 的 Infra Network Operation Engineer 被 Jev 判为高匹配。正文强调日常监控、排障和更换硬件，按项目规则倾向采纳 Luna 的排除判断。
- Oracle 的 Principal Core Infrastructure Engineer 同时负责模型服务和 Agent 编排。Jev 判相邻，Luna 判高匹配，需要进一步确认两者的工作比重。
- Inferact 的 Supercomputing Infrastructure 岗位被 Luna 升为高匹配，但正文强调保障集群全天可用。按项目对运维岗位的排除规则，应先确认是否承担核心系统开发。

从同一份 1,214 条岗位快照中选出 392 条。Luna 只收到原岗位标题、部门、正文和统一的四类定义，未看到 Jev 的标签、置信度或复核标记。两模型使用同一份文本，原文缺失会同时影响两个模型。

## 两组分别看

| 样本 | 数量 | 四分类一致 | 一致率 | Jev 高匹配中 Luna 同意 | Luna 额外选为高匹配 |
|---|---:|---:|---:|---:|---:|
| 标记 | 302 | 161 | 53.3% | 20/44 | 36 |
| 抽样 | 90 | 83 | 92.2% | 28/30 | 0 |

标记组覆盖全部 302 条触发规则的岗位。抽样组从其余 912 条中按 Jev 高匹配、相邻、排除各取 30 条，随机种子 42。三类的抽样比例不同，两组的一致率都不能直接解释为全库准确率。

### 标记组 · 行为 Jev，列为 Luna

| Jev → Luna | 高匹配 | 相邻 | 排除 | 待复核 |
|---|---:|---:|---:|---:|
| strong_fit | 20 | 16 | 8 | 0 |
| adjacent | 11 | 68 | 9 | 2 |
| excluded | 25 | 57 | 38 | 12 |
| needs_review | 0 | 0 | 1 | 35 |

### 抽样组 · 行为 Jev，列为 Luna

| Jev → Luna | 高匹配 | 相邻 | 排除 | 待复核 |
|---|---:|---:|---:|---:|
| strong_fit | 28 | 2 | 0 | 0 |
| adjacent | 0 | 30 | 0 | 0 |
| excluded | 0 | 5 | 25 | 0 |
| needs_review | 0 | 0 | 0 | 0 |

## 哪些规则值得保留

同一岗位可能触发多个标记。最后一列统计两个模型中恰有一个判为高匹配的岗位。

| 标记 | 岗位 | 四分类分歧 | 高匹配分歧 |
|---|---:|---:|---:|
| 低置信度 | 229 | 122 | 53 |
| 排除与技术标题冲突 | 29 | 16 | 10 |
| 模型待复核 | 36 | 1 | 0 |
| 短 JD | 58 | 14 | 0 |
| 高匹配与职能信号冲突 | 9 | 3 | 3 |

## 成本与数据质量

实际用量为 499,419 个输入 Token（其中 0 个缓存输入）和 26,457 个输出 Token。按 Luna 标准价估算约 0.0632 美元，最终以账单为准。[官方价格](https://developers.openai.com/api/docs/models/gpt-6-luna)

共 343 条返回了引文，其中 330 条可逐字定位到快照。下方仅展示逐字匹配的引文。其余可回看原始 JD。模型给出的解释只作复核线索。

[运行与提示词](tools/luna_review.py) · [共享分类定义](tools/jev_request.json) · [逐条输出](scrape_state/phase2/luna/comparison.json)

## Luna 新增高匹配（36 条）

- Apple · [Embedded Machine Learning Engineer, Wireless Technologies & Ecosystems](<https://freehire.me/api/v1/go/embedded-machine-learning-engineer-wireless-technologies-ecosystems-apple-mn5xuimf?src=web>) · 标记组 · excluded → strong_fit。主要交付是将机器学习模型优化并部署到嵌入式硬件上，重点包括推理性能、功耗和资源约束。
  > deploy efficient, low-power ML models directly onto embedded hardware
- Apple · [Senior Software Engineer, Apple Data Platform](<https://freehire.me/api/v1/go/senior-software-engineer-apple-data-platform-apple-yqbsmajj?src=web>) · 标记组 · excluded → strong_fit。主要交付是开发并优化分布式查询引擎及其原生加速器，重点提升执行性能、内存和 I/O 效率。
  > You will design and implement native operators and expressions using Apache DataFusion and Apache Arrow
- Apple · [Graphics (GPU) Driver Development Engineer](<https://freehire.me/api/v1/go/graphics-gpu-driver-development-engineer-apple-al427q2v?src=web>) · 标记组 · excluded → strong_fit。主要负责 GPU 驱动开发、图形核心验证及 GPU 硬件 bring-up，属于 GPU 软件与性能基础设施开发。
  > Define, write, and debug API for GPU features that target architectural, functional, and performance features
- Bretton AI · [Software Engineer, Infrastructure](<https://jobs.ashbyhq.com/brettonai/4216c365-eaff-4334-9e17-1554d8db80d3>) · 标记组 · adjacent → strong_fit。职责明确涵盖多 GPU 训练与调度、规模化评测及模型服务基础设施，属于核心 ML/GPU 平台建设。
  > Build the compute platform across hyperscalers and GPU clouds: provisioning, scheduling, checkpointing and artifact storage
- Cerebras · [AI Inference Core - Senior SDET, Release Integration Testing](<https://jobs.ashbyhq.com/cerebras/08ffd14b-cb60-4916-9946-735e49594308>) · 标记组 · excluded → strong_fit。主要工作是为 AI 推理系统构建测试自动化与基础设施，并验证运行时、编译器、内核及硬件的集成发布质量。
  > Design, develop, and maintain automated test frameworks, tools, and infrastructure to validate AI inference software across multiple components and system layers.
- Cerebras · [Senior Software Development Engineer in Test (SDET)  - AI Cluster](<https://jobs.ashbyhq.com/cerebras/708b4906-c873-40a1-9b6d-71b6fdda326e>) · 标记组 · excluded → strong_fit。主要交付是对大规模 AI 集群及其训练、推理基础设施进行自动化测试与验证，涵盖分布式系统、加速器和互联性能。
  > Automate first approach - In large scale deployment, automation drives efficiency and scalability. Aim for 100% automated tests to test all cluster features
- Cerebras · [AI Inference Core - Technical Lead Manager, Release Qual & Integration](<https://jobs.ashbyhq.com/cerebras/af87f29d-7ae1-4306-b6b0-61b21971b456>) · 标记组 · excluded → strong_fit。主要交付是 AI 推理核心的集成验证与发布基础设施，直接保障推理路径和运行时的可靠发布。
  > Own the inference-path readiness gate
- Cerebras · [Senior Inference ML API SDET](<https://jobs.ashbyhq.com/cerebras/cf45f13c-b6a9-4df2-b6c3-eefea14a024f>) · 标记组 · excluded → strong_fit。主要职责是为推理服务构建测试与评估体系，涵盖模型性能、硬件组件及生产验证。
  > drive pre-deployment and production validation for Cerebras inference solutions
- CoreWeave · [Senior Firmware Engineer, FPGA](<https://coreweave.com/careers/job?4731042006&board=coreweave&gh_jid=4731042006>) · 标记组 · adjacent → strong_fit。主要工作是开发并集成服务器平台 FPGA 固件，属于 FPGA 基础设施开发。
  > design, implement, and maintain FPGA logic for server-class or embedded platform functions
- CoreWeave · [Senior Software Engineer II, Inference – Support / FDE](<https://coreweave.com/careers/job?4735208006&board=coreweave&gh_jid=4735208006>) · 标记组 · excluded → strong_fit。主要职责是优化和部署生产推理服务，并改进推理性能。
  > Optimize inference: Apply techniques such as quantization, batching, prefix caching, KV-cache optimization, and parallelism to improve performance
- CoreWeave · [Senior Software Engineer I, Inference – Support / FDE](<https://coreweave.com/careers/job?4735211006&board=coreweave&gh_jid=4735211006>) · 标记组 · excluded → strong_fit。主要职责包括优化模型推理、构建模型服务端点并排查 GPU 性能问题，直接对应推理服务与性能优化。
  > Optimize inference: Apply techniques such as quantization, batching, prefix caching, KV-cache optimization, and parallelism to improve performance while preserving output quality.
- CoreWeave · [Hardware Engineering Manager](<https://coreweave.com/careers/job?4734112006&board=coreweave&gh_jid=4734112006>) · 标记组 · excluded → strong_fit。主要负责生产 GPU 硬件健康、故障诊断与自动化，并改善大规模 GPU 基础设施的可靠性。
  > Develop and maintain automated diagnostics, health checks, telemetry, and alerting that make failures detectable and actionable.
- Crusoe · [Senior Staff Software Engineer, DC Infrastructure](<https://jobs.ashbyhq.com/Crusoe/77fd5b64-e64a-4620-a115-fadf37f25e89>) · 标记组 · excluded → strong_fit。主要交付是 GPU 集群的诊断、自动化与维修工具，直接服务于 GPU 基础设施的运行和性能。
  > developing and implementing advanced diagnostic, observability, automation and repair tooling for high-performance GPU compute clusters
- Crusoe · [Senior Software Engineer (DCIE)](<https://jobs.ashbyhq.com/Crusoe/a3b40100-cb00-41cb-ac93-fe81bd614c9d>) · 标记组 · excluded → strong_fit。主要交付是面向 GPU 集群的诊断、自动化修复与验证工具，直接服务于 GPU 计算基础设施的运行和性能。
  > developing and implementing advanced diagnostic, observability, automation and repair tooling for high-performance GPU compute clusters
- DensityAI · [Performance Verification Engineer](<https://job-boards.greenhouse.io/densityai/jobs/4265800009>) · 标记组 · excluded → strong_fit。主要负责 AI 加速器芯片的性能验证、性能建模与从模型到 RTL 的性能收敛，直接属于加速器性能工程。
  > Own block-level and SOC-level Performance verification and correlation, debug for our AI accelerator silicon
- DensityAI · [Technical Intern (Summer & Fall 2027)](<https://job-boards.greenhouse.io/densityai/jobs/4435621009>) · 标记组 · excluded → strong_fit。主要工作涵盖加速器计算内核、编译器和性能分析，直接属于 AI 硬件与性能优化开发。
- Etched · [Chip Simulation Software Engineer](<https://jobs.ashbyhq.com/Etched/29b303b2-f1a5-4799-a0b2-e86e28289a9b>) · 标记组 · excluded → strong_fit。主要交付是定制 AI 推理芯片的硬件模拟器及相关调试、验证工具，属于推理基础设施开发。
  > Design, develop, and maintain simulations of our hardware.
- Inferact · [Member of Technical Staff, Supercomputing Infrastructure](<https://jobs.ashbyhq.com/inferact/595cbea0-7099-4416-a87c-efcc2876e654>) · 标记组 · excluded → strong_fit。主要职责是运营和优化 GPU/HPC 集群，涵盖调度、加速器可用性与高性能 GPU 网络，直接对应 GPU 基础设施领域。
  > own and operate the high-performance compute infrastructure
- MatX · [System Software Engineer, Linux Driver and Driver Adjacent](<https://jobs.ashbyhq.com/matx/22b757ee-40cd-455e-8b66-4334abf8fbc8>) · 标记组 · excluded → strong_fit。主要交付是面向 AI 硅片与系统的 Linux 驱动和底层系统软件，属于硬件系统软件开发。
  > Design and implement Linux kernel and userspace drivers for our custom and third-party hardware
- Microsoft · [Research Intern - Algorithms for Inference Acceleration](<https://freehire.me/api/v1/go/research-intern-algorithms-for-inference-acceleration-microsoft-53jrarxg?src=web>) · 标记组 · excluded → strong_fit。主要工作是设计并评估用于加速大语言模型推理的算法，直接属于推理加速研发。
  > design, implementation, and analysis of new algorithms for inference acceleration
- Microsoft · [Principal Software Engineer](<https://freehire.me/api/v1/go/principal-software-engineer-microsoft-5potko2m?src=web>) · 标记组 · adjacent → strong_fit。核心职责是为大规模云与 AI 工作负载制定性能策略、进行硬件软件协同设计并建设基准评估框架，符合基础设施与性能工程方向。
  > Define benchmarking, workload characterization, and performance evaluation frameworks used to influence platform and infrastructure decisions across compute, gpu, memory, storage, networking, and accelerator technologies.
- Microsoft · [Firmware Engineer II](<https://freehire.me/api/v1/go/firmware-engineer-ii-microsoft-fnupaplw?src=web>) · 标记组 · adjacent → strong_fit。主要交付是 Azure 定制芯片平台的固件与驱动，涵盖低层硬件协议、芯片启动和软硬件集成。
  > Develop and maintain firmware and driver solutions for Microsoft custom silicon platforms
- NormalComputing · [Simulator & Debug Tools Lead](<https://jobs.ashbyhq.com/NormalComputing/433256ca-a4d9-4339-9613-fb205442bebc>) · 标记组 · excluded → strong_fit。主要交付是面向新型 AI 硬件的模拟器及调试、分析工具，属于硬件仿真与计算基础设施。
- OpenRouter · [Software Engineer, Provider Ecosystem](<https://jobs.ashbyhq.com/openrouter/13d6e707-57b9-4381-a716-0cdd9d26b4a0>) · 标记组 · adjacent → strong_fit。主要交付是构建模型路由、推理服务商适配器及大规模端点评测与自动化，属于模型服务和推理基础设施。
  > Build the routers. Route each request to the right model and provider on cost, latency, and quality
- Oracle · [Principal Core Infrastructure Engineer](<https://freehire.me/api/v1/go/principal-core-infrastructure-engineer-oracle-crki3lrn?src=web>) · 标记组 · adjacent → strong_fit。主要交付包括推理系统、模型服务及高效 GPU 推理基础设施，符合核心 ML 基础设施职责。
  > including agent execution, inference systems, model serving, AI workflow orchestration, evaluation, and observability
- Oracle · [Senior Principal Linux Kernel Engineer](<https://freehire.me/api/v1/go/senior-principal-linux-kernel-engineer-oracle-kvvp5oxl?src=web>) · 标记组 · adjacent → strong_fit。主要交付是开发和优化云环境中的 Linux 内核，涵盖网络、存储、内存及性能等底层基础设施。
  > Design, develop, and optimize kernel features across areas such as:
- Oracle · [Principal Software Engineer, Core Infrastructure](<https://freehire.me/api/v1/go/principal-software-engineer-core-infrastructure-oracle-x7jlsm4q?src=web>) · 标记组 · adjacent → strong_fit。主要交付物是提升 Lustre 并行文件系统的数据与元数据服务性能、可靠性及扩展能力，属于高性能存储基础设施。
  > Lead design and implementation across Lustre metadata and storage paths.
- Qualcomm · [Staff - ADAS / Robotics Software and System Performance Application Engineer](<https://freehire.me/api/v1/go/staff-adas-robotics-software-and-system-performance-application-engineer-qualcomm-ttduyf24?src=web>) · 标记组 · excluded → strong_fit。核心交付是异构 SoC 上的性能分析与优化，涵盖 GPU/NPU、AI 推理及实时工作负载。
  > Optimize AI model execution and system integration, including latency, throughput, accelerator utilization, memory bandwidth, and power-performance trade-offs.
- Qualcomm · [Director, GPU Product Management](<https://freehire.me/api/v1/go/director-gpu-product-management-qualcomm-k6jbpzlg?src=web>) · 标记组 · excluded → strong_fit。主要职责是制定并推动 GPU 平台与硬件技术路线，涵盖 AI 加速、异构计算及软硬件平台开发。
  > Own the end-to-end GPU platform product strategy and lifecycle—from architectural definition through commercialization.
- Qualcomm · [Staff - ADAS / Flex / Robotics Software and System Performance Application Engineer](<https://freehire.me/api/v1/go/staff-adas-flex-robotics-software-and-system-performance-application-engineer-qualcomm-4m2srtd3?src=web>) · 标记组 · excluded → strong_fit。主要交付是异构 SoC 上的系统性能分析与优化，涵盖 GPU/NPU 等加速器及 AI 工作负载。
  > Enable, profile, and optimize applications, benchmarks, AI workloads, and customer use cases on Qualcomm automotive and robotics platforms.
- Qualcomm · [GPU DE Engineer](<https://freehire.me/api/v1/go/gpu-de-engineer-qualcomm-6lcldeia?src=web>) · 标记组 · excluded → strong_fit。主要职责是设计、实现和优化 GPU 核心，并开发 GPU 驱动与编译器软件。
  > architect, design, implement, verify, and/or optimize the performance and power of GPU cores
- Qualcomm · [GPU ASICS Engineer, Principal](<https://freehire.me/api/v1/go/gpu-asics-engineer-principal-qualcomm-s3hq3krw?src=web>) · 标记组 · excluded → strong_fit。主要工作是设计和优化 GPU 核心，并开发 GPU 驱动与编译器软件。
  > architect, design, implement, verify, and/or optimize the performance and power of GPU cores
- Reflection · [Member of Technical Staff - Pre-Training](<https://jobs.ashbyhq.com/reflectionai/2c2b06f0-7897-4d22-9669-ec39e706d17a>) · 标记组 · excluded → strong_fit。核心职责包括优化大规模训练基础设施，并涉及分布式训练和底层性能优化。
  > Optimize the training infrastructure for efficient scaling.
- Salesforce · [Senior Software Engineer, Data Infrastructure](<https://freehire.me/api/v1/go/senior-software-engineer-data-infrastructure-salesforce-ztol52qf?src=web>) · 标记组 · adjacent → strong_fit。核心职责是建设和运营大规模数据计算与编排基础设施，直接符合基础设施平台类别。
  > Design, build, and operate reliable and scalable data infrastructure powering Slack’s analytics, ML, and data-driven decision-making.
- TensorWave · [Senior Staff Infrastructure Engineer - Virtualization](<https://jobs.ashbyhq.com/TensorWave/8d51aebf-8184-452c-bff0-fbfe20ee7040>) · 标记组 · adjacent → strong_fit。主要交付是面向 GPU 工作负载的大规模虚拟化与计算基础设施，涵盖 KVM/QEMU、GPU 直通和性能优化。
  > Design and implement a scalable virtualization platform capable of supporting high-density compute and GPU workloads
- Tenstorrent · [Sr. Engineer, Performance Infrastructure (RISC-V)](<https://job-boards.greenhouse.io/tenstorrent/jobs/5248013007>) · 标记组 · adjacent → strong_fit。主要交付是跨 RISC-V 硬件与软件构建性能基准测试、工作负载采集及自动化基础设施，直接支撑 CPU 性能分析与优化。
  > Build and maintain benchmarking automation and CI pipelines that run SPEC and real-world workloads across RISC-V silicon, FPGA/emulation platforms and performance models.

## Luna 下调的 Jev 高匹配（26 条）

- Apple · [Staff Machine Learning Research Engineer, AI Evaluation Platform](<https://freehire.me/api/v1/go/staff-machine-learning-research-engineer-ai-evaluation-platform-apple-xnztyzly?src=web>) · 标记组 · strong_fit → excluded。核心交付是研究评估方法与评测能力，而非推理运行时或基础设施平台。
  > implement new methods, design experiments with fixed seeds and repeated runs
- Apple · [Software Engineer (Framework Solutions), AI & Data Platforms (AiDP)](<https://freehire.me/api/v1/go/software-engineer-framework-solutions-ai-data-platforms-aidp-apple-sv75bcuo?src=web>) · 标记组 · strong_fit → adjacent。主要交付是数据与机器学习平台工具、框架及云原生微服务，并非专注于模型推理或训练基础设施。
  > building various tools and features for Data and ML platforms
- Apple · [Staff Software Engineer, Evaluation Data and Analytics - AI Evaluation Platform](<https://freehire.me/api/v1/go/staff-software-engineer-evaluation-data-and-analytics-ai-evaluation-platform-apple-buglqwoa?src=web>) · 标记组 · strong_fit → adjacent。主要交付是基于共享数据基础设施构建 AI 评估数据模型、分析服务与查询平台，而非模型训练或推理基础设施。
  > You'll own what sits on top of it: the canonical data model for runs, samples, trials, turns, scores, trajectories, and metadata
- Apple · [Senior Software Development Engineer, Production Engineering - Tech Ops](<https://freehire.me/api/v1/go/senior-software-development-engineer-production-engineering-tech-ops-apple-wcxoev2s?src=web>) · 标记组 · strong_fit → adjacent。主要职责是运维并改进 AI 训练、搜索与推理平台的可靠性、可观测性及部署流程，属于混合云与部署平台运维，而非构建推理运行时或训练基础设施本身。
  > you will oversee the full lifecycle of training, search, and inference platforms
- Apple · [Senior Software Engineer, Apple Data Platform](<https://freehire.me/api/v1/go/senior-software-engineer-apple-data-platform-apple-yhfjhwlm?src=web>) · 标记组 · strong_fit → adjacent。主要交付物是服务于 AI/ML 系统的分布式数据编排服务，属于通用基础设施平台，而非模型训练或推理基础设施。
  > We are building a new distributed multi-tiered data orchestration service to support critical Artificial Intelligence/Machine Learning systems and services
- Axelera AI · [Director - Hardware Engineering, AI Infrastructure Systems](<https://jobs.ashbyhq.com/axelera/0122a0ab-3f54-4ade-a21f-4e30425e1aa2>) · 标记组 · strong_fit → adjacent。主要交付物是加速器卡、服务器节点及机架级硬件平台，属于数据中心基础设施，而非推理运行时或 GPU 软件基础设施。
  > own end-to-end delivery of board- and system-level products
- Cerebras · [Sr. Network Development Engineer](<https://jobs.ashbyhq.com/cerebras/b1026ed1-1134-48cc-a8ad-780241ca7651>) · 标记组 · strong_fit → adjacent。主要交付是为推理云和客户部署数据中心网络基础设施，属于通用基础设施部署，而非推理运行时或 GPU 平台开发。
  > Own network deployment from build planning through configuration, commissioning, validation, and operational handoff for new data centers to Inference production cloud and customers.
- Cerebras · [Staff Software Engineer, Inference Platform](<https://jobs.ashbyhq.com/cerebras/ef15b7be-2fa3-4343-81aa-47ef65171af0>) · 抽样组 · strong_fit → adjacent。主要交付是运行推理集群的 Kubernetes 编排与分布式云平台，而非推理运行时或模型服务本身。
  > Our team primarily owns the orchestration layer that runs inference on our datacenter clusters
- CoreWeave · [Senior Specialist Field Engineer - Networking](<https://coreweave.com/careers/job?4568528006&board=coreweave&gh_jid=4568528006>) · 标记组 · strong_fit → adjacent。主要职责是为客户设计、排障并支持云网络连接，属于客户工程与通用云基础设施，而非构建 GPU 网络平台或运行时。
  > Design network architecture for complex customers (multi-cloud, multi-region, hybrid Kubernetes, bare metal, Direct Connect), including how it fails and what each failure affects.
- CoreWeave · [Principal White Space Design Engineer](<https://coreweave.com/careers/job?4734721006&board=coreweave&gh_jid=4734721006>) · 标记组 · strong_fit → adjacent。主要负责数据中心白空间及物理网络基础设施设计标准，不是推理、训练或 GPU 运行平台开发。
  > Define the technical strategy, reference designs, and design principles for white space infrastructure across the portfolio.
- Crusoe · [Vice President, Product Management, Infrastructure as a Service (IaaS)](<https://jobs.ashbyhq.com/Crusoe/2729de87-1483-4ed3-9cab-4557e57f2aaf>) · 标记组 · strong_fit → adjacent。主要负责通用云基础设施产品组合与容量、机群管理，属于云平台而非专门的推理或训练基础设施产品。
  > own the vision, strategy, roadmap and execution for the full IaaS portfolio
- Crusoe · [Staff Network Production Engineer, Deployment](<https://jobs.ashbyhq.com/Crusoe/56994ea6-d28a-442e-8b0f-c2ebe7f5be3f>) · 标记组 · strong_fit → excluded。主要职责是部署、验收和移交数据中心网络设备，属于网络基础设施运维与现场实施，而非推理、训练或 GPU 平台开发。
  > Lead the end-to-end deployment of network infrastructure in new and existing data centers
- Etched · [Optical Engineer](<https://jobs.ashbyhq.com/Etched/38eac11e-2970-40d1-a477-4e08311371f0>) · 标记组 · strong_fit → adjacent。主要交付是为 AI 加速器系统设计、集成并量产光互连技术，属于硬件基础设施，而非推理运行时或 GPU 计算平台开发。
  > deliver state-of-the-art scale-up and scale-out optical technologies from concept to mass production
- Etched · [Systems Engineer, Datacenter Networking](<https://jobs.ashbyhq.com/Etched/b3df12eb-21b0-4111-8c2b-983747fed89e>) · 标记组 · strong_fit → excluded。主要工作是客户数据中心网络集成、调优与故障排查，属于部署支持而非构建推理或GPU基础设施平台。
  > Bring it up and make it fast. Link bring-up, RDMA configuration, congestion control and performance checks under real inference traffic.
- Etched · [Electrical Engineer, Hardware Systems](<https://jobs.ashbyhq.com/Etched/61860739-5aa9-4f64-920d-f4c1cca71af8>) · 标记组 · strong_fit → excluded。主要工作是服务器硬件电路板设计、验证与制造准备，不是推理软件或基础设施平台开发。
  > Lead schematic design of the mezzanine card and base board for Etched’s accelerator systems
- GMI Cloud · [Infra Network Operation Engineer](<https://jobs.ashbyhq.com/gmi-cloud/f16dc634-cee3-4ccf-af48-03213f2dea8d>) · 标记组 · strong_fit → excluded。主要职责是日常数据中心网络运维、故障排查和硬件更换，不是构建 GPU 网络或基础设施平台。
  > keep our GPU data center networks running day to day: monitoring the fabric, troubleshooting link and switch issues, replacing optics and hardware
- GMI Cloud · [Senior Software Engineer, GPU Cloud Platform](<https://jobs.ashbyhq.com/gmi-cloud/f5005dc0-c078-4ab1-9cc3-f7e58980aa94>) · 抽样组 · strong_fit → adjacent。主要交付物是裸金属 GPU 云的通用 IaaS 控制平面与容量管理，而非推理、训练或 GPU 运行时平台。
- IREN · [Director, Cloud Platform Operations](<https://freehire.me/api/v1/go/director-cloud-platform-operations-iren-gi2cejht?src=web>) · 标记组 · strong_fit → excluded。核心职责是运营和保障已上线的 GPU 集群、处理事件与维修，而非构建平台或推理基础设施。
  > From go-live, you run it.
- Microsoft · [Principal Software Engineer](<https://freehire.me/api/v1/go/principal-software-engineer-microsoft-4fo7wy6d?src=web>) · 标记组 · strong_fit → adjacent。主要交付是通用 AI 云基础设施与 Kubernetes 集群平台，未明确聚焦模型服务、训练基础设施或 GPU 性能优化。
  > Design platform-first products, services, tools, and extensible code that can be reused by other teams
- Parasail · [Senior Software Engineer, Distributed Systems](<https://jobs.ashbyhq.com/parasail/ed1dc7fe-031e-40be-b61d-7153aa7a094a>) · 标记组 · strong_fit → adjacent。主要交付物是支持 AI 工作负载的分布式云平台与资源编排，属于通用云和部署基础设施。
  > enabling seamless deployment across a distributed network of GPUs
- Salesforce · [Lead AI Engineer - Agent Optimization & RL](<https://freehire.me/api/v1/go/lead-ai-engineer-agent-optimization-rl-salesforce-vtlb7pom?src=web>) · 标记组 · strong_fit → excluded。主要交付是应用强化学习优化智能体模型及其评估，而非构建或负责模型训练基础设施等指定技术平台。
  > run RL fine-tuning SFT, DPO, GRPO/PPO, and RLHF/RLAIF to optimize the target agents’ underlying models.
- Snorkel AI · [Senior / Staff Software Engineer — AI / ML](<https://job-boards.greenhouse.io/snorkelai/jobs/6208931004?gh_jid=6208931004>) · 标记组 · strong_fit → adjacent。主要交付是提升智能体评估与数据生产效率的 ML 方法及研究转生产组件，而非推理运行时或 ML 基础设施本身。
  > Turn research prototypes into reusable, configurable components that forward deployed engineers and researchers use on every project.
- TensorWave · [Network Monitoring - Senior Software Engineer](<https://jobs.ashbyhq.com/TensorWave/3faa0ab0-5fdd-4f67-a21f-54359e8246fd>) · 标记组 · strong_fit → adjacent。主要交付物是大规模 AI 网络的监控、自动化部署与生命周期管理，属于云基础设施，但未体现 GPU 或 ML 平台本身的开发。
- TensorWave · [Senior Network Engineer - Operations](<https://jobs.ashbyhq.com/TensorWave/c6f45513-a616-457a-9e4e-d0bcbbcf8882>) · 标记组 · strong_fit → excluded。主要职责是数据中心网络的日常运维、故障处理和维护，而非构建网络或 GPU 基础设施平台。
  > Operate and maintain large Ethernet fabrics
- TensorWave · [Senior Network Automation Engineer](<https://jobs.ashbyhq.com/TensorWave/f9f4e544-5a00-468f-b684-60b0908cc63f>) · 标记组 · strong_fit → adjacent。主要交付是大规模网络部署与运维自动化，属于通用基础设施平台，而非模型运行或 GPU 基础设施本身。
  > Design automation for network deployment and lifecycle management
- TensorWave · [Senior Manager, Network Monitoring](<https://jobs.ashbyhq.com/TensorWave/313be161-1708-4c1b-8b77-94028c64d6ae>) · 标记组 · strong_fit → adjacent。主要交付是面向数据中心网络的内部监控与管理工具平台，属于通用基础设施平台，而非 GPU 计算或模型服务基础设施。
  > Own the tooling roadmap: inventory, IPAM, cabling and build planning, CLIs, portals and integrations.

## 其他分歧（86 条）

- Apple · [Software Engineer (Distributed Systems & Reliability), Infrastructure Services](<https://freehire.me/api/v1/go/software-engineer-distributed-systems-reliability-infrastructure-services-apple-f7lt53pv?src=web>) · 标记组 · excluded → adjacent。主要交付是全球 CDN 边缘基础设施及分布式网络服务，属于通用基础设施平台，而非明确的 ML/GPU 基础设施。
  > We run our own worldwide fleet of edge sites, caching and traffic-serving infrastructure.
- Apple · [ASE Observability - Software Engineer](<https://freehire.me/api/v1/go/ase-observability-engineer-apple-vjgxap4q?src=web>) · 标记组 · excluded → adjacent。主要交付是用于监控、调试和性能分析的通用分布式可观测性平台，属于一般基础设施平台。
  > designing, building, and operating the core observability platforms
- Apple · [Staff Distributed Systems Engineer - Services Special Projects](<https://freehire.me/api/v1/go/staff-distributed-systems-engineer-services-special-projects-apple-bw4tatrx?src=web>) · 标记组 · excluded → adjacent。主要交付是大规模分布式后端服务及多租户平台，虽涉及生产级 AI 服务，但未显示重点建设推理运行时或 GPU 基础设施。
  > you'll build and operate high-throughput, low-latency backend services
- Apple · [Senior Machine Learning Engineer](<https://freehire.me/api/v1/go/senior-machine-learning-engineer-apple-lhqy5z6p?src=web>) · 标记组 · needs_review → excluded。主要职责是广告产品中的机器学习能力与算法系统开发，没有证据表明其交付推理运行时、模型服务或机器学习基础设施。
  > building machine learning capabilities across many different product areas at scale
- Apple · [Engineering Manager, Swift AI Frameworks](<https://freehire.me/api/v1/go/engineering-manager-swift-ai-frameworks-apple-uol4qnsc?src=web>) · 标记组 · excluded → adjacent。主要负责面向开发者的 AI 框架与 API，涵盖模型评估和实现，但未明确构建推理运行时或 ML 平台。
  > creating the best APIs for AI models on Apple platforms
- Apple · [Machine Learning Engineer - Data & Evaluation Infrastructure](<https://freehire.me/api/v1/go/machine-learning-engineer-data-evaluation-infrastructure-apple-cfipoznh?src=web>) · 标记组 · adjacent → excluded。主要交付是模型上游的数据整理、标注构建与评测流程，而非推理运行时、模型服务或训练基础设施。
  > data ingestion and curation, ground-truth construction, synthetic data generation, and large-scale automated evaluation
- Apple · [Senior Machine Learning Engineer – Ads Signals Intelligence & Information Retrieval](<https://freehire.me/api/v1/go/senior-machine-learning-engineer-ads-signals-intelligence-information-retrieval-apple-4wtieusg?src=web>) · 标记组 · adjacent → excluded。主要交付是广告检索、内容理解与排序相关的机器学习信号，而非模型运行时或基础设施平台。
  > developing rich semantic signals from a variety of sources—including queries, creatives, metadata, and user interactions
- Apple · [Senior Agent Platform Engineer - Apple Ads](<https://freehire.me/api/v1/go/senior-agent-platform-engineer-apple-ads-apple-raj46hhr?src=web>) · 标记组 · excluded → adjacent。主要交付物是供多团队运行和编排编码代理的工程平台，属于代理平台与通用部署基础设施。
  > An agentic engineering platform that links product requirements to specifications, code, review, and validation in a repeatable, auditable manner
- Apple · [Sr. Software Development Engineer, Vision Products Group](<https://freehire.me/api/v1/go/sr-software-development-engineer-vision-products-group-apple-befu3er3?src=web>) · 标记组 · excluded → adjacent。主要交付物是面向苹果产品的实时系统软件框架，属于通用平台基础设施，并非模型推理或训练基础设施。
  > design and develop critical framework features that power real-time experiences across Apple's product ecosystem
- Apple · [CAD Software Engineer, Silicon Design Infrastructure](<https://freehire.me/api/v1/go/cad-software-engineer-silicon-design-infrastructure-apple-y2cbhi6h?src=web>) · 标记组 · excluded → adjacent。主要交付是自动化 EDA 工具与 CAD 流程，并在 HPC Linux 环境中部署；属于通用工程基础设施，而非专门构建 ML/HPC 运行时或 GPU 平台。
  > automate how EDA tools and CAD flows are evaluated, qualified, bundled, and deployed on our HPC Linux environment
- Apple · [Sr. Software Big Data Engineer - Apple Services Engineering](<https://freehire.me/api/v1/go/sr-software-big-data-engineer-apple-services-engineering-apple-gbuiilbx?src=web>) · 标记组 · excluded → adjacent。主要交付物是支持数据分析的云端大数据处理平台与分布式数据管道，而非专门的机器学习基础设施。
  > designing and building the data platform to empower data analytics
- Apple · [Data Center Capacity Planner, Infrastructure Services](<https://freehire.me/api/v1/go/data-center-capacity-planner-infrastructure-services-apple-alvigkbe?src=web>) · 标记组 · excluded → adjacent。主要负责数据中心物理基础设施容量规划、分析与投资协调，属于一般基础设施规划，而非构建机器学习或 GPU 平台。
  > providing centralized insight into data center physical infrastructure demand/supply, capacity readiness
- Apple · [Software Big Data Engineer - Apple Services Engineering](<https://freehire.me/api/v1/go/sr-software-big-data-engineer-apple-services-engineering-apple-oseinff5?src=web>) · 标记组 · excluded → adjacent。主要交付是支撑数据分析的云端大数据处理平台与分布式数据管道，并非机器学习训练或推理基础设施。
  > building the data platform to empower data analytics
- Apple · [Sr. DevOps Engineer](<https://freehire.me/api/v1/go/sr-devops-engineer-apple-cu273a5d?src=web>) · 标记组 · excluded → adjacent。主要交付是维护和改进应用团队的 CI 与软件发布基础设施，属于通用开发部署平台。
  > Configure, maintain and monitor a fleet of physical and virtual machines running our CI environment
- Apple · [Senior Software Engineer, LLM Test Architect — Private Cloud Compute](<https://freehire.me/api/v1/go/senior-software-engineer-llm-test-architect-private-cloud-compute-apple-4g2hq6m3?src=web>) · 标记组 · excluded → adjacent。主要交付物是用于大规模 LLM 推理验证与发布决策的测试架构和自动化工具，而非推理运行时或模型服务基础设施。
  > you will own the test architecture for LLM inference on PCC
- Cerebras · [Senior Technical Manager, Cluster Hardware and Software Lab](<https://jobs.ashbyhq.com/cerebras/87bf4d5b-cacd-44b0-b28a-91f9765d4613>) · 标记组 · excluded → adjacent。主要负责工程实验室与生产集群的硬件建设、运维和改造，属于集群基础设施交付，而非推理运行时或训练平台开发。
- Cerebras · [AI Datacenter Infra engineer](<https://jobs.ashbyhq.com/cerebras/3a943706-87b4-4a0f-b1ac-70d1ff3d00e2>) · 标记组 · excluded → adjacent。主要交付是面向数据中心部署的集群物理基础设施设计与自动化，而非构建推理运行时或训练平台。
  > Translate cluster architectures and technical requirements into complete, deployment-ready infrastructure designs.
- Cerebras · [Staff Software Engineer - Tools & Infrastructure / DevOps](<https://jobs.ashbyhq.com/cerebras/bc6bb81e-6ade-49a7-b76e-5123d87bcbba>) · 标记组 · excluded → adjacent。主要交付是支持开发者工作流的 CI/CD、构建与云基础设施，属于通用开发平台，而非模型训练或推理基础设施。
  > Design, build, and evolve CI/CD pipelines that support reliable and efficient build, test, and release workflows across the organization.
- CoreWeave · [Senior Software Engineer II, Observability](<https://coreweave.com/careers/job?4719120006&board=coreweave&gh_jid=4719120006>) · 标记组 · excluded → adjacent。主要交付是面向大规模 GPU 集群的日志、指标和追踪可观测性平台，属于通用基础设施平台，而非推理、训练或 GPU 计算基础设施本身。
  > Design, build, and own core observability infrastructure , including highly scalable and reliable logging, metrics, and tracing platforms.
- CoreWeave · [Staff Software Engineer, Performance- Weights & Biases](<https://coreweave.com/careers/job?4617013006&board=coreweave&gh_jid=4617013006>) · 标记组 · excluded → adjacent。主要负责 W&B 平台的通用性能与可扩展性优化、压测框架及回归防护，并非专注于推理运行时、训练基础设施或 GPU 性能。
  > You’ll design and lead experiments to improve system scalability and latency, develop standardized benchmarking and load testing frameworks
- CoreWeave · [Senior Network Capacity Planner](<https://coreweave.com/careers/job?4728781006&board=coreweave&gh_jid=4728781006>) · 标记组 · adjacent → excluded。主要交付是网络容量预测、硬件采购规划与利用率优化，而非 GPU 网络或计算基础设施性能的构建与开发。
  > Own capacity forecasting models for network infrastructure across backbone, metro, data center, and edge networks.
- CoreWeave · [Principal Solutions Specialist, Inference](<https://coreweave.com/careers/job?4706070006&board=coreweave&gh_jid=4706070006>) · 标记组 · excluded → adjacent。主要职责是面向客户推动推理服务的商业采用与市场拓展，并反馈产品路线图，而非直接建设推理运行时或基础设施。
  > you take newly launched services like CoreWeave Serverless and Dedicated Inference into new accounts and new industries in AMER
- Crusoe · [Staff Software Engineer, Developer Experience](<https://jobs.ashbyhq.com/Crusoe/7081cd4c-dda9-44d0-a4aa-41d4a5b7ddb9>) · 抽样组 · excluded → adjacent。主要交付是面向内部工程团队的开发者工具、构建与 CI/CD 基础设施，而非 ML 推理或训练平台。
  > Develop the libraries, tools, and pre-production environments necessary for vetting service APIs and complex microservice interactions.
- Etched · [Infrastructure Engineer - Labs](<https://jobs.ashbyhq.com/Etched/b4ad6323-3d69-4881-a2db-e3967afbae65>) · 标记组 · excluded → adjacent。主要交付是实验室与数据中心的裸机、网络和配置基础设施，服务于硬件验证及内部部署，属于通用基础设施平台。
  > The Infra Labs team builds and runs that infrastructure.
- IBM · [Principal Software Engineer, Data & AI Products](<https://freehire.me/api/v1/go/principal-software-engineer-data-ai-products-ibm-uu2cer2j?src=web>) · 抽样组 · excluded → adjacent。主要交付是企业数据产品、ELT 管道和 LLM 应用，涉及 MLOps，但不是模型服务或训练/GPU 基础设施。
  > Architect and build AI applications and intelligent features using large language models (LLMs) to enhance core data products
- IBM · [Sr. Consultant, Data Architect](<https://freehire.me/api/v1/go/sr-consultant-data-architect-ibm-lk4uxho3?src=web>) · 标记组 · excluded → adjacent。主要交付是客户云数据平台架构与数据工程，虽涉及 AI/ML 工作负载，但不是模型训练或推理基础设施。
  > Design platform topology, environment strategy, security and governance model
- IBM · [ML/AI Engineer – Senior Managing Consultant](<https://freehire.me/api/v1/go/ml-ai-engineer-senior-managing-consultant-ibm-pv2svclm?src=web>) · 标记组 · excluded → adjacent。职责以面向客户的机器学习解决方案和 MLOps 平台设计交付为主，未明确涉及推理运行时、训练基础设施或 GPU/HPC 性能。
  > Design Scalable ML Platforms: MLOps infrastructure, enterprise integration
- IBM · [AI Software Engineer, Digital Workforce](<https://freehire.me/api/v1/go/ai-software-engineer-digital-workforce-ibm-ybbcl6em?src=web>) · 抽样组 · excluded → adjacent。主要交付物是构建数字代理及其 RAG 应用，并部署到通用云平台；描述未表明负责模型推理运行时或训练基础设施。
  > Architect and lead the implementation of Agentic AI applications.
- IBM · [Application Developer-DevOps](<https://freehire.me/api/v1/go/application-developer-devops-ibm-smbz4iha?src=web>) · 标记组 · excluded → adjacent。主要负责通用 DevOps 工具配置、持续集成测试及应用部署，属于一般部署平台工作。
  > Install and Configure DevOps Tools: Set up and manage popular DevOps automation tools on cloud and non-cloud infrastructure
- IBM · [Application Developer-DevOps](<https://freehire.me/api/v1/go/application-developer-devops-ibm-zrk2vstr?src=web>) · 标记组 · excluded → adjacent。主要交付是通用 DevOps 与应用部署平台工作，包括工具配置、持续集成和应用发布，并非专门的 ML/GPU 基础设施。
  > Install, configure, and manage popular DevOps automation tools on both cloud and non-cloud infrastructure
- IBM · [Application Developer-DevOps](<https://freehire.me/api/v1/go/application-developer-devops-ibm-muqo7zdm?src=web>) · 标记组 · excluded → adjacent。主要负责通用 CI/CD 工具配置、应用部署和云/非云基础设施自动化，属于通用部署平台工作。
  > Install, configure, and manage popular DevOps automation tools on both cloud and non-cloud infrastructure
- IBM · [Backend & AI Infrastructure Engineer (Python, C++)](<https://freehire.me/api/v1/go/backend-ai-infrastructure-engineer-python-c-ibm-opx6p32e?src=web>) · 标记组 · excluded → adjacent。主要交付是企业数据集成后端与 MCP/智能体工具，属于运行智能体的通用平台，而非模型推理或训练基础设施。
  > Design, build, and maintain Python-based Model Context Protocol (MCP) servers, custom agent skills/tools, and backend services
- IBM · [Senior Consultant, Data Architect](<https://freehire.me/api/v1/go/senior-consultant-data-architect-ibm-aqyejepb?src=web>) · 标记组 · excluded → adjacent。主要交付是面向客户设计并实施云数据平台，属于通用云平台架构与交付，而非推理或训练基础设施。
  > Design platform topology, environment strategy, security and governance model
- Intel · [GPU Design Verification Engineer](<https://freehire.me/api/v1/go/gpu-design-verification-engineer-intel-6zzbsbos?src=web>) · 标记组 · excluded → needs_review。描述截断且未提供具体职责，无法判断主要技术交付物。
- Intel · [GPU Design Verification Engineer](<https://freehire.me/api/v1/go/gpu-design-verification-engineer-intel-vjl2ujzy?src=web>) · 标记组 · excluded → needs_review。描述内容不完整，未能确认主要职责或交付成果。
- Intel · [Graphics Software Development Engineer](<https://freehire.me/api/v1/go/graphics-software-development-engineer-intel-ksvkpcwh?src=web>) · 抽样组 · excluded → adjacent。主要交付物是 GPU 架构模拟器，用于架构探索、硬件验证和早期软件开发，属于硬件建模工具而非推理运行时或 GPU 执行基础设施。
  > Design, develop, and validate performance and functional simulation capabilities for Intel Xe Graphics.
- Microsoft · [Senior and Principal Software Engineer - Purchase Experiences](<https://freehire.me/api/v1/go/senior-and-principal-software-engineer-purchase-experiences-microsoft-acm5aiep?src=web>) · 标记组 · excluded → needs_review。描述信息不足且职责不完整，无法判断主要技术交付物。
- Microsoft · [Software Engineer II - CTJ - Top Secret](<https://freehire.me/api/v1/go/software-engineer-ii-ctj-top-secret-microsoft-pwh7ljfa?src=web>) · 标记组 · excluded → adjacent。主要交付是将 Azure 数据服务部署、扩展并运维至隔离及受监管云环境，属于通用云部署平台工作。
  > This team will be responsible for deploying and operating our Azure Data services in a Secure Work Area, including the infrastructure for collaboration within an Air-Gapped environment.
- Microsoft · [Principal Software Engineer, Developer Productivity - AI Experiences, Microsoft Edge](<https://freehire.me/api/v1/go/principal-software-engineer-developer-productivity-ai-experiences-microsoft-edge-microsoft-ndhm4mgw?src=web>) · 标记组 · excluded → adjacent。主要交付是支持浏览器工程团队的构建、测试、CI和AI代理工具等通用开发基础设施，并非ML或GPU基础设施。
  > Design and build scalable, reliable distributed infrastructure and shared tooling supporting thousands of engineers
- Microsoft · [Software Engineer 2 - Engineering Systems](<https://freehire.me/api/v1/go/software-engineer-2-engineering-systems-microsoft-mxrspyiw?src=web>) · 抽样组 · excluded → adjacent。主要交付是托管 npm、NuGet 和 PyPI 的分布式软件包服务及构建集成工具，属于通用工程与部署基础设施。
  > Develop scalable distributed services supporting protocols like npm, NuGet and PyPi.
- Microsoft · [Principal Software Engineer, Services & Backend Infrastructure - AI Experiences, Microsoft Edge](<https://freehire.me/api/v1/go/principal-software-engineer-services-backend-infrastructure-ai-experiences-microsoft-edge-microsoft-mskjklrx?src=web>) · 标记组 · adjacent → needs_review。描述被截断，未提供足够职责信息来确定主要技术交付物。
- Microsoft · [Data Engineer II - Data Platform](<https://freehire.me/api/v1/go/data-engineer-ii-data-platform-microsoft-gpgbl5zg?src=web>) · 标记组 · excluded → adjacent。主要交付是 Azure 上的数据平台、管道和分析数据服务，属于通用数据基础设施，并非模型训练或推理基础设施。
  > Design and build scalable, secure, and compliant data models, pipelines, and services on Azure
- Microsoft · [Software Engineer: Intern Opportunities for University Students, CoreAI, Redmond, WA](<https://freehire.me/api/v1/go/software-engineer-intern-opportunities-for-university-students-coreai-redmond-wa-microsoft-fskaihaf?src=web>) · 标记组 · excluded → adjacent。职责侧重通用 AI 软件与开发者工具，未明确负责推理运行时、模型服务或训练基础设施。
  > CoreAI is building a complete set of AI-powered developer tools
- Microsoft · [Software Engineer II & Sr. Software Engineer- OneFleet Team - CTJ - POLY](<https://freehire.me/api/v1/go/software-engineer-ii-sr-software-engineer-onefleet-team-ctj-poly-microsoft-2b5ipfc4?src=web>) · 标记组 · excluded → needs_review。描述内容不完整，未说明团队主要负责的技术交付物。
- Microsoft · [Principal Networking Hardware Engineer and/or Senior Principal Networking Hardware Engineer](<https://freehire.me/api/v1/go/principal-networking-hardware-engineer-and-or-senior-principal-networking-hardware-engineer-microsoft-p2tsjep2?src=web>) · 标记组 · adjacent → excluded。主要交付是网络硬件设计、验证与测试，不是推理运行时、GPU基础设施或相关平台。
  > Resolves current hardware design issues; analyze options for recurring hardware development engineering issues
- Microsoft · [Software Engineer II](<https://freehire.me/api/v1/go/software-engineer-ii-microsoft-ium64dbl?src=web>) · 标记组 · excluded → adjacent。主要交付是 Azure Monitor 的托管遥测管道与可观测性平台基础设施，属于通用云平台建设。
  > Build telemetry pipelines, monitoring components, data collection agents, or platform infrastructure.
- Microsoft · [Networking Hardware Engineer II and/or Senior Networking Hardware Engineer](<https://freehire.me/api/v1/go/networking-hardware-engineer-ii-and-or-senior-networking-hardware-engineer-microsoft-fm2kyxun?src=web>) · 标记组 · adjacent → excluded。主要职责是网络硬件产品的设计、验证与测试，不是 GPU 网络或推理及训练基础设施的开发。
  > Designs and develops automated testing solutions
- Microsoft · [Principal Software Development Engineer](<https://freehire.me/api/v1/go/principal-software-development-engineer-microsoft-nm4hy7zc?src=web>) · 标记组 · excluded → adjacent。主要交付是管理和监控 Azure 大规模云硬件的基础设施系统及遥测、健康监控和自动修复工具，属于通用云基础设施平台。
  > build and operate large-scale cloud infrastructure systems that power Azure
- Microsoft · [Software Engineer IDNA](<https://freehire.me/api/v1/go/software-engineer-idna-microsoft-ydb7cpbz?src=web>) · 标记组 · excluded → needs_review。描述仅列出安全愿景和编程语言要求，未说明主要技术职责或交付物。
- Microsoft · [Principal Software Engineer](<https://freehire.me/api/v1/go/principal-software-engineer-microsoft-isxbj7b2?src=web>) · 标记组 · excluded → adjacent。主要交付是 Fabric 多租户云平台的可靠性与分布式基础设施，并包含用于运维诊断的 AI agent 工作流。
  > Architect distributed systems so a single tenant spike or component failure cannot cascade
- Microsoft · [Principal Firmware Architect](<https://freehire.me/api/v1/go/principal-firmware-architect-microsoft-rpnngj2j?src=web>) · 标记组 · adjacent → excluded。主要交付物是云硬件平台的固件架构与开发，不属于推理运行时、模型服务或 GPU/HPC 基础设施。
  > Design and architect firmware solutions for Cloud Hardware systems, focusing on system-level End to End design, debugging and troubleshooting.
- Microsoft · [Software Engineer IDNA](<https://freehire.me/api/v1/go/software-engineer-idna-microsoft-nq6xujzj?src=web>) · 标记组 · excluded → needs_review。描述信息不足，无法判断该岗位的主要技术交付物。
- Oracle · [Senior Software Engineer, Core Infrastructure](<https://freehire.me/api/v1/go/senior-software-engineer-core-infrastructure-oracle-sokja4sa?src=web>) · 标记组 · excluded → adjacent。主要交付是云端共享文件存储的数据平面及可靠性改进，不涉及模型运行时或GPU/HPC基础设施。
  > Design, implement, and test improvements to NFS (v3 and v4) request handling, file-system metadata, and storage I/O.
- Oracle · [Lead Principal Data Systems Software Engineer - Database Appliance](<https://freehire.me/api/v1/go/lead-principal-data-systems-software-engineer-database-appliance-oracle-frjb2qkk?src=web>) · 标记组 · excluded → adjacent。主要交付是数据库设备的分布式软件与基础设施服务，涉及生产运行和开发，但未体现专门的机器学习或 GPU 平台建设。
  > Design, develop, and deploy software to improve the availability, scalability, and efficiency of Oracle products and services.
- Oracle · [Senior Platform Software Engineer](<https://freehire.me/api/v1/go/senior-platform-software-engineer-oracle-r56c22if?src=web>) · 标记组 · excluded → adjacent。主要交付是通用云端可观测性平台组件及其可靠性、兼容性和扩展性改进，不涉及模型或 GPU 基础设施。
  > delivering a world-class Integrated Observability and Management platform for our customers
- Oracle · [Software Developer 2](<https://freehire.me/api/v1/go/software-developer-2-oracle-corporation-s2wlm4vz?src=web>) · 标记组 · excluded → adjacent。职责涵盖通用云平台、CI/CD 与分布式系统开发，但未明确涉及模型服务、训练基础设施或 GPU/HPC 性能。
  > Design and Development for automated CI/CD pipelines
- Oracle · [Lead Principal Core Infrastructure Engineer](<https://www.adzuna.com/land/ad/6017068891?se=5uU_kQL-8RG1huv9FxMNRw&utm_medium=api&utm_source=aa2b179f&v=C0651F6794D7D908E8F32BF4CEAB6FBD38ECFBEF>) · 标记组 · adjacent → needs_review。描述只提到通用分布式系统与数据平面，未说明主要交付物是否属于所定义的基础设施类别。
- Oracle · [Principal Platform Software Engineer](<https://freehire.me/api/v1/go/principal-platform-software-engineer-oracle-nyjavjc5?src=web>) · 标记组 · excluded → adjacent。主要交付是面向工程团队的通用开发者平台与分布式服务，涵盖开发工具、CI/CD和AI工作流，并非模型推理或训练基础设施。
  > Design and build scalable distributed services, APIs, developer tools, and user-facing experiences for OCI engineering teams.
- Oracle · [Principal Core Infrastructure Engineer (Nashville, TN)](<https://freehire.me/api/v1/go/principal-core-infrastructure-engineer-nashville-tn-oracle-6m3iac3m?src=web>) · 标记组 · excluded → adjacent。主要职责是 OCI 网络云基础设施架构与客户升级支持，属于一般云平台及部署领域，而非专门的 ML/GPU 基础设施。
  > This role will focus on Customer Engagement and success .
- Oracle · [Software Developer 2](<https://freehire.me/api/v1/go/software-developer-2-oracle-corporation-jclrmusl?src=web>) · 标记组 · excluded → needs_review。职责仅概述通用软件开发与测试，未说明具体产品或技术交付物，无法判断主要工作方向。
- Oracle · [Director, Data Center GPU Handover](<https://freehire.me/api/v1/go/director-data-center-gpu-handover-oracle-jrywwk4b?src=web>) · 标记组 · excluded → adjacent。主要交付物是数据中心容量建设与交接，属于支撑 GPU 集群部署的通用基础设施交付，而非 GPU 平台或运行时开发。
  > Oversees end-to-end delivery of data center capacity ensuring successful execution from planning and design through construction, commissioning, operational readiness, and handoff
- Oracle · [Software Developer 2](<https://freehire.me/api/v1/go/software-developer-2-oracle-rflygboa?src=web>) · 标记组 · excluded → adjacent。工作重点是通用 CI/CD 与 Web 开发，未显示模型或 GPU 基础设施职责。
  > Design and Development for automated CI/CD pipelines
- Oracle · [Principal Platform Software Engineer](<https://freehire.me/api/v1/go/principal-platform-software-engineer-oracle-ae5dmqjj?src=web>) · 标记组 · adjacent → excluded。主要交付物是日志采集服务与代理，侧重可靠性和生产运维，不属于机器学习或 GPU 基础设施。
  > Design and develop distributed services and collection agents for reliable, high-volume log ingestion.
- Oracle · [Lead Principal Core Infrastructure Engineer (Nashville, TN)](<https://freehire.me/api/v1/go/lead-principal-core-infrastructure-engineer-nashville-tn-oracle-p7rzjedb?src=web>) · 标记组 · excluded → adjacent。主要职责是 OCI 网络云基础设施架构、可靠性与客户部署支持，属于通用云基础设施，而非专门的 ML/GPU 平台或运行时。
- Oracle · [Firmware Architect](<https://freehire.me/api/v1/go/firmware-architect-oracle-3t6wbbuu?src=web>) · 标记组 · excluded → needs_review。描述仅为泛化的软件开发与架构职责，未说明固件或其他主要技术交付物。
- Oracle · [Senior Network Developer (AI Infrastructure)](<https://freehire.me/api/v1/go/senior-network-developer-ai-infrastructure-oracle-6xpwikex?src=web>) · 标记组 · excluded → adjacent。主要交付是数据中心与云环境的网络系统、自动化测试及运维监控，属于通用基础设施平台工作，并非专门构建AI推理或训练基础设施。
  > Designs and develops advanced network fabric and systems to support large-scale enterprise, data center, or cloud-based networking environments.
- Oracle · [Principal Application Software Engineer](<https://freehire.me/api/v1/go/principal-application-software-engineer-oracle-rntu4iwa?src=web>) · 标记组 · excluded → adjacent。职责横跨云平台工程与医疗应用开发，主要交付是云原生服务、平台能力及客户应用，而非专门的 ML/GPU 基础设施。
  > Build and support healthcare applications, APIs, integrations, and platform capabilities.
- Reflection · [Member of Technical Staff - Engineering Lead, Data Acquisition](<https://jobs.ashbyhq.com/reflectionai/90f44c78-5612-40ca-91b8-71575d774cf9>) · 标记组 · adjacent → excluded。主要交付是构建用于模型训练的数据采集、处理与存储系统，而非定义所列的推理、训练基础设施或 ML 平台。
  > The ingestion layer is the machinery that turns the open web, licensed corpora, and other large-scale sources into well-structured, versioned, auditable datasets for pre-training.
- Salesforce · [Principal Software Engineer - Edge Network](<https://freehire.me/api/v1/go/principal-software-engineer-edge-network-salesforce-iz5iicq5?src=web>) · 标记组 · excluded → adjacent。主要交付是边缘网络平台能力（安全边界、TLS 终止和缓存），属于通用网络与部署基础设施，未见 ML/GPU 专用平台职责。
  > that delivers a secure perimeter, TLS termination and caching
- Salesforce · [Principal Software Engineer - NetSec DDoS](<https://freehire.me/api/v1/go/principal-software-engineer-netsec-ddos-salesforce-npokmh2s?src=web>) · 标记组 · excluded → needs_review。描述内容不完整，未说明该岗位主要交付的技术成果。
- Salesforce · [Senior Software Engineer - Management Plane Engineering](<https://freehire.me/api/v1/go/senior-software-engineer-management-plane-engineering-salesforce-m7zdu4xc?src=web>) · 标记组 · excluded → adjacent。主要交付是用于安全管理生产基础设施变更的控制平面与运维工具，而非模型服务或训练基础设施。
  > build the AI-powered control plane behind Salesforce’s global infrastructure
- Salesforce · [Lead Software Engineer, AI Labs (Product and Customer Facing) - Cleared](<https://freehire.me/api/v1/go/lead-software-engineer-ai-labs-product-and-customer-facing-cleared-salesforce-artlu545?src=web>) · 标记组 · excluded → adjacent。职责以面向客户的 AI 产品与生产服务交付、云架构部署为主，虽包含 ML 工具和流水线，但未体现专门构建模型运行或训练基础设施。
  > Design, build, deploy, and maintain production software and AI services, such as APIs, UIs, and agentic evaluators
- Salesforce · [Principal Software Engineer (PMTS, Research & Insights)](<https://freehire.me/api/v1/go/principal-software-engineer-pmts-research-insights-salesforce-f7y4i5tf?src=web>) · 标记组 · excluded → adjacent。主要交付是面向研究证据的数据与检索平台及其 LLM 代理层，属于应用和部署平台，而非模型训练或推理基础设施。
  > Design, build, and operate the core services of R&I’s evidence platform
- Salesforce · [Senior Software Engineering - SIEM Platform](<https://freehire.me/api/v1/go/senior-software-engineering-siem-platform-salesforce-m4khupeh?src=web>) · 标记组 · excluded → needs_review。描述被截断，仅能确认涉及 SIEM 安全平台，无法识别主要技术交付物。
- Salesforce · [Principal Software Engineer (PMTS), Research & Insights](<https://freehire.me/api/v1/go/principal-software-engineer-pmts-research-insights-salesforce-ojqggh3u?src=web>) · 标记组 · excluded → adjacent。主要交付是面向研究与客户证据的检索、数据管道和智能体应用平台，而非模型训练或推理基础设施。
  > Build and operate the retrieval and agent layer behind R&I Skills and Synthetic Job Performers
- Salesforce · [Senior Director, Software Engineering - MeshMesh](<https://freehire.me/api/v1/go/senior-director-software-engineering-meshmesh-salesforce-cz46x5j4?src=web>) · 标记组 · excluded → adjacent。主要交付是面向客户的云端网状网络 SaaS 平台，属于通用平台工程，并非模型推理或训练基础设施。
  > The MeshMesh team is building the next-generation mesh networking platform for Salesforce customers.
- Salesforce · [Staff & Senior Staff Software Engineer, Data Platform - Slack](<https://freehire.me/api/v1/go/staff-senior-staff-software-engineer-data-platform-slack-salesforce-lsept7qw?src=web>) · 标记组 · excluded → adjacent。主要交付是支持分析型智能体的数据平台，涵盖数据接入、语义层与分析工具，属于通用数据基础设施及智能体平台。
  > Build data platform for agents.
- Salesforce · [Principal Backend Software Engineer, Agentforce Operations](<https://freehire.me/api/v1/go/principal-backend-software-engineer-agentforce-operations-salesforce-6p3b4o3s?src=web>) · 标记组 · excluded → adjacent。主要交付是面向敏感环境、可在客户侧运行的公共部门业务平台，属于通用平台开发与部署，而非专门的 ML 或 GPU 基础设施。
  > Architect, design, and deliver high-quality, scalable, and trusted code capable of running in limited connectivity deployments.
- Salesforce · [Software Engineering, (MTS) Identity Access Management (Mulesoft)](<https://freehire.me/api/v1/go/software-engineering-mts-identity-access-management-mulesoft-salesforce-ydmduvkn?src=web>) · 标记组 · excluded → needs_review。描述未提供具体职责，无法判断主要技术交付物。
- Salesforce · [Principal Software Engineer - NetSec DDoS](<https://www.adzuna.com/land/ad/6016375147?se=zm-G3Z798RGyMagwGNGV9w&utm_medium=api&utm_source=aa2b179f&v=0399C10F695B02A151DB022B0AF96F7DADF130FA>) · 标记组 · excluded → needs_review。描述未提供具体职责，无法判断主要技术交付物。
- TensorWave · [WAN & Backbone Senior Network Engineer](<https://jobs.ashbyhq.com/TensorWave/b16e3691-95fa-4f92-8f68-1659556282a8>) · 标记组 · excluded → adjacent。主要职责是设计和运营全球骨干网、数据中心互联及广域网连接，属于为AI算力提供的网络基础设施，而非GPU或模型运行平台。
  > Design and operate the global backbone (Juniper MX), POP builds and DCI.
- TensorWave · [Data Hall Build Lead](<https://jobs.ashbyhq.com/TensorWave/c54e933a-f47d-47b5-8087-3835a029eea9>) · 标记组 · excluded → adjacent。主要负责GPU数据中心机房建设与集群部署的现场施工、调试和交付，属于基础设施部署，而非开发GPU运行时或计算平台。
  > Lead day-to-day build execution for GPU halls and pods
- TensorWave · [Senior Network Development Engineer, Edge](<https://jobs.ashbyhq.com/TensorWave/e018850e-457b-4890-9b96-005e7edff603>) · 标记组 · excluded → adjacent。主要交付是数据中心边缘路由器、防火墙及 AWS 边界网络的设计、部署与运维，属于通用基础设施网络平台。
  > Own the edge design and standard: PTX and MX edge routers, site firewalls (Juniper SRX4700 in MNHA), management firewalls (SRX1600) and the AWS border (Direct Connect, Shield).
- TensorWave · [Data Hall Design Engineer](<https://jobs.ashbyhq.com/TensorWave/8f745dff-0683-417f-bced-df06efa797eb>) · 标记组 · excluded → adjacent。主要交付物是为 GPU 数据中心设计机房、电力与冷却系统，属于支撑算力的基础设施，而非 GPU 计算或模型运行平台本身。
  > Produce and own data hall design packages: hall layouts, rack elevations, electrical one-lines, power distribution, cooling P&IDs and white space plans.
- Tenstorrent · [Infrastructure Automation Engineer, Metal](<https://job-boards.greenhouse.io/tenstorrent/jobs/5105201007>) · 标记组 · excluded → adjacent。主要交付是使用 Ansible/AWX 自动化大型 AI 集群的基础设施配置与部署，属于通用基础设施平台工作。
  > Design and maintain automation frameworks using Ansible and AWX for infrastructure provisioning and configuration.
- TikTok · [Senior Machine Learning Engineer (Multiple Positions)](<https://freehire.me/api/v1/go/senior-machine-learning-engineer-multiple-positions-tiktok-e42a5cfi?src=web>) · 标记组 · adjacent → excluded。主要交付是推荐与搜索算法及用户行为模型，不是模型运行时或训练基础设施平台。
  > Research and design ML models to optimize systems, features, algorithms, and product strategies.
