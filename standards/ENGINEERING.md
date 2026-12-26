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

Apply [the R01D decision](https://github.com/Azesp/azesp-governance/issues/90#issuecomment-7653991676)
to the actual operation and every input it uses. A PR that adopts production
CI crosses the production boundary even before any package is published.
Stricter repository, task and dependency prerequisites continue to apply.

### Local and isolated development (R01D)

Before implementation, link the owning issue, writer, approved scope and
independent acceptance for each exact tool, dependency and environment.
Retain R02, API, architecture, provisioning and isolation gates. Follow
[version suitability](version-suitability.md), [dependency management](dependency-management.md)
and [tool licensing](development-tool-licensing.md). Record immutable source,
version, platform, purpose, compatibility, support, provenance, vulnerability
and transitive rights evidence, owner, reviewer, date, review deadline and
rollback. Check actual package contents for development-tool leakage.
Unknown, expired or out-of-scope approval blocks affected use. An assessment
plan, prior hash check or existing pin alone cannot authorize execution.

Within that boundary, use synthetic data and disposable resources for
approved builds, tests and local pack/consumer checks. Keep secrets and
production systems out. Defer assessment of **unused** candidate tools,
cross-repository rollout and production-only qualification until needed.
Keep them open against R01. If a required check depends on one, stop at
that check. Never remove it, substitute a tool or mark it passed.

### Pull request validation and integration

Use approved workflows and pins within their accepted scope under
[execution trust](EXECUTION-TRUST.md). Run all required checks on the
actual head, including applicable build, unit, affected integration,
coverage, reporting, security, SBOM and license checks. Preserve
[quality evidence](engineering-quality-reporting.md) and inspect required
artifacts against the run, attempt and SHA. Missing, stale or failing
required evidence blocks integration. A disconnected fixture cannot
satisfy a live test. Even disposable SQL Server or PostgreSQL requires
provider suitability and authorized scope.

Record findings and resolutions under the [review protocol](../planning/AGENT-REVIEW-PROTOCOL.md).
Refresh checks and independent review after changes. Require applicable
approvals, branch rules, authorized regular merge and post-merge history
and main checks. Codex never approves or merges. R01D adds no merge
authority. Any existing R01 prerequisite for the change still blocks it.

### Production CI adoption, release and publication

Require independent full R01 acceptance before any of these operations,
including private publication. Reconcile Sandbox #6, Governance #42/#52
and exact production pins, end-to-end reporting and workflow integration.
Keep private acceptance #125 tracked for its authorized migration scope.
Retain all applicable release tests, package compatibility, provenance,
signing, distribution rights, artifact inspection, environment approvals,
least-privilege credentials and explicit release and publication authority.
Verify the reviewed immutable revision and destination before promotion.

### Review examples

- An accepted SDK for a named local build covers that build only. Adding
  a scanner or changing platform requires its own applicable acceptance.
- A green PR with a missing required license report stays blocked. A failed
  reconstruction stays open even if unrelated baseline checks pass.
- A locally tested package cannot go to a private feed under R01D.
  A proposed production workflow pin also waits for full R01.
- Reuse verified evidence for unchanged inputs within its validity and
  scope. Review deltas, gaps and required freshness checks. Preserve prior
  findings and distinguish inaccessible evidence from verified results.
