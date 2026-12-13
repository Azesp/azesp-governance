# Repository provisioning design
Status: proposed; no repositories provisioned by this change.
The connector cannot create repositories. Default workflow GITHUB_TOKEN is repository-scoped and is not sufficient for organization repository creation. Use a dedicated organization-owned GitHub App with the minimum permissions required by the repository creation endpoint and organization policy. Confirm installation scope and credential handling with owner before implementation. Store private key only in protected Actions secrets; mint short-lived installation tokens. Do not use legacy PATs.
## Factory contract
Input: reviewed catalogue entry, repository slug, description, template, owner and visibility (private only). Dry-run validates naming, existing repositories, dependency order and approved architecture. Explicit execution provisions only requested entries, is idempotent, refuses incompatible existing repositories and records repository ID and URL. Never delete or rename existing repositories. Initialize README, AGENTS, security, status, handover, appropriate CI and canonical governance links. Verify permissions and private visibility after creation. Branch protection/rulesets depend on plan and permissions; report unsupported controls.
## Validation
Mock API calls for unit tests, test dry-run without credentials, then provision one approved pilot repository with owner-configured authorization. No mass provisioning before architecture approval. Record audit results and failure recovery. No secrets in logs.

## Separate readiness checks

Follow [execution trust](../standards/EXECUTION-TRUST.md). Public readiness
checks files only. Run `bash scripts/verify-public-readiness.sh NAME --verify-merge-controls`
for the separate read-only classic protection audit. Never change rules as
a side effect of validating CI eligibility.
