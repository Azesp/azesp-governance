---
name: pr-review
description: Apply Azesp pr review practices.
---
# pr review

Trigger: authoring or independently reviewing a PR. Read canonical PR template, engineering standards and reviewer finding format; these take precedence. Refresh exact head/base, issue scope, owner decisions, prior findings and adopted dependencies. Inspect full diff and relevant contracts; verify actual CI runs and artifacts at head, not stale comments. Findings must include stable ID, severity, file/line or evidence, impact, explicit intended behavior, actionable correction, named positive/negative verification and blocking status. Separate confirmed defects from hypotheses and disclose unexecuted checks. Authors map each finding to fix SHA, tests and evidence; unresolved items remain open. Verify security, licensing, architecture, rollback, documentation and genuine metrics. Never self-approve, merge without authority or mark reviewer fields on behalf of another agent. Preserve managed comments. Re-review changed heads; record decision and limitations.

## Provenance and validation
Governance #225; lessons from TestOps #13. Candidate guidance pending independent review and executable Sandbox validation. Existing approved standards and pins take precedence.
