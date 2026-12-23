# Engineering quality reporting

Mandatory delivery standard on approval. Roll out enforcement only after Factory Sandbox acceptance.

All new repositories must adopt centrally maintained, reviewed and SHA-pinned reusable workflows from Azesp/devops. Do not copy scanner implementations into product repositories.

## Required evidence

- .NET unit and integration test results: TRX, HTML and JSON summary.
- Coverage: Cobertura and configured coverage gate.
- Code quality: analyzer SARIF and formatting evidence.
- Security: dependency, secret and static analysis evidence.
- Supply chain: CycloneDX, SPDX and license policy result.
- Container security: applicable to container-producing repositories.
- Custom tools: versioned report contract for DbOps and TestOps.
- Consolidated summary: required categories, missing evidence and overall gate.

## Acceptance

Required reports must be validated, and missing or invalid evidence must fail the gate. Never suppress a failed required check to obtain a green build. Non-applicable categories require documented approval. Keep reports free of credentials, personal data and production connection details. Default artifact retention is 14 days. Use least-privilege workflow permissions. Scanner digests and license policies require review.

Validate positive and negative cases, manual entry points and cross-repository access in factory-sandbox before adopting the foundation in new product repositories. DbOps and TestOps already exist. Production adoption remains gated on foundation acceptance.

Kiro steering and repository templates must reference this policy and the approved reusable workflow versions. PRs must link an issue and provide execution evidence. Consolidated PR publication must not grant untrusted pull request code write access.

## Minimum evidence for every stack

DevOps owns execution adapters, collection, parsing, validation, rendering and publication. Keep each independently testable. Consumers select approved immutable workflows through Templates. Retain report.json v1 and add linked sidecars. Breaking changes require dual readers, a new schema version and migration instructions before producer rollout.

Bind fresh output to repository, ref, tested SHA, PR head, run and attempt. Record OS, architecture, tool versions, sanitized commands, configuration, UTC bounds, monotonic elapsed time and exit codes per phase. Record restore separately. Never sum parallel durations. Publish each applicable category's summary and details JSON, offline HTML, Markdown, sanitized complete logs and permitted originals even on failure. Identify withheld evidence and unavailable fields. Required missing, malformed, stale, duplicate, contradictory or unsupported results fail closed. Separate optional and approved inapplicable checks. Propagate upstream failures even if parsers or uploaders succeed.

- Build records must identify projects, paths, targets, outcomes including skips, measured timings where available, and diagnostics by project, code, severity, message and file position. Use MSBuild events for .NET, including SDK, runtime and MSBuild versions.
- Keep every parameterized execution distinct. Include identifiers, project, assembly, namespace, type, method, display and qualified names, description, traits, category, timestamps, duration, outcome, skip reason, failure, exception type, trace and sanitized output where available. Reconcile native counters and emit failed cases as findings. Reject zero mandatory discovery.
- Coverage must verify production modules, covered and missed lines and branches, counts and rates through assembly, namespace, class and method where supported, exclusions with reasons and configured threshold violations. Preserve Cobertura for Coverlet.MTP.
- Include analyzer SARIF where supported, rule, severity, location, project, message and fix. Audit direct and transitive package versions, advisory IDs, severity, affected and fixed ranges where known and remediation. Preserve approved SPDX or CycloneDX with version, source, relationship and license. List evaluated knowledge rules, missing documentation or skills, convention breaches and fixes.
- React and TypeScript use approved native package, compiler, lint, test and coverage evidence mapped to equivalent module, suite, function and source metrics. Other technologies use their native equivalents. Document differences.

## Publication and rollout

Bundle category metrics and durations, failure summaries, missing evidence, gate and validated relative detail links. Require accessible responsive tables, search, filters, sorting, grouping, expandable details and slowest ten tests and measured projects. Update one managed PR comment with commit, run, status table, failed projects, errors, failed tests, slow tests, threshold breaches, critical advisories and verified artifact downloads. Check run ownership, expiry and access. Never infer approval.

Treat all evidence as untrusted. Isolate writers from execution. Escape HTML and Markdown, prevent mentions and withhold unsafe diagnostics. Remove credentials, tokens, headers, connection strings, environment values, sensitive URLs, personal data and exception payloads before upload. No public hosting. Withhold raw TRX and binary logs unless an approved restricted destination and retention are verified. Publish safe projections and state omissions.

Require independent review in order Governance, DevOps, Sandbox acceptance, Templates, consumers. Inventory active callers and generated variants first. Validate CodeGen and Data Access, coordinate TestOps, DbOps and Forge with their writers, check Attributes and Abstractions for buildable scope, then remaining libraries, factory fixtures and other stacks. Record prior SHA, replay from clean checkout, inspect downloads, compare gates and revert the pin on regression.

### Knowledge evidence

Keep the reviewed pinned validator as a separate gate. The embedded adapter records every required document, discovery link, skill heading and local link scan. An unavailable rule counts as a failure. Use the trusted runner's monotonic clock for elapsed milliseconds and retain UTC timestamps separately. Missing timing deliberately invalidates the v1 integer duration contract with a null value and fails the job. Preserve the diagnostic sidecar without publishing validator text. Rebuild with `python3 scripts/embed-knowledge.py` and check parity with `python3 scripts/embed-knowledge.py --check`. Run `python3 -I -B scripts/test-knowledge-report.py -v` before requesting review.

The v1 knowledge envelope links to knowledge-details.json. Require repository, event, full ref, tested checkout SHA, run ID, attempt, runner OS and architecture, Python version and pinned validator revision. On pull requests, record the PR head separately from the tested merge SHA. Reconcile the event payload, workflow context and checkout outputs. Record a reason for a non-PR head omission. For both fixtures and repository validation, require an isolated command and configuration, UTC bounds, monotonic duration, step outcome and actual process exit code bound to the same run, attempt and tested SHA. Reject missing, stale, out-of-order or inconsistent phase evidence. Disclose withheld untrusted output and unavailable fields in omissions. Offline standard-library validation has no restore phase. Only publish the two projected JSON files. A failed evidence check must fail the job even when upload succeeds.
