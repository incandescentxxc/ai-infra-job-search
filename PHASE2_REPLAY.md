# Phase 2 · 部门白名单与技术标题补筛

**建议下一轮对 264 条做 JD 精筛。** 同一份 27 家美国岗位快照中，相比原先 674 条少 410 条（60.8%）。其中 178 条与[人工标题清单](PHASE2_SMALL_COMPANIES.md)重合，另有 86 条值得复核。已知参考清单来自旧版保留集，且本轮在同一批数据上调过规则；这些比例衡量标题清单的覆盖情况，不能估计真实岗位召回率。

## 对照实验

| 规则（均接在旧版之后） | 待读 JD | 找回 183 条中的 | 清单覆盖率 | 清单外保留 |
|---|---:|---:|---:|---:|
| 旧版 | 674 | 183 | 100% | 491 |
| 仅部门白名单 | 190 | 124 | 67.8% | 66 |
| 部门白名单或技术标题 | 288 | 178 | 97.3% | 110 |
| 再排除明确职能 | 264 | 178 | 97.3% | 86 |

1. 保留旧版地点、部门及标题排除。811 条美国初检记录中 137 条在此步排除。
2. 部门全名匹配 Engineering、Software、Software Engineering、Research & Engineering、Engineering & Science、Platform、Infra、AI Stack 等，先去掉数字前缀和多余空白。
3. 其他部门和无部门记录，按标题补回 inference、kernel、compiler、training、GPU、HPC、software、network、MTS、Engineering Manager 等。98 条补回记录中有 54 条在参考清单里。
4. 暂缓销售、法务、采购、施工、项目管理、产品安全等明确职能。保留 Staff 和工程管理。若对所有含 Security 的标题一律排除会降至 259 条，并漏掉 adaption 的 Platform Engineer, APIs and Security。其职责包含推理平台多租户、隔离与配额，适合读 JD 判断，所以收窄到具体安全职能。

## 五条漏选的职责复核

| 公司 | 标题 | 快照正文中的主要职责 | 初步判断 |
|---|---|---|---|
| Etched | Core Engineering Intern | 内部工具、制造流程原型、研发助手 | 偏内部工具 |
| Groq | Sr. Data Engineer | 分析客户使用 GroqCloud 的数据 | 偏业务分析 |
| IREN | Senior Manager, Chaos Engineering | 云端 SRE 团队的故障演练与恢复 | 可靠性方向，职级无关 |
| MatX | Rust SW-Silicon Co-verification Engineer | 用 Rust 模拟器与 RTL 做差分验证 | 芯片验证边界岗 |
| TensorWave | Operations Engineer | 监控、执行操作手册、轮班升级故障 | 偏运维 |

暂缓组另抽查了 TensorWave Technical Support Engineer、Velaura AI 加速器验证、Tenstorrent Engineer, Product 等。正文有训练或推理词汇，但主要交付分别为客户排障、硬件验证、开发者产品。少量定向抽查无法排除其他漏选。下一次应在新快照上随机抽查暂缓组，同时复核旧版已排除的 137 条中是否有漏选。

## 每家公司

