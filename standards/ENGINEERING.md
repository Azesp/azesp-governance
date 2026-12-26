# Engineering standards
## Architecture
Separate contracts, implementation and hosts where justified. Avoid circular dependencies and generic dumping-ground libraries. Prefer established components over reinvention. Document decisions and compatibility. Use Dapper/ADO.NET, not EF.
## Distribution
Private GitHub Packages NuGet feed https://nuget.pkg.github.com/Azesp/index.json and GHCR ghcr.io/azesp are target registries. Cross-repository PackageReference only; local ProjectReference permitted within a repo. Semantic versions, central package management, deterministic builds, package compatibility checks, SBOM and vulnerability scans. CLI tools publish .NET tool packages and Docker images, standalone binaries where compatible. Verify packaged artifacts; no public release without approval. No embedded source or secrets in restricted packages; DLLs remain decompilable. Authenticate using least privilege; cross-repo package access must be explicitly configured.
## Testing and CI
Unit tests on changes; affected integration tests on PRs; main regression, nightly full and release E2E as justified. Use temporary SQL Server/PostgreSQL and real API hosts, synthetic seed data, Testcontainers or Compose, actual schema deployment, cleanup even on failure. Test constraints, indexes, migrations, transactions, tenant isolation, schema drift, fresh/incremental/idempotent deployments and rollback where supported. Test API contracts, auth, error responses and CLI exit codes. Publish evidence; never use production credentials or data. Cost-conscious reusable workflows.
## Code generation
Prefer deterministic schema/OpenAPI/template and Roslyn incremental generation for DTOs, CRUD scaffolding, mappings, clients, stored-procedure wrappers and tests. Keep domain rules and authorization reviewed and handwritten where appropriate. Mark generated code, never overwrite handwritten files, use partials/composition, compile and detect drift in CI. No secrets in generator config.
## Database and API
Internal numeric PK/FK (BIGINT default, INT for bounded tables), unique UUIDv7 public identifiers; public API DTO Id maps to PublicId, no numeric identifiers exposed. Generate UUIDv7 in application where appropriate; pure internal junctions may omit public ID. Public identifiers do not replace authorization. Immutability policy requires explicit confirmation before enforcement. Validate provider-specific indexing. Prefer RFC 9457 errors and explicit tenant authorization.
## Definition of done
Acceptance criteria, code review, tests and evidence, security checks, documentation, status/handover, dependency and migration impact, GitHub issue traceability, PR and validated merge under standing authorization.

Read standards/CODING-STANDARDS.md for canonical coding conventions and legacy comparison.

## Execution eligibility

Follow [execution trust](EXECUTION-TRUST.md). Branch protection is not
a prerequisite for ordinary development, tests, CI or metadata verification.
Configured rules, privileged operations and merge and release controls remain binding.

## Engineering gates by operation

Classify the job by what it can do, including nested workflows, credentials
and destinations. Apply the highest applicable gate. A scheduled build or a
report on main can be ordinary CI. A PR that enables a production deployment
path requires production review before activation. Split mixed workflows
and isolate credentials or hold the combined operation to the higher gate.

### Development precedence

Once merged, this rule supersedes every direct or inherited **blanket full
R01 prerequisite** for eligible local development, ordinary development CI
adoption, consolidated HTML reporting, PR integration and development merges.
It takes precedence over earlier scheduling language in the registry,
issue comments, findings and PR descriptions. Stage 1 governs development
use. Stages 1 and 2 together permit a reviewed development merge even
while unrelated R01 work remains open. Stage 3 remains mandatory for
production releases, deployments and package publication, including private feeds.

- Development “foundation acceptance” means the applicable scoped prerequisites
  for that operation, including Sandbox reporting validation for reporting.
  R01D evidence remains valid only for its exact approved scope. Neither the
  SDK decision nor scoped Sandbox acceptance approves additional inputs.
