---
name: docker-publishing
description: Apply Azesp Docker publishing standards.
---
# Docker publishing
Read standards/ENGINEERING.md and NAMING-CONVENTIONS.md.
Use ghcr.io/azesp/<repository> with private visibility. Multi-stage builds, pinned base images, non-root runtime where compatible, minimal runtime contents, no build secrets in layers. Support AMD64/ARM64 where tested; publish version tags and digest, SBOM and scan results. Smoke-test actual image including CLI exit codes and configuration. Use scoped credentials; do not publish publicly or deploy production without approval.
Record commands, evidence, artifact versions and blockers in the PR.
