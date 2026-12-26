# AI Infra Scout

**A job board that gets AI Infra.** Find US engineering roles building training systems, inference engines and the software that makes GPUs useful.

[Browse jobs](https://aiinfrajobs.work/) · [Suggest a company or report a mismatch](https://github.com/incandescentxxc/ai-infra-job-search/issues/new/choose) · [Contribute](CONTRIBUTING.md)

The board opens with **Strong Fit** roles. Turn on **Include adjacent** to explore transferable systems work. Search by keyword and filter by company, city, level or posting date. Open a role to read the original job description and follow the employer's application link. The interface is available in English and Chinese.

## What counts as AI infrastructure?

The first question is **what will this person or their team actually build?** A role implementing a GPU scheduler for training clusters can qualify even if its title just says “Software Engineer.” A full-stack role building an ads dashboard does not qualify just because its employer runs large AI clusters.

| Example responsibility | Classification | Why |
| --- | --- | --- |
| Build distributed training, inference autoscaling or model serving engines | Strong Fit | Direct responsibility for training or serving |
| Develop ML compilers, framework internals, GPU kernels or AI workload performance models | Strong Fit | Improves model execution directly |
| Build a general Kubernetes scheduler, OS runtime, GPU network or high-throughput storage path | Adjacent | Closely transferable systems skills |
| Train ranking models or run ML infrastructure dedicated to ads, search or recommendations | Adjacent | Specialized in a particular application domain |
| Build a product UI, call a model API or administer cloud accounts | Excluded | No concrete ownership of the underlying ML systems |

Technical requirements support the decision. Company focus helps resolve borderline work, such as storage at a GPU cloud provider. Managers are assessed by their team's work. Research engineering can qualify when it directly advances training or inference. Seniority is a display filter.

### How V7 decides

A single Jev request asks two questions about the same job description. **Q1** asks whether the work directly builds core training or inference systems. **Q2** asks whether the role belongs in the broader list, including both core and adjacent positions.

| Q1 | Q2 | Result | Where it appears |
| --- | --- | --- | --- |
| Yes | Yes | Strong Fit | Default list |
| No | Yes | Adjacent | Expanded list |
| No | No | Excluded | Hidden |
| Yes | No | Needs review | Hidden until resolved |

Read the [exact prompt](tools/jev_v7.json), [decision table in Python](tools/v7.py) and [screening notes](SCREENING.md). Classification can be wrong. Confirm the responsibilities, location and availability on the employer's site.

## Architecture

```mermaid
flowchart TD
    A[Company catalog] --> C[Collect postings]
    B[Freehire discovery] --> D[Verify new employers]
    D --> C
    C --> E[US eligibility and engineering filters]
    E --> F{Cached V7 decision?}
    F -->|No| G[Jev answers Q1 and Q2]
    F -->|Yes| H[Reconcile job status]
    G --> H
    H --> I[dashboard-data branch]
    I --> J[Job board]
    J -->|Open a role| K[Worker fetches original JD]
```

1. **Discover.** [Daily collection](tools/daily.py) combines [seed companies](company-tracker/track_list.json), the [catalog](company-tracker/phase2.json) and verified additions. Freehire searches recent US postings for inference, GPU infrastructure, distributed training and vLLM. [Enrollment](tools/enrollment.py) checks candidates before adding employers to ongoing tracking.
2. **Collect and shortlist.** [Collection](tools/phase2.py) follows the [company source map](company-tracker/sources.csv) for fixed employers and the verified registry for new employers. The platform identifies the hiring destination. The connector selects the supported collector, with Freehire as a fallback. The daily run summary shows the actual source and coverage for each employer. [Screening](tools/screening.py) retains engineering departments or technical titles. Large employers also get a targeted route using title and description signals such as CUDA kernels or model parallelism.
3. **Classify and cache.** The request contains company, company type, title, department and cleaned JD. Identical requests reuse the [cached result](tools/model_cache.py). Changing the prompt or job content changes the cache key. The production path uses Jev alone. Luna files document earlier experiments.
4. **Publish.** [Feed reconciliation](tools/feed.py) tracks first discovery, changes and availability. The [dashboard](dashboard/) shows confirmed openings and groups duplicate locations. The [Worker](dashboard/worker.mjs) retrieves the original description on demand. A partial source or an interrupted refresh can leave gaps.
5. **Refresh.** [GitHub Actions](.github/workflows/dashboard.yml) schedules a daily run at 12:17 UTC. The normal budget is 500 new requests per run. The optional manual backfill allows up to 10,000. [Run history](https://github.com/incandescentxxc/ai-infra-job-search/blob/dashboard-data/RUNS.md) records coverage, pending work and estimated costs.

## Run locally

To explore the UI with the public job feed, use Python 3 from the repository root. No API key, build or package install is required.

```sh
git clone https://github.com/incandescentxxc/ai-infra-job-search.git
cd ai-infra-job-search
python3 -m http.server 8000 --bind 127.0.0.1 --directory dashboard
```

Open [localhost:8000](http://127.0.0.1:8000). This static preview needs internet access for the public feed. It supports search and filters. The original JD endpoint requires the deployed Worker. Use the [live board](https://aiinfrajobs.work/) to test it.

Run the tests on macOS or Linux with Python 3.11+ and Node.js 20+.

```sh
python3 -B -m unittest discover -s tests
node --test tests/*.test.cjs
```

Running your own pipeline is optional. It uses a separate data branch, a private review setup and a billable Typesafe API key. Read [architecture notes](ARCHITECTURE.md) and [security guidance](SECURITY.md) before enabling any scheduled jobs in a fork.

## How to contribute

- **Found a missing company?** Share its careers page and one relevant US posting.
- **Found a bad match?** Include the public job URL, expected classification and the responsibility that led you there.
- **Have a code change?** Start with the [contributor guide](CONTRIBUTING.md) and send a focused PR with a test or screenshot.

[Open an issue](https://github.com/incandescentxxc/ai-infra-job-search/issues/new/choose) for public feedback. Keep personal information and security reports out of public issues.

**Enjoying AI Infra Scout? Give us a ⭐ on GitHub!**

## License and credits

Project code is available under the [MIT License](LICENSE). Keep the copyright and permission notices when redistributing it.

The dashboard’s visual design draws inspiration from [Posttrain](https://posttrain.com/), especially its pixel-art sky. AI Infra Scout takes that idea into orbit with a ringed planet and a satellite.

Adapted from [Mads Lorentzen's ai-job-search](https://github.com/MadsLorentzen/ai-job-search). See [third-party notices](THIRD_PARTY_NOTICES.md). Company logos and employer postings belong to their respective owners.