- [Registry R01-adoption](../planning/active-resume-tasks.json) and its
  R01-suitability dependency schedule production only. For development use
  the existing authorized consumer PR and the [reporting migration](engineering-quality-reporting.md#development-reporting-migration).
  The “after R01” timing in [Templates #33](https://github.com/Azesp/templates/issues/33#issuecomment-7652025992),
  [TESTOPS-13-08](https://github.com/Azesp/testops/pull/13) and
  [R01-05](https://github.com/Azesp/factory-sandbox/issues/6#issuecomment-8089605020)
  no longer blocks development implementation, review or merge. Their
  substantive acceptance criteria still apply at the relevant step.
- Preserve R01-01 through 06 and their recorded dispositions. For each,
  link the exact revision, transitive or bundled input, execution path and
  rights in use to evidence of applicability or documented non-use. Require
  independent review. Unknown applicability or a failed requirement blocks
  the affected path. No pin, exception or finding closure follows from this
  rule. Preserve R02, ownership, architecture, API, provisioning and provider
  controls, including SQL Server and PostgreSQL suitability.

### 1. Local development and ordinary CI

For authorized work, teams may adopt public open-source packages, development
tools and CI actions using the checks below. This also covers ordinary use of
reviewed first-party CI under its existing rights. Apply the checks recursively
to what it invokes. This route replaces the full upfront dossier for eligible
development uses, including PR validation and integration. It does not expand
[the scoped SDK decision](../planning/assessments/R01D-SDK.md), override an
input-specific or operation-specific hold or authorize proprietary tooling, live providers or privileged
operations. Retain their separate approvals, R02, API and provisioning gates.

Record a reusable evidence entry in the owning issue or PR per exact input
or locked set. Link it from consumers. Complete source, scan and permission checks before running new code.

1. Identify purpose, owner, platform, official upstream, maintained compatible
   stable version and known advisories. Follow [dependency freshness](dependency-management.md).
   Verify integrity against trusted upstream. Lock package versions and transitive
   content hashes, binaries and images by digest, actions and reusable workflows
   by full commit SHA including nested uses. Reject mutable references.
2. Verify exact license terms and obligations for intended commercial, internal
   CI and any redistribution use, including transitive and bundled code.
   Use trusted automated vulnerability and license scans of the resolved
   inputs before execution, without running candidate install hooks. Record
   inventory, scan source, date, results and disposition. Include bundled
   actions and tools even when absent from the product SBOM. Missing coverage,
   stale evidence or a failed scanner blocks affected use.
3. Inspect hooks, permissions and data flows. Use disposable isolated runners,
   synthetic inputs, read-only access by default, no persisted credentials,
   production access or secrets for untrusted code. Scan for secrets before
   upload. Run a scoped smoke test before wider adoption. Retain required
   security and quality checks. Reassess changes in inputs, rights, use,
   permissions or advisories and at the recorded review date.

**Stop immediately** for compromise or integrity mismatch, known unacceptable
risk, unresolved security policy failures, unknown or prohibited rights,
exposed secrets or unsafe privilege. Stop affected jobs and downstream
consumption, contain exposure, notify the responsible security or rights
owner and follow incident procedures including credential revocation where
needed. Require verified remediation and fresh checks before reuse. A green
scan cannot overturn a known finding. Uncertain applicability requires
triage before affected use. Never suppress findings to pass.

Detailed alternatives research, extended lifecycle studies and deeper
assessments beyond these checks can remain open. Track each gap in GitHub
with input, affected consumers, evidence, risk and scope rationale, owner,
reviewer, due date, next action, rollback and blocking boundary. Reuse current
evidence and review deltas. Hold only affected work when a prerequisite fails.
Unrelated work may proceed with documented separation. No silent closure.

### 2. Pull request validation and integration

Apply stage 1 to the proposed graph and CI changes. Require independent
review of scope, evidence, permissions and outstanding findings before merge.
Bind required results and inspected artifacts to the actual head, tested
revision, run and attempt. Preserve build, unit and affected integration
tests, coverage, security, license, SBOM, reporting and repository rules.
Missing, stale or failed required evidence blocks integration. Disconnected
fixtures cannot replace required live tests. Even disposable SQL Server or
PostgreSQL requires provider suitability. Follow the [review protocol](../planning/AGENT-REVIEW-PROTOCOL.md),
recheck changed heads, obtain required approvals and verify authorized
regular merge history and main CI. Codex never approves or merges.

Ordinary CI adoption, including [consolidated HTML reporting](engineering-quality-reporting.md#development-reporting-migration),
may merge without full R01 when these gates pass. Neither a green PR nor
report generation authorizes deployment, release or package publication.

### 3. Production release, production deployment and package publication

Each independently requires full, independently accepted R01 before execution,
including private feeds, redeployments and promotion of existing artifacts.
Keep production CI adoption subject to full R01 where it enables those
operations. Verify exact production pins and complete dependency, provenance,
licensing, vulnerability and reporting evidence, including Sandbox #6 and
Governance #42/#52. Keep #125 tied to private migration. Verify reviewed
immutable inputs, destination, artifact identity, compatibility, release
tests, SBOM, signing, environment protections, least privilege and explicit
operation-specific authorization. A local pack or restricted report artifact
is not a package publication. No development disposition grants production rights.
