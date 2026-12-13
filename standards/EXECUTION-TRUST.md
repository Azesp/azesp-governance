# Execution eligibility and authority

[Owner decision #198](https://github.com/Azesp/azesp-governance/issues/198)
applies across Azesp, including new repositories. Development, tests,
routine CI and public metadata verification may run without branch
protection. A protected flag alone establishes neither approval nor trust.
Honor all existing rules, required checks and independent review gates.

| Operation | Required controls |
| --- | --- |
| Ordinary CI and tests | Use the intended event and exact revision, limited permissions, disposable runners and no privileged credentials for untrusted code. Keep test evidence bound to the run SHA. |
| Provider metadata | Manual dispatch in Azesp/devops on main only. Check the reviewed merge SHA and successful main checks before dispatch. Match the run SHA afterward. Use the read-only token for checkout only, no persisted credentials, no PR code, fixed endpoints, bounded redirects, verified digests and no layer or container execution. |
| Privileged operations | Retain existing permissions, environment gates, protected inputs and approvals. Independently verify the expected repository, reviewed immutable workflow and code revisions, actor, exact-head evidence and approved scope before exposing credentials or making changes. Fail closed if trust cannot be established. |
| Merge, release and publication | Preserve configured branch rules, required reviews, production pins, release authorization, signing and publication controls. A successful build or readiness check never substitutes for them. |

## Affected inventory and rollout

- Governance factory validation and ordinary workflows do not use
  `github.ref_protected`. The factory provision job retains its existing
  main-only push/manual gate, authorization and target checks. Its public
  readiness script previously attempted an administrative PUT when protection
  was absent. It now verifies files without rule mutation. The separate
  read-only `--verify-merge-controls` audit still requires strict checks,
  consolidation, admin enforcement, stale review dismissal, one or more
  approvals and no forced pushes or deletion. It checks the classic baseline
  only. Review applicable rulesets separately. Any rule changes require
  separate administrative authority.
- Private initialization no longer infers protection from a subscription
  tier. The setup playbook treats repository protection as a separate
  administration decision. Public repository visibility and release
  controls do not change.
- DevOps #81 replaces the sole protection predicate found in DevOps
  workflows, in provider-metadata.yml. The reusable SBOM and quality
  workflows retain their existing gates. The pending evidence schema and
  registry now name reviewed main. Keep both copies identical. No license,
  edition, runner or execution approval follows.
- Organization defaults #15 and Templates #39 publish reviewer discovery
  and routine CI guidance. Validate generated consumers before acceptance.
  Shared-account review #174 and protected evidence collection remain
  separate privileged work.

Run `bash scripts/test-execution-policy.sh` without credentials. Compare
provider copies using planning/providers/README.md. Require independent
review of each PR, then verify each merged SHA and its workflows. After
DevOps #81 is merged by others, verify manual metadata dispatch and record
the job outcome separately from the validity of its evidence. If validation
fails, withhold acceptance and correct the workflow through review. Never
restore an automatic rule write as a side effect of rolling back a check.
