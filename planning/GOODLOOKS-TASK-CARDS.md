# Execution cards — proposed

These cards supplement the DAG. Actual file paths and commands must be discovered from approved repository source; no implementation authorization. Each card must be expanded into an approved issue with concrete paths and test cases before coding.

## R00: Reconcile original steering and live repository inventory

Repository: governance. Prerequisites: none.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Read historical portfolio, decisions, source and current issues; map old names to current names; obtain owner approval for unresolved decisions.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r00-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Approved source map and conflict register; no duplicate repos. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R01: Mandatory foundation acceptance

Repository: governance. Prerequisites: none.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Reconcile sandbox #6 and #42/#52; verify active tool versions/licenses and actual CI; defer private #125.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r01-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Mandatory criteria accepted with exact evidence. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R02: Agent cold start and partition

Repository: governance. Prerequisites: none.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Read AGENTS/SKILL/STATUS/HANDOVER/MILESTONES; verify access, pause competing writer, record scopes in #90.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r02-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Read-only report and owner-authorized assignment. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R03: Shared contract design

Repository: governance. Prerequisites: R00.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Inventory real consumers; separate domain contracts from common contracts; decide whether separate attributes package justified; specify versioning and compatibility.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r03-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Approved API ADR and public-safe repo provisioning authorization. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R04: Shared contracts MVP

[Scoped acceptance recorded](SOLUTION-ROLLOUT.md). Assembly marker only, exact exported surface and local package consumption. No identifier or provider API.

Repository: abstractions. Prerequisites: R01D, R02, R03.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Provision approved public repo through factory; implement only approved interfaces; unit and packed consumer tests.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r04-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Versioned package, API baseline, CI and consumer evidence. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R05: Declarative metadata MVP

[Scoped acceptance recorded](SOLUTION-ROLLOUT.md). Metadata-only attributes, reflection and local consumer semantics. Wrong targets and duplicate use rejected with CS0592 and CS0579.

Repository: attributes. Prerequisites: R01D, R02, R03.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Provision if approved; implement approved attribute targets and validation semantics; no runtime dependencies unless justified.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r05-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Versioned package, reflection/compiler tests and consumer evidence. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R06: Native relational connectivity

Repository: data-access. Prerequisites: R04.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Approve #82/#88 architecture; implement provider connection, parameters, transactions, cancellation, disposal and redaction.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r06-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Real PostgreSQL and SQL Server positive/negative tests; packed consumer. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R07: Compile-time binding and validation

Repository: codegen. Prerequisites: R04, R05.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Approve #80/#87; incremental generator, diagnostics, deterministic output and packed consumer.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r07-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Compiler fixtures and invalid-input diagnostics. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R08: Generated stored-procedure repositories

Repository: data-access. Prerequisites: R06, R07.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Typed mapping, CRUD, alternate keys and partial updates; provider-specific procedure semantics.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r08-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Real dual-provider tests and generated consumer. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R09: Database deployment MVP

Repository: dbops. Prerequisites: R06.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Approve #61; deterministic migrations, history/checksums, drift, dry run, audited overrides and recovery.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r09-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Disposable dual-provider deployment, failure and recovery evidence. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R10: API testing MVP

Repository: testops. Prerequisites: R04, R05, R07.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Approve #60; HTTP actions, typed binding, assertions, cancellation, plugin boundary and redacted reports.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r10-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Positive/negative HTTP fixtures, CLI exit codes, report schema. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R11: Scaffolding MVP

Repository: forge. Prerequisites: R04, R05, R07.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Approve scope; deterministic templates, safe output paths, no overwrite by default.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r11-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Generated consumer builds and negative overwrite tests. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R12: Good Look product portfolio and architecture

Repository: governance. Prerequisites: R00.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Reconcile six historical repos, epics, tenant model, identity, secrets, geo data, PostgreSQL, client contracts and release gates; owner approve portfolio before issue expansion.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r12-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Approved epics, repository mapping, ADRs, MVP scope. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R13: React design system and shell

Repository: goodlooks-web. Prerequisites: R12, R01D, R02.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Approve/provision repo; TypeScript/Vite, responsive navigation, accessible components, mocked API, storefront/admin boundaries.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r13-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Component tests, responsive/accessibility evidence. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R14: Database baseline

Repository: goodlooks-database. Prerequisites: R12, R09.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Approve/provision; PostgreSQL schemas, tenant keys, migrations, reference geography and synthetic seed; preserve SQL Server compatibility plan.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r14-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Clean install, upgrade, tenant isolation and rollback/recovery. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R15: API modular monolith foundation

Repository: goodlooks-platform-api. Prerequisites: R12, R08, R14, R10.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Approve/provision; Clean Architecture/CQRS, /api/v1, DI, health, OpenTelemetry, error contract, RabbitMQ only where approved.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r15-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: API build, integration tests, OpenAPI and no direct client DB. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R16: Disposable environment and CI

