# Azesp agent instructions
Read [context](CONTEXT.md), [status](STATUS.md), [handover](HANDOVER.md), [engineering standards](standards/ENGINEERING.md), [naming](standards/NAMING-CONVENTIONS.md) and applicable skills before work. GitHub is the canonical record; conversation memory is not authoritative.
Inspect actual source before making claims. Legacy azasp repositories are read-only references; new development belongs to Azesp. Never use exposed legacy credentials. No secrets in commits or logs. Preserve unrelated changes. Record assumptions, blockers and decisions; do not claim tests ran unless evidence exists. Use feature branches and PRs; routine greenfield merges are pre-authorized. GitHub Issues are the sole engineering tracker; Kiro and other agents use them directly. Update status, handover, relevant docs and tests in each PR. Escalate scope or architecture changes for approval.

## Standing merge authorization (2026-12-09)
Routine greenfield PRs in Azesp may be merged without per-PR approval after applicable checks and review. Respect branch protection; never bypass failed or pending required checks. Report consolidated milestones. Obtain approval for destructive operations, public releases, production deployments, paid infrastructure and major departures from agreed architecture. Legacy repositories remain read-only.

## Branch isolation
One logical change = one dedicated branch from current main = one focused PR. Independent tasks may run in parallel; dependent tasks merge in order. No direct development commits to main. Use feature/, fix/, docs/, chore/, ci/, refactor/ or test/ prefixes. Review scoped diffs and required checks before merging.

## Issue-first workflow
Before any logical engineering change, search for an existing GitHub issue in the owning repository; create one if absent, with scope, acceptance criteria, validation and dependencies. Use branches such as feature/123-description and link the issue in the PR using Closes #123 when the PR fully resolves it, or Refs #123 for partial work. Use owner/repo#123 for cross-repository references. Verify closure after validated merge. Existing open PRs may be linked retrospectively. GitHub Issues replace Jira; no Jira dependency or ticket IDs. No legacy writes.

## Automatic merge
Enable native GitHub auto-merge (squash) on reviewed, routine, non-draft PRs after issue linkage and scope validation. Require applicable CI checks through branch protection; never bypass checks or required reviews. If native auto-merge is unavailable, agents may merge after independently verifying all applicable checks passed. No automatic merge for unapproved major architecture, destructive changes, public releases, paid infrastructure or production deployments.