| 公司 | 美国初检 | 旧版 | 仅部门 | 部门或标题 | 新版 | 找回 / 参考 |
|---|---:|---:|---:|---:|---:|---:|
| AI21 Labs | 1 | 0 | 0 | 0 | 0 | 0 / 0 |
| Axelera AI | 6 | 6 | 0 | 2 | 1 | 0 / 0 |
| Bretton AI | 5 | 3 | 3 | 3 | 3 | 2 / 2 |
| Cerebras | 101 | 93 | 37 | 48 | 44 | 34 / 34 |
| DensityAI | 32 | 25 | 4 | 5 | 5 | 2 / 2 |
| Etched | 122 | 108 | 39 | 49 | 49 | 25 / 26 |
| GMI Cloud | 35 | 19 | 9 | 12 | 9 | 8 / 8 |
| Groq | 11 | 11 | 0 | 3 | 3 | 2 / 3 |
| IREN | 54 | 52 | 0 | 14 | 10 | 9 / 10 |
| Inferact | 28 | 21 | 18 | 18 | 16 | 13 / 13 |
| Inworld AI | 3 | 3 | 0 | 1 | 1 | 1 / 1 |
| MatX | 52 | 47 | 6 | 8 | 8 | 7 / 8 |
| NormalComputing | 32 | 31 | 5 | 8 | 8 | 6 / 6 |
| OpenRouter | 28 | 17 | 11 | 11 | 9 | 3 / 3 |
| PaleBlueDot AI | 6 | 6 | 0 | 4 | 4 | 4 / 4 |
| Parasail | 10 | 4 | 1 | 1 | 1 | 1 / 1 |
| Prior Labs | 20 | 14 | 8 | 8 | 8 | 6 / 6 |
| Reflection | 40 | 32 | 7 | 26 | 23 | 16 / 16 |
| ScaleDown | 2 | 2 | 0 | 2 | 2 | 2 / 2 |
| Snorkel AI | 41 | 33 | 9 | 14 | 13 | 7 / 7 |
| TensorWave | 47 | 34 | 22 | 22 | 22 | 14 / 15 |
| Tenstorrent | 87 | 79 | 0 | 16 | 12 | 6 / 6 |
| The San Francisco Compute Company | 15 | 11 | 6 | 6 | 6 | 3 / 3 |
| Velaura AI | 3 | 3 | 0 | 0 | 0 | 0 / 0 |
| Vultr | 10 | 10 | 0 | 2 | 2 | 2 / 2 |
| adaption | 10 | 8 | 3 | 3 | 3 | 3 / 3 |
| true foundry | 10 | 2 | 2 | 2 | 2 | 2 / 2 |

## 复现和审核

运行 `python3 tools/phase2_replay.py`。脚本只读现有 SQLite 与人工标题清单，按链接匹配，使用本轮快照。正式规则仍使用旧版，待下一批验证。[实验代码](tools/phase2_replay.py)

## 新版保留、人工清单未选的 86 条

