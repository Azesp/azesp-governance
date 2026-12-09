---
name: ci-cd
description: Apply Azesp CI/CD standards.
---
# CI/CD
Read standards/ENGINEERING.md and NAMING-CONVENTIONS.md.
Use reusable GitHub Actions workflows with least-privilege permissions and pinned third-party action commit SHAs. Restore, build, test, scan and pack; run affected integration suites on PRs using disposable infrastructure. Separate publishing from PR validation, require successful checks, use immutable versioned artifacts and provenance where supported. Set timeouts, concurrency cancellation and retention. Never expose secrets to untrusted PRs or bypass failed checks. Report evidence and cleanup.
Record commands, evidence, artifact versions and blockers in the PR.
