# GitHub setup and automation playbook
Last reviewed: 2026-12-09. Private greenfield organization Azesp. Reuse this process for future projects; substitute organization and repository names. Never copy credentials.
## 1. Establish governance
Create a private governance repository. Define naming, catalogue, architecture boundaries, engineering/security standards, AGENTS.md, STATUS.md, HANDOVER.md, ROADMAP.md, portable skills and Kiro steering. Use one logical change per branch and PR; merge after applicable checks pass. Keep legacy repositories read-only. Major architecture changes, paid infrastructure, destructive operations and public releases require approval.
## 2. Configure a dedicated GitHub App
In organization Settings > Developer settings > GitHub Apps, create an organization-owned private app. Disable webhook if unused. Repository permissions: Administration read/write (creation), Contents read/write (initialization), Metadata read-only, Pull requests read/write (existing repository initialization). Install on approved repositories; automatic creation requires appropriate organization installation scope. Review least privilege. When changing permissions, save app settings AND approve the new permission request on the existing installation under organization Settings > GitHub Apps / Installed GitHub Apps. Saving alone is insufficient. Do not grant additional permissions speculatively.
Generate a private key and store it only in protected Actions secrets AZESP_APP_PRIVATE_KEY and AZESP_APP_ID. Never commit keys, print tokens or reuse legacy PATs. Revoke exposed credentials. No client secret is needed for installation authentication.
## 3. Repository factory
Canonical implementation: [.github/workflows/repository-factory.yml](../.github/workflows/repository-factory.yml), [manifest](../planning/provisioning.json), [initialization](../scripts/initialize-repository.sh).
Use RS256 JWT signed by app key, app ID issuer, clock skew allowance, short expiry, explicit Authorization: Bearer for app endpoints. Verify /app, resolve /orgs/{org}/installation, mint short-lived installation token, mask and revoke it after use. Default GITHUB_TOKEN is repository-scoped and cannot replace this organization provisioning credential.
PR validates manifest and regression tests without app secrets. Merge to main triggers provisioning; manual dispatch defaults to validation only. Create private repositories only, verify identity and visibility, avoid duplicates, never delete or rename. Existing repository initialization uses focused PRs and preserves existing files. Desired future improvement: generate brand-new repositories from approved templates with complete initial contents, no extra initialization PR; not implemented yet. Catalogue enforcement and comprehensive provisioning tests remain pending.
## 4. Troubleshooting
- HTTP 401 JWT decode: check app ID, RS256 signature, base64url encoding, time claims and explicit Bearer header. Fixed in PR 16.
- HTTP 404 during installation discovery: confirm app installed on correct organization and endpoint; historical exact failing endpoint not established. Manual pilot succeeded after installation.
- Workflow green but no initialization: independently inspect repository contents and PRs. PR 19 incorrectly treated failed/empty CLI lookup as existing PR; PR 20 uses explicit REST JSON and fail-closed checks with mock regression tests.
- HTTP 403 Resource not accessible by integration: inspect failing API operation and app installation permissions. Pull requests read/write is the likely missing permission for PR lookup/creation. Approve updated installation permissions separately from saving app settings. Retry failed jobs; no key rotation needed for a permission change. Attempts 1 and 2 failed; attempt 3 succeeded after owner approved installation permissions.
- Never treat workflow success alone as proof: verify repo private/default branch, actual files, PR URLs and job logs. Never bypass failed checks. Incomplete initialization branches require inspection before retry.
## 5. Verified milestones and evidence
- PRs 1–3: naming, governance, standing merge authorization; PR 4 closed unmerged; PR 5 branch isolation.
- PRs 6–13: database/API/code generation standards and integration, ephemeral infrastructure, NuGet, Docker, CI/CD skills.
- PR 14 provisioning design; PRs 15–16 manual pilot/authentication. [Manual pilot success](https://github.com/Azesp/azesp-governance/actions/runs/48350783739): devops private main.
- PR 17 automatic manifest provisioning; [successful push](https://github.com/Azesp/azesp-governance/actions/runs/48351905491).
- PR 18 templates pilot; [successful push](https://github.com/Azesp/azesp-governance/actions/runs/48353313802): templates private main.
- PR 19 initialization; [false-positive success](https://github.com/Azesp/azesp-governance/actions/runs/48354119115), both repos README only at inspection.
- PR 20 detection fix; [passing CI](https://github.com/Azesp/azesp-governance/actions/runs/48354785661), [live initialization retries](https://github.com/Azesp/azesp-governance/actions/runs/48354980411).
## 6. Future project checklist
- [ ] Private organization/repositories, canonical governance and catalogue.
- [ ] Dedicated app installed and permissions approved, secrets configured securely.
- [ ] Validate manifest, test authentication and one pilot, verify private repo.
- [ ] Test automatic creation and initialization, rerun idempotently, test failure paths.
- [ ] Establish template variants, CI and private package access. Audit configured branch rules separately under [execution trust](../standards/EXECUTION-TRUST.md).
- [ ] Record evidence, update status/handover, document outstanding issues.
Keep this playbook current when setup, permissions, workflow behavior or troubleshooting changes. Kiro owns Jira; do not invent ticket IDs.

## 7. Owner actions versus automated actions
### Owner / user: initial setup (manual)
- Create or approve the organization and governance repository; authorize the connector for the correct organization.
- Create the dedicated private GitHub App in organization developer settings; disable unused webhooks.
- Set Administration and Contents read/write, Metadata read-only, Pull requests read/write.
- Install the app with the approved repository scope; generate its private key and securely configure Actions secrets AZESP_APP_ID and AZESP_APP_PRIVATE_KEY. Never paste keys into chat or commit them.
- When app permissions change, save settings AND approve the installation's pending permission request. Verify the installation scope.
- Approve major architecture, paid resources, public releases, destructive changes and production deployments; revoke exposed legacy credentials.
### Agent / automation
- Maintain manifests, templates, workflows, tests, documentation and focused PRs; merge routine changes after applicable validation.
- Mint and revoke short-lived installation tokens, create approved private repositories, verify actual results, retry failed jobs when safe, report blockers with evidence.
- Do not ask the owner to merge routine PRs, manually create approved repositories or trigger routine workflows when connector capabilities permit.
### Current project evidence
Attempt 3 of run 48354980411 succeeded after the owner approved updated installation permissions. Initialization PRs were independently verified at https://github.com/Azesp/devops/pull/1 and https://github.com/Azesp/templates/pull/1. No further owner action is required for these routine PRs. Their merge and final file verification are separate checks.
