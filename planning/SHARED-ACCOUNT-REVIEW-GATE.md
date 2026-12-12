# Shared-account review gate (#174)

Owner approved replacing native approval requirements with mandatory independent technical review, subject to successful sandbox validation. Supersedes #172. Existing merger authority remains unchanged.

## Trust boundary
All agents use azasp. Agent attribution is a declaration, not authenticated identity. Never claim cryptographic independence. A malicious shared-account actor can forge declarations; owner accepts technical review model, not unrestricted bypass. Reviewers must not materially contribute to the reviewed PR. Require explicit contributor attribution and review context.

## Gate contract
Use trusted protected-base workflow and validator, never execute PR-controlled code with write credentials. Read live PR, comments, reviews, commits and required CI from GitHub. Bind evidence to repository, PR number, head and base. Use #171 structural validator with require_accepted=True. Require owner-authorized comment principal, explicit reviewer/contributor declarations, complete checklist, actionable findings and actual CI evidence. Reject missing, malformed, conflicting or stale evidence. Do not silently ignore negative reviews; require explicit resolution and fresh independent acceptance. Treat comment edits/deletions as invalidation events. Fail closed on API errors, pagination failures and unknown states. Never treat a comment alone as approval.

## Sandbox acceptance
Test missing review, valid review, contributor overlap, malformed evidence, unresolved findings, stale head/base, wrong PR, failed CI, edited/deleted comments, conflicting reviews, API failure and concurrent updates. Verify check source binding and strict up-to-date branch requirements. Assess residual race between evidence mutation and merge; if required check cannot reliably invalidate, retain native protection until owner approves a documented alternative. Test actual GitHub enforcement, not just Python fixtures.

## Rollout
First merge independently reviewed validator prerequisite #171. Pilot only factory-sandbox. Configure mandatory check before reducing native approval count. Preserve other checks, no bypass, and existing merger authority. Record exact settings and rollback; restore native approvals if gate fails. Adopt centrally through factory/templates only after sandbox acceptance. Connector lacks protection mutation; owner may need direct settings links. No production changes authorized before pilot acceptance.

## Parallel agent participation
ChatGPT, Codex, Kiro and GitHub Copilot may implement independent eligible tasks concurrently under existing owner-approved work partitioning and claim rules. Assign distinct issue/repository or explicitly non-overlapping paths; never assume claim exclusivity. Continue other eligible work while PRs await review. Copilot may independently review PRs it did not materially contribute to; automated suggestions alone are not acceptance. Record actual agent, execution context, contributor attribution and exact head/base. Copilot's actual GitHub principal and review capabilities must be verified in sandbox; do not automatically trust bot comments or broaden the shared-account allowlist. Existing merge authority remains unchanged; Copilot has no merge or native approval authorization. Do not assign tasks automatically until entitlement, repository access and dispatch capability are verified. Apply the same requirements to future agents and repositories.
