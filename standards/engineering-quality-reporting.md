# Engineering quality reporting

Mandatory delivery standard on approval. Roll out enforcement only after scoped Factory Sandbox reporting acceptance under [development precedence](ENGINEERING.md#development-precedence).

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

Validate positive and negative cases, manual entry points and cross-repository access in factory-sandbox for the selected reporting inputs before development adoption. Reuse applicable verified evidence for existing consumers. Production adoption requires full R01.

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

Bundle category metrics and durations, failure summaries, missing evidence, gate and validated relative detail links. Require accessible responsive tables, search, filters, sorting, grouping, expandable details and slowest ten tests and measured projects. Only for eligible PR events, update one managed PR comment with commit, run, status table, failed projects, errors, failed tests, slow tests, threshold breaches, critical advisories and verified artifact downloads. Check run ownership, expiry and access. Never infer approval.

Treat all evidence as untrusted. Isolate writers from execution. Escape HTML and Markdown, prevent mentions and withhold unsafe diagnostics. Remove credentials, tokens, headers, connection strings, environment values, sensitive URLs, personal data and exception payloads before upload. No public hosting. Withhold raw TRX and binary logs unless an approved restricted destination and retention are verified. Publish safe projections and state omissions.

Require independent review in order Governance, DevOps, scoped Sandbox reporting acceptance, Templates, consumers. Follow the migration sequence below for TestOps, DbOps and the remaining eligible consumers, including CodeGen, Data Access, Forge, buildable Attributes and Abstractions projects, factory fixtures and other stacks.

### Knowledge evidence

Keep the reviewed pinned validator as a separate gate. The embedded adapter records every required document, discovery link, skill heading and local link scan. An unavailable rule counts as a failure. Use the trusted runner's monotonic clock for elapsed milliseconds and retain UTC timestamps separately. Missing timing deliberately invalidates the v1 integer duration contract with a null value and fails the job. Preserve the diagnostic sidecar without publishing validator text. Rebuild with `python3 scripts/embed-knowledge.py` and check parity with `python3 scripts/embed-knowledge.py --check`. Run `python3 -I -B scripts/test-knowledge-report.py -v` before requesting review.

The v1 knowledge envelope links to knowledge-details.json. Require repository, event, full ref, tested checkout SHA, run ID, attempt, runner OS and architecture, Python version and pinned validator revision. On pull requests, record the PR head separately from the tested merge SHA. Reconcile the event payload, workflow context and checkout outputs. Record a reason for a non-PR head omission. For both fixtures and repository validation, require an isolated command and configuration, UTC bounds, monotonic duration, step outcome and actual process exit code bound to the same run, attempt and tested SHA. Reject missing, stale, out-of-order or inconsistent phase evidence. Disclose withheld untrusted output and unavailable fields in omissions. Offline standard-library validation has no restore phase. Only publish the two projected JSON files. A failed evidence check must fail the job even when upload succeeds.

### Development reporting migration

Apply [engineering gates by operation](ENGINEERING.md#engineering-gates-by-operation).
Use the existing [DevOps #84 contract](https://github.com/Azesp/devops/blob/44fbddb97002e3aad54cefe83259c98af3bde94f/docs/detailed-reporting.md)
for development CI. Ordinary development reporting does not require full R01. The linked
revision is a reference, not a consumer pin approval.

1. **Independent plan review.** Before rollout, an independent reviewer records
   the Governance head, checks the scenarios below against the contract and
   [open findings](https://github.com/Azesp/factory-sandbox/issues/6#issuecomment-8089605020),
   and records disposition and limitations. Require authorized regular merge
   and main verification. No consumer changes in this policy PR.
2. **Consumer inventory.** Verify Governance #227, DevOps #84, Sandbox #51
   and Templates #41 acceptance for the selected revisions. Compare any delta.
   Record prior and proposed merged SHAs, callers, generated variants, nested
   actions, permissions, coverage floors, production assemblies, artifact
   consumers and rollback owner. Map each outstanding finding to the actual
   inputs and execution paths. Require stage 1 evidence and independent
   review of applicability. Keep consumers requiring raw TRX or diagnostics on their
   existing safe revision until adapted. A legacy pin with a blocker must stop.
3. **Pilot and promotion.** Start with TestOps #13, then DbOps #13, then
   eligible repositories in owner order, one active PR at a time. Preserve
   branches and authorship. For TESTOPS-13-08 obtain reviewed immutable caller
   pins and demonstrate the adoption criteria below before requesting closure.
   Upgrade shared build, test, coverage and consolidation together. Keep the
   v1 envelope, summary and index, select only the current attempt in
   artifact-pattern and set require-details to true for migrated callers.
   Keep knowledge validation separate. Do not copy producers or lower floors.
4. **Verify and recover.** Replay cleanly, inspect all-reports.zip offline,
   reconcile test-details.json, project events, production coverage, gate
   totals and HTML links with the tested SHA, run and attempt. For eligible PR events only,
   verify the current repository, PR number and live head before updating
   one managed comment. Skip comment writes on main and reject mismatches. Use a separate trusted writer with
   minimal comment permission, validated origin and sanitized data only.
   Never execute PR artifacts in the writer. Withhold raw TRX, binlogs and
   unsafe diagnostics. Attach redacted evidence and independent exact-head
   disposition. Verify authorized regular merge and main checks before the
   next consumer. On regression halt rollout, restore the last safe pin set
   together through review and repeat checks. If none is safe, remain blocked.

#### Applying earlier adoption criteria

For [Templates #33](https://github.com/Azesp/templates/issues/33), verify scoped
fixture and integration evidence, source and generated callers, every transitive
workflow pin, suitability approval, real pre-use enforcement and expiry.
Require generated library build, test and local pack, deliberate required-check
failure, current-attempt evidence and rollback to the prior safe reviewed
manifest. Any necessary template change needs its own authorized, independently
reviewed PR and exact-head CI in the single-writer sequence.

For TESTOPS-13-08 and R01-51570255940-05, retain the accepted strict plan.
Require matching reviewed Templates, workflows and publisher, verified approval
of exact jsonschema 4.25.1, actual head, base, tested merge and attempt.
Use the historical legacy-pass/strict-reject control (archive 17755633722)
and account for all 56 tests or reconcile changes. Require a corrected strict
pass with seven genuine categories reconciled to native evidence, authenticated
managed comment creation and update, and rollback. Reject missing, duplicate,
foreign, stale or mutated sidecars, upstream failure, hidden failures or
lowered thresholds. A legacy pass cannot close the finding.

**Policy walkthrough.** Assume TestOps #13 satisfies stage 1 and the scoped
#33 checks above. The writer may implement and validate the reporting change.
With strict R01-05 evidence, TESTOPS-13-08 reviewed pins and stage 2 approval,
the authorized merger may integrate it despite unrelated graph or provenance
work. Change one input to unknown bundled rights, a missing scan or an unsafe
publisher and stop affected use. Add deployment credentials or private-feed
publication and require stage 3 plus operation-specific authorization.

#### Acceptance scenarios

Record observed result, evidence link, reviewer and decision for each
applicable case. These are review and rollout criteria, not completed runs.

| Case | Expected outcome |
| --- | --- |
| Maintained public package with verified lock, compatible rights, clean scans and scoped build while unrelated deep review remains open | Permit development and, after stage 2, integration. Keep the review tracked. |
| Main push and rerun with verified report inputs and no PR context | Permit read-only reporting without full R01. No PR lookup or comment write is required. |
| Eligible PR rerun with verified evidence and isolated writer | Update exactly one managed comment for that PR and current head. |
| Stale head or unrelated PR supplied to writer | Reject the update without writing a comment. |
| Floating nested action, mismatched digest, compromised release, blocked advisory or missing transitive scan | Stop affected use before execution even if build succeeds. |
| Prohibited license, ambiguous bundled rights or failed license scanner | Block affected use pending rights evidence or replacement. |
| Secret in output or PR code with a write token | Stop and contain. Withhold unsafe artifacts and comments. |
| Wrong attempt, missing required details, test-only coverage, unsafe HTML, duplicate comment or lower threshold | Reject migration and exercise recovery. A green summary cannot compensate. |
| Same reporting workflow gains deployment permission or publishes a private package | Block that path without full R01 and explicit authority. |
| Full R01 accepted but destination or release approval missing | Block promotion until all operation-specific gates pass. |
