# DbOps architecture proposal
Status: proposed; owner architecture approval and mandatory foundation acceptance pending. Refs #61, Azesp/devops#20. No product implementation authorized by this document.

## Scope
.NET 10 CLI and reusable libraries; SQL Server and PostgreSQL in the first MVP, with shared provider contracts and real integration tests for both. ADO.NET/Dapper, no EF. Driver, container and tool versions not selected until mandatory suitability preflight. No release authorization.

## Legacy evidence
Read-only source azasp/az-data-access commit 8babe9a5b1df2926fe217e56e098b10d59412765, source/AZ.DbDeploy/DeploymentProcessor.cs and Program.cs. Existing group/folder ordering, file hashes, history, validation and SQL Server execution. Observed unordered file enumeration, initialization before test-run check, empty adhoc folder, apparently inverted object-hash mismatch and swallowed initialization errors. Source observations only; full legacy inventory and runtime reproduction outstanding.

## Architecture
Tool -> Core orchestration -> Configuration, Planning, Validation, Reporting and Abstractions; SQL Server and PostgreSQL implement provider contracts. Logical modules first; physical package boundaries subject to review. Providers own batch parsing, native connection builders, catalog inspection, locking, transaction capabilities and history persistence. No provider-specific SQL in shared planner.

## Configuration and connections
Versioned JSON schema and System.Text.Json. Named deployment sets, folder sets, script metadata and named connection profiles. Profile provider and native property template configurable; arbitrary declared parameters, defaults and environment mappings. Example profile connectionString: Server=${Server};Database=${Database};User ID=${Username};Password=${Password};Encrypt=True; . CLI proposed --connection SqlServer --param Database=MyApp_QA --param-env Password=DB_PASSWORD. Full native --connection-string override also supported; reject conflicting explicit sources. CLI overrides defaults; reject missing/unknown parameters before connecting. Resolve whole-property placeholders through provider-native builders, never raw interpolate secrets; special characters must round-trip. No raw credentials in reports, logs, telemetry or exceptions. Offline validation requires no database. Secure interactive input optional. Exact syntax subject to schema review.

## Planning and execution
Stable script IDs, normalized relative paths, explicit phase/group/folder/script priorities and dependency DAG. Topological ordering with ordinal path tie-break; reject missing dependencies, duplicates, cycles and contradictory hard constraints before writes. Distinguish hard constraints from priority tie-breaks. Identical inputs and database state yield identical plan; test shuffled enumeration and cross-platform paths. Script type independent of order: DDL, DML, DCL, validation, mixed migrations. Once immutable checksum, OnChange, Always, Manual explicit selection. Mixed add nullable column -> backfill -> assert -> constrain must work. Read-only plan never initializes journal. Revalidate plan under deployment lock before executing; failed prerequisites block dependents. Sequential default. Provider-aware script/group/deployment transaction boundaries, explicit nontransactional operations, affected-row assertions, cancellation, timeout, journal consistency and recovery evidence. Never promise automatic rollback for irreversible operations.

## Acceptance and reporting
Both providers: fresh/incremental/idempotent deployment, mixed migration, checksum mismatch, drift, missing/cyclic dependencies, duplicate IDs, deterministic ordering, read-only plan, concurrent locking, failed prerequisite, transaction rollback, nontransactional recovery, parameter overrides and special characters, redaction, CLI exit codes. Synthetic isolated databases only. SQL Server GO and PostgreSQL dollar-quoted routines tested separately. Report plan, executed/skipped/failed scripts, duration, rollback outcome and gate via shared reporting contract; redact SQL/credentials where sensitive. Proposed CLI validate, plan, deploy, history, drift, rollback (explicit recovery semantics). No new dependencies selected.

## Open decisions
Exact schema, migration identity and journal model, provider capabilities, CLI/package naming clearance, legacy inventory completion and mandatory foundation evidence. Architecture approval required before implementation. Owner discussions recorded in #61 comments 7613849429, 7613913563, 7613935776.
