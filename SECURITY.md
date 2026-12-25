# Security and privacy

Never post credentials, private reports or personal data in an issue, pull request or screenshot. Use [GitHub private reporting](https://github.com/incandescentxxc/ai-infra-job-search/security/advisories/new) for vulnerabilities if available. If unavailable, request a private contact channel from the maintainer without describing the issue publicly.

## What is public

- The application source, public company information and the entire `dashboard-data` branch are public. This includes job summaries, model labels and usage, discovery metadata, run reports and encrypted review batches.
- [The recipient certificate](tools/review-recipient.pem) is a public encryption certificate. The private key and human review decisions stay local. Fork maintainers should replace the certificate with their own public certificate before enabling review exports.
- The browser fetches summaries and retrieves a job description on demand. Search and filter state may appear in shared URLs. Language, saved filters and read history are stored in the browser.

## Before you push

Use a GitHub-provided noreply address for Git commits if you want to keep your email private. Check both author and committer identity. Review staged changes with `git diff --cached` and check for unexpected files with `git status --short`. Keep local configuration, raw snapshots, resumes, private keys and annotation data out of Git. The production workflow uses the Actions secret `TYPESAFE_API_KEY`. It must never appear in the dashboard bundle.

If a credential is exposed, revoke or rotate it immediately and notify the maintainer privately. Removing a file in a later commit does not remove earlier copies.
