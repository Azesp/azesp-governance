# Pilot inputs

Use only a disposable sandbox PR. Run from independently accepted governance code, not the PR checkout.

Policy JSON shape: repository (Azesp/factory-sandbox), requiredChecks (array of name and numeric appId). Obtain names and IDs from actual pilot check runs and verify workflow provenance independently. An app ID alone does not identify a particular workflow. Do not use guessed IDs.

Attestation JSON shape: pr, headSha, baseSha, attestedBy (azasp), contributors, commitShas. Obtain from the owner or an independently authorized trusted ledger, never from the reviewed PR itself. Shared login does not authenticate individual agents.

Run: python3 scripts/run-review-gate.py PR_NUMBER TRUSTED_POLICY TRUSTED_ATTESTATION with a read-only GH_TOKEN supplied by the execution environment. Never paste tokens into PRs or logs.

Expected output is preflight acceptance or rejection only. Do not publish Independent Review success or modify rulesets on this basis. Multiple check attempts currently reject conservatively; native reviews and multiple evidence records also reject. A separate pilot status publisher must not use the production context until enforcement acceptance is complete.

## Workflow provenance candidate

Sandbox #40 has duplicate check names across workflows. Do not select checks by name alone. The offline provenance candidate requires trusted repository, workflow ID, path, event, job name and app ID, and correlates exact head, run attempt, job ID and URLs. Live API schema, workflow file revision, reusable workflow pins and completeness of the required policy must be verified before integrating acceptance. No inferred policy or production success status is authorized.

After independent acceptance of #177, dispatch Review provenance observation on main. It uses fixed historical sandbox #40 run 49004958139 and job 150730245716, read-only API access, and exact merged validator revision. A pass proves identity correlation only; a failure must be investigated without relaxing checks. Referenced workflow trust and current required policy remain separate.

## Trusted policy boundary

The required workflow candidate takes a nonempty independently authorized policy list with workflowId, path, repository, event, jobName, appId and exact referencedWorkflows. Duplicate policy entries or multiple matching executions reject. Identically named jobs in other workflows cannot satisfy a policy. The evidence list must be complete and collected by trusted code; caller workflow revision and required policy completeness are still unresolved. Contributor attestations must remain exact-head/base owner declarations from a trusted source, not inferred from shared-login commits. This candidate does not replace the existing preflight or authorize status success.

## Protected input activation

Store authorized policy and exact-head/base contributor attestations in governance main through independently reviewed PRs, never in the evaluated PR. No active policy is supplied until each required workflow and caller revision is independently accepted. The owner must explicitly accept the complete required inventory and residual shared-account identity limitation. Missing policy or attestation must reject. The Review provenance collection workflow exercises the entire historical sandbox inventory without publishing any status. After merge, dispatch on main with no inputs. Positive live acceptance requires a separate non-draft fixture, independent review and accepted policy; historical draft #40 must never authorize merge. Comment edits/deletions and concurrent changes after status publication remain a blocker to production enforcement.

After independent acceptance of #179, run Review protected input observation on governance main. It must reject specifically with Inactive policy; API errors do not count as success. No status is published. Activation requires separately accepted policy and exact-head/base attestation, with caller workflow revision trust and complete inventory established first.
