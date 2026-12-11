# Security scanner candidate review

Status: pending approval; acceptance-only use. Review date: 2026-12-11.

| Tool | Tested version | Upstream license evidence | Scope |
|---|---|---|---|
| Gitleaks CLI | 8.24.3 | [Exact tag license](https://github.com/gitleaks/gitleaks/blob/v8.24.3/LICENSE), verification pending | Standalone internal CI |
| Semgrep CE | 1.120.0 | [Exact tag license](https://github.com/semgrep/semgrep/blob/v1.120.0/LICENSE), upstream [LGPL 2.1](https://github.com/semgrep/semgrep/blob/develop/LICENSE) | Standalone internal CI, local Azesp rules only |

## Version review

[Semgrep releases](https://github.com/semgrep/semgrep/releases) show 1.189.0 released 2026-12-09. The tested 1.120.0 is not current; refresh and rerun acceptance. [Gitleaks upstream](https://github.com/gitleaks/gitleaks) states future releases are security patches only; check [releases](https://github.com/gitleaks/gitleaks/releases) and maintenance suitability before approval.

## Boundaries

No paid service, Pro engine, remote registry rules, scanner redistribution or product dependency exception. Review exact-tag licenses, image component inventory and vulnerability evidence, local rule provenance, immutable digests and version-specific acceptance. See [Semgrep licensing](https://semgrep.dev/docs/licensing/). No global license allowlist changes.

## Existing evidence

[DevOps fixture acceptance](https://github.com/Azesp/devops/pull/51), [adapter hardening](https://github.com/Azesp/devops/pull/53), [cross-repository acceptance](https://github.com/Azesp/factory-sandbox/actions/runs/48689230350). These establish behavior of older candidates only. Record owner, reviewer, approval and next review date after outstanding checks; do not infer approval from this document.