Repository: goodlooks-infrastructure. Prerequisites: R12, R09, R10.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Approve/provision; WSL Compose, PostgreSQL, RabbitMQ if required, secret injection, database deployment and API test gates.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r16-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Reproducible local/CI environment and negative gates. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests. Owner-approved GL-02 target: owned disposable synthetic fixtures, positive/negative/recovery; no unbuilt product dependency. See GOODLOOKS-DEPLOYMENT-DESIGN.md; see owner decisions.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R17: Identity and tenant entitlements

Repository: goodlooks-platform-api. Prerequisites: R15, R10.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Password/OTP and approved identity provider; CustomerAccount hierarchy, RBAC, tenant isolation, audit and rate limits.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r17-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Cross-tenant denial, token expiry, OTP abuse and authorization tests. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R18: Authenticated storefront/admin and governed forms

Repository: goodlooks-web. Prerequisites: R13, R17.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Session handling, role navigation, reusable list/form/detail, CRUD actions and error states.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r18-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: E.5 web acceptance, accessibility and authorization tests. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R19: MAUI client foundation

Repository: goodlooks-mobile. Prerequisites: R12, R17.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Approve/provision; Android/iOS/Windows as applicable; secure token storage, shared API, native forms and navigation.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r19-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Platform build evidence and auth tests; unavailable platforms explicit. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R20: WPF desktop foundation

Repository: goodlooks-desktop. Prerequisites: R12, R17.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Approve/provision; system-browser PKCE, collapsible DB-driven menu, tabs, unsaved changes, reusable governed forms.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r20-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: E.5 desktop acceptance; duplicate tabs and unauthorized actions denied. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R21: Catalogue and inventory vertical slice

Repository: goodlooks-platform-api. Prerequisites: R17, R18, R10.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Apply approved E.5 web governed forms gate; native foundations gated separately; products, variants, categories, images, stock, pricing, admin CRUD and public browse API; database changes coordinated with database owner.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r21-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Tenant-safe CRUD, inventory concurrency and catalogue consumer tests. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R22: Catalogue storefront and admin

Repository: goodlooks-web. Prerequisites: R21.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Browse/search/filter, product detail, stock display, catalogue management.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r22-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Responsive end-to-end browse and authorized admin CRUD. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R23: Cart and wishlist

Repository: goodlooks-platform-api. Prerequisites: R21, R10.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Persist customer cart, quantities, pricing recalculation, wishlist and stock validation.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r23-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Concurrent updates, invalid quantity and tenant isolation tests. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R24: Shopping journey

Repository: goodlooks-web. Prerequisites: R22, R23.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Cart, wishlist, search and checkout preparation.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r24-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: End-to-end browse-to-cart tests. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R25: Checkout payments and orders

Repository: goodlooks-platform-api. Prerequisites: R23, R10.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Owner approve payment provider; server-side totals, idempotency, signed webhooks, order state and stock reservation.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r25-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Sandbox payment success/failure/replay, no live charges. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R26: Checkout and order history

Repository: goodlooks-web. Prerequisites: R24, R25.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Address, delivery options, payment redirect, order confirmation and history.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r26-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Sandbox purchase and failure recovery E2E. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R27: Fulfilment and support

Repository: goodlooks-platform-api. Prerequisites: R25, R10.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Shipping, notifications, returns/refunds, SignalR support chat; approve external providers.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r27-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: State transitions, redaction, authorization and retry tests. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R28: Mobile shopping journey

Repository: goodlooks-mobile. Prerequisites: R19, R21, R23, R25, R27.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Catalogue, cart, checkout, order history and support.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r28-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Device/platform E2E and secure storage evidence. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R29: Desktop operational workflows

Repository: goodlooks-desktop. Prerequisites: R20, R21, R25, R27.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Catalogue, stock, orders, fulfilment and governed actions.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r29-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Role-based operational acceptance. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R30: Web release acceptance

Repository: goodlooks-infrastructure. Prerequisites: R16, R26, R27, R31, R01.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Security, accessibility, load, backups/restore, observability, deployment and rollback; owner approve hosting/costs.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r30-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Staging E2E, recovery evidence and explicit production authorization. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests. Owner-approved GL-02 target: actual staging product journeys; fixtures insufficient. See GOODLOOKS-DEPLOYMENT-DESIGN.md; see owner decisions.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## R31: Reusable product CI integration

Repository: devops. Prerequisites: R09, R10, R01.

1. Read central AGENTS.md, SKILL.md, MILESTONES.md and the target repository AGENTS.md, SKILL.md, ARCHITECTURE.md, STATUS.md, HANDOVER.md. Verify issue and owner assignment in live GitHub. If repository missing, stop for approved factory provisioning.
2. Scope: Pin verified DbOps/TestOps packages; integrate reports and negative gates without circular bootstrap dependency.
3. Before editing, record exact source paths and approved API/architecture references in the issue. If absent, stop for architecture approval; do not invent file paths or contracts.
4. Use isolated branch named feature/r31-<approved-scope> (docs/ for planning). For .NET projects discover actual solution/project and global.json; run dotnet --info, then approved restore/build/test commands against discovered paths. For React discover package.json and lockfile; use matching locked package manager and declared scripts. For SQL use disposable provider instances and approved DbOps commands. Do not run irrelevant commands or install unverified versions.
5. Acceptance: Disposable DB/API CI positive/negative/recovery. Record positive and negative cases, expected vs actual, exact commit, CI run and artifacts; planning tasks require owner-approved document evidence instead of invented runtime tests. Owner-approved GL-02 target: owned disposable synthetic fixtures, positive/negative/recovery; no unbuilt product dependency. See GOODLOOKS-DEPLOYMENT-DESIGN.md; see owner decisions.
6. Update target STATUS/HANDOVER and linked issue. Open one cohesive PR, stop for joint review; no auto merge. After owner-authorized merge verify main and record acceptance. If blocked record reason, missing input, owner and next action.

