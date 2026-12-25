# Contributing to AI Infra Scout

A public job link and a few lines of reasoning are enough to get started. [Open an issue](https://github.com/incandescentxxc/ai-infra-job-search/issues/new/choose) or submit a pull request.

## Pick a change

| Area | Start here | What to verify |
| --- | --- | --- |
| Missing employer | Official careers page and a US opening | Check for aliases and duplicate boards |
| Bad match | [Decision examples](README.md#what-counts-as-ai-infrastructure) and [V7 prompt](tools/jev_v7.json) | Give the expected category and concrete team responsibility |
| Collection or enrollment | [Source adapters](tools/phase2.py) and [enrollment](tools/enrollment.py) | Use a small synthetic fixture, including a missing-field case |
| UI | [Markup](dashboard/index.html), [translations](dashboard/app.js) and [styles](dashboard/styles.css) | Check phone and desktop widths in both languages |

## Send a pull request

1. Fork the repository. Create a branch from the latest main with `git switch -c fix/short-description`.
2. Follow the [local preview steps](README.md#run-locally). No model credentials are needed for the preview or tests. Disable scheduled workflows in your fork unless you intend to run a separate pipeline.
3. Keep one purpose per PR. For logic changes add a small regression test. For classification changes show an example that should change and a nearby example that should keep its label.
4. Run `python3 -B -m unittest discover -s tests` and `node --test tests/*.test.cjs`. Describe any checks you could not run.
5. Inspect `git diff --cached` before committing. Push to your fork and open a PR against main with the problem, changes, checks and any UI screenshots.

The dashboard-data branch is automatically generated. Change source or tests on main through a PR. Keep raw scraped descriptions, model outputs, private evaluation data, credentials and personal details out of commits. See [Security and privacy](SECURITY.md).