以下是优先核查的分歧项，按公司排序。
- Axelera AI · [Director - Hardware Engineering, AI Infrastructure Systems](<https://jobs.ashbyhq.com/axelera/0122a0ab-3f54-4ade-a21f-4e30425e1aa2>) · title
- Bretton AI · [Software Engineer, Product](<https://jobs.ashbyhq.com/brettonai/191496c7-6aa7-4d11-897d-7681aec0e6b9>) · department
- Cerebras · [AI Datacenter Infra engineer](<https://jobs.ashbyhq.com/cerebras/3a943706-87b4-4a0f-b1ac-70d1ff3d00e2>) · department
- Cerebras · [Applied AI/ML Scientist](<https://jobs.ashbyhq.com/cerebras/aa63c764-2bca-479f-92eb-e2e2c942e383>) · title
- Cerebras · [Applied Machine Learning Research Scientist](<https://jobs.ashbyhq.com/cerebras/d654a704-2c58-4ba6-9109-2c92aecb2503>) · department
- Cerebras · [Deployment Network Manager – Global Data Center Build and Deploy](<https://jobs.ashbyhq.com/cerebras/465e7d06-93c1-49e5-a2c9-7088d1bcda0a>) · title
- Cerebras · [Director / Senior Manager, Reliability Tooling](<https://jobs.ashbyhq.com/cerebras/60cff66e-9169-46ab-b667-fa68536a9b1a>) · department
- Cerebras · [Infrastructure Engineer (Data Center Operations)](<https://jobs.ashbyhq.com/cerebras/07120606-8ddb-43bd-8e79-453573c84760>) · department
- Cerebras · [ML Research Scientist - Inference ML](<https://jobs.ashbyhq.com/cerebras/cb57dac6-84cc-4860-9732-39c60514a2ab>) · department
- Cerebras · [Senior Member of Technical Staff (Sr. Reliability Engineer)](<https://jobs.ashbyhq.com/cerebras/43c60fa4-0622-4fa1-a066-c3f800820952>) · title
- Cerebras · [Senior Technical Manager, Cluster Hardware and Software Lab](<https://jobs.ashbyhq.com/cerebras/87bf4d5b-cacd-44b0-b28a-91f9765d4613>) · department
- Cerebras · [Technical Lead Manager - AI Productivity](<https://jobs.ashbyhq.com/cerebras/93fb0ebf-f6e5-4b7b-aec2-ab94cae7f060>) · department
- DensityAI · [Global Supply Chain Manager- Contract Manufacturing](<https://job-boards.greenhouse.io/densityai/jobs/4294252009>) · department
- DensityAI · [Performance Verification Engineer](<https://job-boards.greenhouse.io/densityai/jobs/4265800009>) · title
- DensityAI · [Technical Intern (Summer & Fall 2027)](<https://job-boards.greenhouse.io/densityai/jobs/4435621009>) · department
- Etched · [Capital Projects - Electrical Infrastructure Engineer](<https://jobs.ashbyhq.com/Etched/4cd00190-49b5-44a5-b457-e3f4e3d1c2e8>) · title
- Etched · [Data Center Engineer](<https://jobs.ashbyhq.com/Etched/bb2d320e-50d1-4182-a0c8-975ad2015e1c>) · department
- Etched · [Electrical Engineer, Hardware Systems](<https://jobs.ashbyhq.com/Etched/61860739-5aa9-4f64-920d-f4c1cca71af8>) · department
- Etched · [Electrical Platform Intern](<https://jobs.ashbyhq.com/Etched/904ddf46-55fc-4a8f-8b49-f32cfe88116a>) · department
- Etched · [Emulation Engineer, Hardware Prototyping (HAPS)](<https://jobs.ashbyhq.com/Etched/bab9e9c5-d0b0-4bac-b784-20a177a6fc3a>) · department
- Etched · [FATP Lead Engineer](<https://jobs.ashbyhq.com/Etched/47070c8a-568b-4ae0-8ba9-0cdfc9ae038e>) · department
- Etched · [Hardware Validation Engineer](<https://jobs.ashbyhq.com/Etched/ccf2ae62-5490-4a59-87e8-8761f573b22a>) · department
- Etched · [IT Engineer](<https://jobs.ashbyhq.com/Etched/890fd360-d558-4fa6-921d-32ff9e58e7e2>) · department
- Etched · [Infrastructure Engineering & Projects Intern](<https://jobs.ashbyhq.com/Etched/1a92048c-60e0-445b-a84e-8f008f1cf47b>) · title
- Etched · [Internal Acceleration, Engineer (ASIC)](<https://jobs.ashbyhq.com/Etched/e88d1367-9166-4a00-b450-f194163c7225>) · department
- Etched · [Internal Acceleration, Engineer (Hardware)](<https://jobs.ashbyhq.com/Etched/614b3592-9043-4c68-9808-bf2747d57146>) · department
- Etched · [Internal Acceleration, Engineer (Production)](<https://jobs.ashbyhq.com/Etched/778a762d-4a30-4a8b-aad9-ee18855ce75c>) · department
- Etched · [Mechanical / Thermal Intern](<https://jobs.ashbyhq.com/Etched/f05e3218-5ec7-41d1-bc99-bb7014422229>) · department
- Etched · [Mechanical Engineer](<https://jobs.ashbyhq.com/Etched/79b51baf-67eb-4857-a1ae-abcb649feab8>) · department
- Etched · [Optical Engineer](<https://jobs.ashbyhq.com/Etched/38eac11e-2970-40d1-a477-4e08311371f0>) · department
- Etched · [PCB Layout Engineer](<https://jobs.ashbyhq.com/Etched/ed7a1d2e-df45-4d35-8965-e989fbbc2ce9>) · department
- Etched · [Platform Mechanical Engineering Lead](<https://jobs.ashbyhq.com/Etched/6a6fbd52-85a3-4226-93d8-fa96c263946a>) · department
- Etched · [Platform Product Reliability](<https://jobs.ashbyhq.com/Etched/fbade92c-43c8-4e8d-931a-be9c5ec27b5b>) · department
- Etched · [Power Integrity Engineer](<https://jobs.ashbyhq.com/Etched/ba35dfd4-168a-46c9-884a-f02570ad8a99>) · department
- Etched · [Power Validation Engineer](<https://jobs.ashbyhq.com/Etched/40365c15-37d2-4266-a042-5a21bfb9212b>) · department
- Etched · [SI Engineer](<https://jobs.ashbyhq.com/Etched/29b3d505-232f-410f-996f-4099adeaa1af>) · department
- Etched · [SI/PI Engineer](<https://jobs.ashbyhq.com/Etched/d02d77c6-5e99-4184-9e3b-a2180152f95d>) · department
- Etched · [SI/PI Intern](<https://jobs.ashbyhq.com/Etched/45639738-0414-43e2-a5e7-b4acc928d62d>) · department
- Etched · [Test Architect, Factory Acceleration](<https://jobs.ashbyhq.com/Etched/18759ff9-7435-4d44-8c50-844fda60803a>) · department
- GMI Cloud · [GPU Resource Acquisition Manager](<https://jobs.ashbyhq.com/gmi-cloud/83e5c3b1-ce6e-4a06-a2e2-8024bfb9fb4f>) · title
- Groq · [Sr. Software Engineer, Full Stack](<https://freehire.me/api/v1/go/sr-software-engineer-full-stack-groq-afov22zs?src=web>) · title
- IREN · [Senior Manager, Strategic Contracting- Network & Fiber](<https://freehire.me/api/v1/go/senior-manager-strategic-contracting-network-fiber-iren-7xjxxish?src=web>) · title
- Inferact · [GRC Lead](<https://jobs.ashbyhq.com/inferact/229b4fde-c993-4e66-82fc-7baee461d9df>) · department
- Inferact · [MTS, Full-Stack Product Engineer](<https://jobs.ashbyhq.com/inferact/74bb71b7-71a0-4fc8-a203-b752d2d03ca3>) · department
- Inferact · [Webflow Contractor](<https://jobs.ashbyhq.com/inferact/1a871914-b3a9-4291-aac0-e9f151daa9d3>) · department
- MatX · [Technical Editor](<https://jobs.ashbyhq.com/matx/50fb9e9c-adee-42b5-956f-9ed00643eebd>) · department
- NormalComputing · [Hardware Engineer, Performance Modeling](<https://jobs.ashbyhq.com/NormalComputing/4b75d4ea-84f7-4d04-83a2-4ab2dc42abc9>) · title
- NormalComputing · [Solutions Engineer, AI Infrastructure](<https://jobs.ashbyhq.com/NormalComputing/c1974eda-ca4c-4b59-b04d-dd493385cce7>) · title
- OpenRouter · [AI Provider Operations & Support Engineer](<https://jobs.ashbyhq.com/openrouter/58dd70b9-f387-4ba1-8bee-1033f91e76ee>) · department
- OpenRouter · [Partner Development Manager, Growth](<https://jobs.ashbyhq.com/openrouter/aaedc311-8b0c-40a0-af13-df82ba10f6af>) · department
- OpenRouter · [Software Engineer, Developer Products](<https://jobs.ashbyhq.com/openrouter/dcc05e06-39fa-4860-a50c-5e2f8d57263a>) · department
- OpenRouter · [Software Engineer, Enterprise](<https://jobs.ashbyhq.com/openrouter/0c6bbb7f-ea09-45b6-b185-8a17a8de214d>) · department
- OpenRouter · [Software Engineer, Identity Platform](<https://jobs.ashbyhq.com/openrouter/8930eaba-071f-4b08-b598-306cb691b0d4>) · department
- OpenRouter · [Software Engineer, Money Platform](<https://jobs.ashbyhq.com/openrouter/7bff9169-ffb2-4a03-a0ee-2a5e73c0c0dd>) · department
- Prior Labs · [Research Scientist, Foundation Model](<https://jobs.ashbyhq.com/prior-labs/b37463f2-775d-42e0-8c58-4ec26927534b>) · department
- Prior Labs · [Research Scientist, Foundational Data Science](<https://jobs.ashbyhq.com/prior-labs/f3b358fd-7cc8-417c-9181-c02213935e54>) · department
- Reflection · [MTS - Platform Foundations, Security](<https://jobs.ashbyhq.com/reflectionai/d3c0c44e-6473-44bf-bda9-572966310171>) · department
- Reflection · [MTS - Shared Services, Security](<https://jobs.ashbyhq.com/reflectionai/e3895d12-7afd-4a9e-b568-61be03729838>) · department
- Reflection · [MTS Lead, Technology & Security Engineering](<https://jobs.ashbyhq.com/reflectionai/a4557506-cc62-4efc-b051-c393067c2740>) · title
- Reflection · [MTS, IT Engineer](<https://jobs.ashbyhq.com/reflectionai/af9706e4-0bcb-45cf-ac72-b6150875c12b>) · title
- Reflection · [MTS, Technology & Security Engineering](<https://jobs.ashbyhq.com/reflectionai/b8754754-e927-41db-8c33-3a5f72653631>) · title
- Reflection · [Member of Technical Staff - Multilingual Data](<https://jobs.ashbyhq.com/reflectionai/4b11103d-3087-4a95-b31c-64a0357818d7>) · title
- Reflection · [Member of Technical Staff - Safety](<https://jobs.ashbyhq.com/reflectionai/5c614820-83b4-49ad-bb6d-0d49f09c078b>) · title
- Snorkel AI · [Engineering Manager, Product Engineering](<https://job-boards.greenhouse.io/snorkelai/jobs/6269345004?gh_jid=6269345004>) · department
- Snorkel AI · [Head of Growth - AI Network](<https://job-boards.greenhouse.io/snorkelai/jobs/6211057004?gh_jid=6211057004>) · title
- Snorkel AI · [IT Operations Engineer](<https://job-boards.greenhouse.io/snorkelai/jobs/6285317004?gh_jid=6285317004>) · department
- Snorkel AI · [Research Scientist - RL Training](<https://job-boards.greenhouse.io/snorkelai/jobs/6009496004?gh_jid=6009496004>) · title
- Snorkel AI · [Senior/Staff Applied AI Engineer - Enterprise AI Solutions](<https://job-boards.greenhouse.io/snorkelai/jobs/6204368004?gh_jid=6204368004>) · title
- Snorkel AI · [Staff GRC Engineer](<https://job-boards.greenhouse.io/snorkelai/jobs/6150444004?gh_jid=6150444004>) · department
- TensorWave · [Colo Facility Operations Leader](<https://jobs.ashbyhq.com/TensorWave/41073eb8-0e3e-49aa-8c21-673e049cf2f8>) · department
- TensorWave · [Data Hall Build Lead](<https://jobs.ashbyhq.com/TensorWave/c54e933a-f47d-47b5-8087-3835a029eea9>) · department
- TensorWave · [Data Hall Design Engineer](<https://jobs.ashbyhq.com/TensorWave/8f745dff-0683-417f-bced-df06efa797eb>) · department
- TensorWave · [Full Stack Engineer](<https://jobs.ashbyhq.com/TensorWave/e10b179f-c569-46ff-a0d9-01d20f731d30>) · department
- TensorWave · [Hardware Diagnostics Engineer - Infrastructure](<https://jobs.ashbyhq.com/TensorWave/ac9e5f0f-84c4-4edf-b308-159c2f87d96b>) · department
- TensorWave · [Platform Experience Owner](<https://jobs.ashbyhq.com/TensorWave/3b607676-9d9b-47f0-8524-68b6260bc109>) · department
- TensorWave · [Regional Leader, Data Center Operations](<https://jobs.ashbyhq.com/TensorWave/b9238cb0-61b6-4a3c-a366-170e028c0c1e>) · department
- TensorWave · [Senior Hardware Diagnostics Engineer - Infrastructure](<https://jobs.ashbyhq.com/TensorWave/5fa1f9f4-b9c2-43a9-9b15-de05d087e8df>) · department
- Tenstorrent · [CPU Verification Fellow, RISC-V High-Performance Processor](<https://job-boards.greenhouse.io/tenstorrent/jobs/5148052007>) · title
- Tenstorrent · [Engineer, CPU Performance Verification](<https://job-boards.greenhouse.io/tenstorrent/jobs/5284404007>) · title
- Tenstorrent · [Performance Architect, CPU Cluster](<https://job-boards.greenhouse.io/tenstorrent/jobs/5240032007>) · title
- Tenstorrent · [Performance Modeling Architect](<https://job-boards.greenhouse.io/tenstorrent/jobs/5165938007>) · title
- Tenstorrent · [Principal Engineer, SoC Platform Architect](<https://job-boards.greenhouse.io/tenstorrent/jobs/5299561007>) · title
- Tenstorrent · [Server CPU Platform Architect](<https://job-boards.greenhouse.io/tenstorrent/jobs/5309737007>) · title
- The San Francisco Compute Company · [Customer Support Engineer](<https://jobs.ashbyhq.com/sfcompute/7a770cc5-f613-49e5-a651-0ab2342513ee>) · department
- The San Francisco Compute Company · [Senior Product Engineer](<https://jobs.ashbyhq.com/sfcompute/d12268a2-7e2b-4ef3-b53b-0808c648c427>) · department
- The San Francisco Compute Company · [Senior Software Engineer - Billing](<https://jobs.ashbyhq.com/sfcompute/d700d817-875e-4152-940f-1132d9883210>) · department