## Mandatory UI overlay
For R13/R18/R19/R20/R22/R24/R26/R28/R29 apply the theme-driven UI section in GOODLOOKS-MASTER-ROADMAP.md and DAG. Record component imports, semantic tokens, theme provider, responsive and accessibility test evidence. Reject duplicated controls and hardcoded feature styling.

## Internationalization, regionalization and automated testing (owner direction)
All customer and administration clients must be localization-ready from first implementation. Externalize UI text, validation messages, notifications, CMS and catalogue translations; use stable resource keys, locale fallback, pluralization, interpolation, Unicode, RTL-ready layout and locale-aware accessibility. Persist language preference independently of market, tenant, brand and currency; allow explicit selection and safe defaults. No hardcoded English strings in feature UI except approved exceptions. Initial languages require owner approval; English/Hindi are candidates, not committed launch scope.
Market configuration controls supported currencies, tax rules, price lists, address/postal formats, shipping serviceability, payment methods, legal content, units, phone formats and regional availability. Use ISO currency codes, decimal amounts, explicit rounding and UTC instants with IANA time zones for display/business rules. Never infer tax jurisdiction from language or silently convert charged currency. Regional policies, exchange-rate source, residency and launch countries require approval. Multi-region commerce does not imply multi-region cloud deployment. Translate product content and SEO metadata; locale URLs, hreflang and canonical policy require approved design. Test missing translations, fallback, long strings, RTL, locale formatting, regional restrictions and cross-tenant isolation.
Backend: unit/component/provider integration tests remain mandatory; TestOps is the required black-box HTTP/API acceptance and regression runner for Good Look. R10 delivers its usable version before dependent API acceptance. TestOps suites cover auth, tenant denial, CRUD, validation, idempotency, concurrency, locale/market contracts and checkout failures; run against disposable seeded environments with redacted reports and nonzero failure exit. Do not replace unit tests with HTTP tests.
Web UI: Playwright is mandatory for React storefront/admin browser end-to-end tests. Verify compatible pinned version, browser binaries, licensing and CI resources before adoption. Use stable role/label locators, deterministic fixtures, isolated sessions, no arbitrary sleeps, traces/screenshots on failure with sensitive data redacted. Cover Chromium, Firefox and WebKit subject to approved CI matrix, mobile viewport, themes, locale/RTL, keyboard navigation, guest/auth shopping, sandbox checkout and admin permissions. Native MAUI/WPF require separate approved native automation; Playwright is not native desktop/mobile automation. CI must fail on required test failures, retain evidence and consolidate TestOps/Playwright results through DevOps; no real payments or production data.

## Mandatory responsive and localized component contracts
Every reusable primitive, composite control and page template must inherit locale, text direction, theme and responsive layout context; feature callers supply resource keys or explicitly localized content, not hardcoded strings. Localize placeholders, labels, tooltips, accessible names, validation, dialog actions, empty/loading/error states, table headers, pagination, sorting, search, date-picker calendar labels, number/currency formatting and notifications. Preserve user-entered data; use invariant API/storage contracts and locale-aware parsing with explicit validation. Locale changes update mounted controls without losing unsaved input, focus or selection; support fallback, pluralization, long translations, RTL logical layout and bidirectional mixed content. Responsive controls adapt to container/viewport using shared breakpoint tokens, flexible sizing and appropriate touch targets; no fixed desktop-only widths, clipped text or unintended horizontal page scrolling. Tables may use accessible bounded scrolling or card/priority-column layout; dialogs adapt to small screens; navigation collapses; forms reflow without changing logical tab order. WPF/MAUI use native adaptive layouts, not browser CSS. Proposed web test widths 320/375/768/1024/1440 CSS px plus zoom/reflow and orientation; approve exact matrix. Playwright tests component consumers across locale, direction, theme, viewport, keyboard and long text, including runtime language switch and unsaved input preservation. Native clients use approved native test equivalents. Component acceptance precedes feature adoption; missing capabilities require shared library extension, not page-level duplication.

Owner decisions: [GOODLOOKS-OWNER-DECISIONS.md](GOODLOOKS-OWNER-DECISIONS.md) supersedes conflicting proposed release and provider scope. Native release gates remain separate.


## R01D: Isolated development tooling readiness
Repository: governance. Prerequisites: none.
Steps: verify exact individually approved tooling and scope; independently accept evidence before isolated implementation. Full R01 remains mandatory for publication and production adoption.
