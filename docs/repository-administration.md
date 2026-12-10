# Repository visibility administration

Use the [Governance Actions page](https://github.com/Azesp/azesp-governance/actions) to manage existing Azesp repositories without local software.

## One-time setup

1. Merge the governance PR and ensure the workflow is present on main.
2. In GitHub, open Settings > Developer settings > Personal access tokens > Fine-grained tokens. Create a token with resource owner Azesp, access to all intended repositories, and repository Administration read/write permission. Obtain organization approval if required. Use an expiry and rotate it.
3. In [Governance environments](https://github.com/Azesp/azesp-governance/settings/environments), create repository-administration. Restrict deployment to main and configure required reviewers where supported.
4. Add an environment secret named AZESP_REPOSITORY_ADMIN_TOKEN containing the token. Never commit or share the token. Verify the token covers the complete organization inventory; repositories outside its access may not be discovered.

## Run from GitHub

Open Actions > Manage organization repository visibility > Run workflow. Select main.

| Input | Values |
| --- | --- |
| action | Plan (read-only preview), Apply (changes visibility) |
| visibility | Configured (JSON default), public, private |
| confirmation | For Apply, type APPLY Azesp |

First run Plan and inspect the job log. Review all intended repositories for confidential source, history, artifacts, licensing and publication restrictions. Then run Apply with the same visibility and confirmation. Inspect the final job log and download the visibility-audit artifact. Run Plan again to verify remaining drift.

To make all eligible repositories public, choose public. To make them private later, choose private. Exclusions and per-repository overrides still take precedence. The manual selection does not modify the default for future repositories; change config/repository-policy.json via a PR for that.

## Configuration and local alternative

The authoritative configuration is config/repository-policy.json. Set repository.visibility.default to public or private, apply_to_existing to true to permit reconciliation, and maintain exclusions (repository names) and overrides (name-to-visibility map).

With PowerShell 7 and an authenticated GitHub CLI, from the repository root:

```powershell
./scripts/Manage-Repositories.ps1 -Action Plan -TargetVisibility public
./scripts/Manage-Repositories.ps1 -Action Apply -TargetVisibility public
```

## Safety and troubleshooting

- Public release cannot retract existing copies. Private conversion can affect Actions quotas, forks and branch protection.
- A 403 may indicate insufficient token permissions, pending organization approval or organization policy restrictions.
- Archived repositories, forks and repositories without admin access require manual review.
- Apply is sequential, not atomic. On failure, inspect the audit artifact (retained 14 days), re-plan and review before retrying.
- The workflow is manual only and runs on main. Never schedule automatic visibility changes.
- The workflow and script require execution acceptance before production use.
