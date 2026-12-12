# Independent Review pilot runbook

Scope: Azesp/factory-sandbox only. Owner screenshots show no classic protection or repository rulesets. Inherited rules remain unverified; connector protection inspection returned 403.

## Trusted execution
Run the collector and preflight from an independently reviewed protected revision, with read-only credentials. Never execute PR-controlled scripts with status-write credentials. Trusted policy must identify exact required check names and app IDs; contributor attestation must bind the exact PR, head, base and commit inventory. Shared-account attribution is declarative, not cryptographic. Do not accept PR-supplied policy files.

## Enforcement acceptance
Before publishing a successful mandatory status, demonstrate that missing, malformed, edited, deleted, conflicting and stale review evidence fails closed. Test base changes, check reruns, API errors, pagination, concurrent events and review changes between evaluation and merge. An asynchronous comment-triggered status alone cannot guarantee atomic invalidation. If this residual race cannot be eliminated, retain native approval requirements in production and obtain explicit owner acceptance of any alternative.

Use a dedicated sandbox ruleset only after the status source is verified. Require PRs, strict up-to-date checks, no force pushes or deletion, and no bypass. Never reduce production native approvals based solely on offline tests.

## Handoff
Independent reviewer must inspect exact head and current base, CI logs and trust boundary. Record findings and acceptance in the established review format. No self merge. Pilot preflight is not merge authorization.
