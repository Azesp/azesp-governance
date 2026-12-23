# Project skills
Start with [root skill](../SKILL.md). Record approved procedures and verified evidence here.

Governance is the shared skills registry for Kiro, Codex, ChatGPT and OpenCode. See [shared knowledge](shared-knowledge/SKILL.md). Each reusable skill uses a directory with SKILL.md; include triggers, prerequisites, steps, verification, failure modes and provenance. Submit changes through issue-linked reviewed PRs. Agent adapters reference canonical skills rather than duplicating them.

## Mandatory task-based skill selection (#225)
At startup, resume, task change and before review, read the current central skills index at the fetched governance revision. Select applicable skills by task and changed files, read their complete SKILL.md before work, and record path, governance SHA, applicability and verification plan in the task checkpoint. Always apply repository-hygiene and filesystem-operations for local edits, github-operations and pr-review for PR work; apply dotnet-build-test for .NET, react-build-test for React, http-testing for HTTP, ci-failure-diagnosis for CI failures. Include existing domain skills as applicable. Reconcile conflicts with approved standards; missing or unvalidated guidance cannot grant authority. Candidate skills require independent acceptance before mandatory adoption. Before handback record actual commands, results and evidence links for each applicable skill; mark unverified checks pending, not passed. Re-evaluate after scope or head changes. Contribute reusable discoveries through reviewed governance PRs, not divergent local copies. This is a procedural requirement, not proof of automatic IDE loading or CI enforcement.

Canonical candidates: [dotnet-build-test](dotnet-build-test/SKILL.md), [react-build-test](react-build-test/SKILL.md), [filesystem-operations](filesystem-operations/SKILL.md), [github-operations](github-operations/SKILL.md), [http-testing](http-testing/SKILL.md), [repository-hygiene](repository-hygiene/SKILL.md), [pr-review](pr-review/SKILL.md), [ci-failure-diagnosis](ci-failure-diagnosis/SKILL.md).

For shared evidence changes use [engineering reporting](engineering-reporting/SKILL.md).
