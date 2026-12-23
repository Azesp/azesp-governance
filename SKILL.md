---
name: azesp-governance
description: Continue Azesp engineering using verified repository state, approved architecture and evidence-based handover.
---
# Azesp governance project skill
## Purpose
Enable any authorized agent to deliver maintainable .NET libraries and CLI products with reusable engineering gates, without relying on conversation history. Governance coordinates DevOps, templates, factory sandbox, Data Access, CodeGen, Forge, DbOps and TestOps.
## End goal
Enable reproducible, maintainable engineering without relying on conversation history.
## Capabilities
Coordinate approved architecture, repository provisioning, engineering standards and evidence-based acceptance.
## Boundaries
Follow approved scope, central single-writer coordination and authorization. No legacy writes, secrets, unapproved releases or destructive changes.
## Discovery
Read [AGENTS](AGENTS.md), [context](CONTEXT.md), [architecture](ARCHITECTURE.md), [decision record](DECISIONS.md), [status and verified achievements](STATUS.md), [handover and next work](HANDOVER.md), [roadmap](ROADMAP.md), [engineering standards](standards/ENGINEERING.md) and [version suitability](standards/version-suitability.md). Reconcile these with actual GitHub issues, PRs and exact-head CI before choosing work. Do not treat historical milestones as current evidence.
All human and automated reviewers must use the [mandatory finding format](planning/AGENT-REVIEW-PROTOCOL.md#actionable-findings) for every actionable finding in existing and newly onboarded repositories. Authors map each ID to fixes and evidence. Independent reviewers resolve or reopen each ID at the new head. Existing authority and merge gates remain unchanged.

## Continuation
On “Resume Azesp”, follow the [product-first roadmap](ROADMAP.md) across existing and newly onboarded repositories. Check actual consumers, requirements, source, open work, ownership and evidence first. Reuse working code. Choose the smallest tested product increment that advances the end-to-end path. Spend time on infrastructure only where it removes a concrete blocker or protects a required control. Follow [single active implementation PR](AGENTS.md#single-active-implementation-pr) across Azesp before roadmap selection.
Select an approved unblocked issue, inspect source and dependencies, use isolated branches and canonical PR template, validate positive and negative cases, review exact head, merge only when applicable gates pass and the writer is authorized (Codex never merges), update living knowledge. Legacy repositories are read-only. No secrets, unapproved releases, destructive changes or paid infrastructure.
## Current rollout
Track [repository-local project skills #90](https://github.com/Azesp/azesp-governance/issues/90). Each repository needs its own purpose, end goal, architecture, decisions, verified achievements, current blockers and executable next steps. Link canonical living documents rather than duplicating mutable status. Root skill discovery must be explicit in AGENTS.md; tool-specific adapters may point to the same source. Template and factory enforcement and cold-start tests remain outstanding.

On Resume run `python3 scripts/select-resume-tasks.py --live` following AGENTS.md live comment discovery and reconcile singleDelivery.priority with the verified #90 checkpoint before any implementation. Use the agent-specific branch prefix.

Kiro and OpenCode use `kiro/<local-issue-id>-<slug>` and `opencode/<local-issue-id>-<slug>` respectively. Apply the same live issue/comment discovery, independent continuation, existing branch reuse, writer coordination and validation rules. Agent prefixes do not authorize writes or merges; existing role-specific merge restrictions remain in force.

## Single-task execution
Follow the mandatory [single-task focus and incremental delivery](AGENTS.md#single-task-focus-and-incremental-delivery-owner-directive-2026-12-13) rule on every resume. Switch only after verified merge or a documented independent review, owner approval or external dependency blocker. Return to higher priority at a safe checkpoint.

See [first-party source in isolated test fixtures](standards/dependency-management.md#first-party-source-in-isolated-test-fixtures) before compiling source from another repository.
