---
inclusion: always
---

# Dependency freshness and reproducibility

- At initial adoption, verify the latest stable release from authoritative package metadata and select the latest compatible stable version. Record compatibility, security and license evidence; document exceptions with owner and review date.
- Pin exact package versions, centralize NuGet versions in Directory.Packages.props, and pin CI actions and container images to reviewed immutable revisions.
- Configure weekly dependency update pull requests where supported. Require restore, build, tests, security, license and applicable quality gates before merge. Never bypass unknown license metadata or automatically merge unvalidated updates.
- Review deprecated and unsupported dependencies and track remediation with linked issues.
- Apply to new repositories, templates, reusable workflows and existing repositories through reviewed migration PRs.
