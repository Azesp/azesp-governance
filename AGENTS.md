# Azesp agent instructions
Start with the [project skill](SKILL.md). Maintain repository-local purpose, end goal, verified achievements, decisions and actionable handover; see #90.
Read [context](CONTEXT.md), [status](STATUS.md), [handover](HANDOVER.md), [engineering standards](standards/ENGINEERING.md), [naming](standards/NAMING-CONVENTIONS.md) and applicable skills before work. GitHub is the canonical record; conversation memory is not authoritative.
Inspect actual source before making claims. Legacy azasp repositories are read-only references; new development belongs to Azesp. Never use exposed legacy credentials. No secrets in commits or logs. Preserve unrelated changes. Record assumptions, blockers and decisions; do not claim tests ran unless evidence exists. Use feature branches and PRs; routine greenfield merges are pre-authorized. GitHub Issues are the sole engineering tracker; Kiro and other agents use them directly. Update status, handover, relevant docs and tests in each PR. Escalate scope or architecture changes for approval.

## Standing merge authorization (2026-12-09)
Routine greenfield PRs in Azesp may be merged without per-PR approval after applicable checks and review. Respect branch protection; never bypass failed or pending required checks. Report consolidated milestones. Obtain approval for destructive operations, public releases, production deployments, paid infrastructure and major departures from agreed architecture. Legacy repositories remain read-only.

## Branch isolation
One logical change = one dedicated branch from current main = one focused PR. Independent tasks may run in parallel; dependent tasks merge in order. No direct development commits to main. Use feature/, fix/, docs/, chore/, ci/, refactor/ or test/ prefixes. Review scoped diffs and required checks before merging.

## Issue-first workflow
Before any logical engineering change, search for an existing GitHub issue in the owning repository; create one if absent, with scope, acceptance criteria, validation and dependencies. Use branches such as feature/123-description and link the issue in the PR using Closes #123 when the PR fully resolves it, or Refs #123 for partial work. Use owner/repo#123 for cross-repository references. Verify closure after validated merge. Existing open PRs may be linked retrospectively. GitHub Issues replace Jira; no Jira dependency or ticket IDs. No legacy writes.

## Validated agent-managed merge
Native auto-merge is not required for current private repositories. Agents independently verify applicable CI success, issue linkage, scope and mergeability before squash merging routine approved PRs. Never bypass checks or required reviews. No unapproved high-impact changes.

Read standards/CODING-STANDARDS.md for canonical coding conventions and legacy comparison.

## Mandatory version preflight
Before selecting or changing any tool or dependency version, read and apply [version suitability](standards/version-suitability.md). Record official evidence before implementation; block adoption when suitability is unknown. Applies to all agents and automation.

## Standing owner authorization — DbOps and TestOps
Owner explicitly approved public `Azesp/dbops` and `Azesp/testops` provisioning through the governance repository factory, in parallel with foundation acceptance. No further confirmation is required for routine factory changes, validated PR merges or creation of these two repositories. Track #63; extend manifest with explicit visibility, preserve existing private repositories, fail closed on visibility mismatch, and review public-safe initial content. Use factory rather than asking owner to create repositories manually. Verify actual creation, visibility and initial content. Product implementation remains gated by mandatory foundation and applicable architecture acceptance. No legacy writes, secrets or unapproved releases.

## Mandatory PR description compliance
Before creating or updating any PR, fetch the canonical Azesp/.github `.github/pull_request_template.md` (or repository-specific template where applicable). Populate every section, including issue linkage, objective, scope, acceptance evidence, validation, security, compatibility, risks, rollback and checklist. API creation does not auto-populate templates. Keep unchecked items unchecked until verified; update the body with exact-head evidence before merge. Never merge a noncompliant description. Preserve CI-owned quality reporting; never fabricate metrics. Applies to all agents, scheduled automation and manual sessions. Repair open noncompliant PRs before merge.

## Single-owner agent-assisted review (owner approved 2026-12-11)
For routine Azesp changes, native approval from a second GitHub identity is not an organizational prerequisite unless branch protection actually requires it. Preserve all required GitHub protections; never bypass them. Development, technical review and merge verification are distinct stages. Use a separate execution context for technical review where available; if unavailable, explicitly label author-side review and do not represent it as independent. A review comment must record reviewer role/context, exact head SHA, scope, acceptance criteria, security/licensing/compatibility, tests and negative cases, findings and disposition. Unresolved blocking findings or missing required CI prevent merge. New commits invalidate review evidence. The merge stage verifies current SHA, review evidence, issue linkage, required checks and mergeability. Do not fabricate a native APPROVE event or independent identity. Existing PRs may use this model after actual review. Major architecture, production, release and destructive-action approval boundaries remain unchanged.

## Owner visibility policy (2026-12-11)
New Azesp repositories are public by default, including CodeGen and Forge. Convert to private later only on explicit owner approval after validating cross-repository access and CI. This supersedes earlier private-default wording. Preserve existing visibility; never publish secrets or internal-only material. Explicit public visibility in factory manifests is mandatory for new repositories.
