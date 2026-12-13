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
