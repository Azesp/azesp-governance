# Good Look by Joey master execution roadmap

Status: PROPOSED; owner review required. Related https://github.com/Azesp/azesp-governance/issues/126, #90, #125. Business goal: deployable jewellery commerce, not completion of Azesp libraries for their own sake.

## Reconciliation and constraints
Historical decisions register (24 Oct 2026) and November reconciliation reports establish modular monolith, PostgreSQL first, SQL Server compatibility preserved, no EF Core, CustomerAccount → Organisation → Business/Brand → Store, shared geography, WPF browser PKCE (no ROPC), E.5 governed UI before catalogue. React/TypeScript/Vite storefront/admin, MAUI and WPF share ASP.NET Core /api/v1, never direct DB access. Native ADO.NET/stored procedures; historical Dapper allowance versus current native-only preference requires ADR. .NET 10 conditional on verified SDK/CI. RabbitMQ in WSL where approved; no premature services. Historical AzaspOrg naming and six Good Look repo names are candidates, not authority to create duplicates; current Azesp scope and legacy read-only policy prevail until owner mapping approval. Historical Jira/Confluence versus current GitHub-only tracker requires explicit reconciliation; do not write Jira. Original full epic portfolio and latest approved decision files must be recovered in R00; available archived excerpts are not full authoritative baseline. Public-safe repos only, private CI deferred #125; no credentials, customer data or proprietary material in public repos. No paid hosting, live payments or production deployment without explicit approval.

## Agent execution contract
1. Read AGENTS.md, SKILL.md, MILESTONES.md, STATUS.md, HANDOVER.md, this file and DAG. Inspect live issues and PRs. Never assume historical PASS is current.
2. Check the actual dependencies of the authorized, issue-linked increment against the [product roadmap](../ROADMAP.md). Milestone prerequisites constrain full acceptance. An independently testable consumer may proceed before unrelated features of an upstream milestone are complete. Record missing evidence without claiming acceptance.
3. Confirm repository exists and is approved; otherwise request factory provisioning approval. Record agent, task, branch, run ID (or unavailable), scope and dependency versions on issue. Owner partitions writers; comments are not locks. One active implementation writer per repo, one cohesive PR per milestone slice. Recheck ownership before writes.
4. Read actual source, plan files and tests. Verify SDK/package versions, upstream compatibility and licenses before adding dependencies. No invented APIs or duplicate contracts. If dependency missing, raise upstream issue and select independent authorized work.
5. Create isolated branch from current main. Implement only task scope; include tests, docs, STATUS/HANDOVER, migration/rollback notes. No secrets, direct main commits or destructive operations. Cross-repo changes require separate coordinated owner assignment; do not modify other agent branches.
6. Run applicable local tests and CI, including negative cases. Verify exact head, jobs, artifacts and report. Fix failures on same branch. Report PASS/FAIL/NOT VERIFIED; no fake evidence. Stop at review-ready PR; no agent approval, auto-merge or merge. Vikas + ChatGPT review and explicit owner merge authorization. Changed head invalidates review.
7. After authorized merge verify main CI and consumer evidence; record commit, run, artifact, package version, acceptance and next action. Only owner-accepted evidence unlocks downstream. On budget exhaustion persist state and release ownership only after explicit handback.

## Scheduling
Single agent: prioritize runnable product outcomes over task numbers. Follow single-task focus, record evidence and continue independent work at each handoff. Multi-agent: coordinator assigns distinct eligible repositories, serializes same-repo tasks and dependent merges; read-only cross-repo discovery allowed. R00/R01/R02 can proceed concurrently with separate governance coordination (one writer). R04/R05 parallel after contract approval; R06/R07 parallel after their gates; R09/R10/R11 parallel where dependencies allow. UI design can start while libraries are built. R31 integrates tools after MVPs, not a prerequisite for building those tools. No artificial package reference to every preceding task. Graph is conservative; E.5 gate requires owner-approved cross-client evidence; any MVP scope reduction needs ADR. Each task is a milestone, split into approved cohesive feature PRs if necessary, not file-level PRs.

## Task catalogue
### R00 — Reconcile original steering and live repository inventory
- Repository: `governance` (candidate until inventory/approval)
- Prerequisites: none; owner authorization still required
- Execution: Read historical portfolio, decisions, source and current issues; map old names to current names; obtain owner approval for unresolved decisions
- Acceptance: Approved source map and conflict register; no duplicate repos
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R01 — Mandatory foundation acceptance
- Repository: `governance` (candidate until inventory/approval)
- Prerequisites: none; owner authorization still required
- Execution: Reconcile sandbox #6 and #42/#52; verify active tool versions/licenses and actual CI; defer private #125
- Acceptance: Mandatory criteria accepted with exact evidence
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R02 — Agent cold start and partition
- Repository: `governance` (candidate until inventory/approval)
- Prerequisites: none; owner authorization still required
- Execution: Read AGENTS/SKILL/STATUS/HANDOVER/MILESTONES; verify access, pause competing writer, record scopes in #90
- Acceptance: Read-only report and owner-authorized assignment
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R03 — Shared contract design
- Repository: `governance` (candidate until inventory/approval)
- Prerequisites: R00
- Execution: Inventory real consumers; separate domain contracts from common contracts; decide whether separate attributes package justified; specify versioning and compatibility
- Acceptance: Approved API ADR and public-safe repo provisioning authorization
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R04 — Shared contracts MVP
- Repository: `abstractions`
- Prerequisites: R01D, R02, R03
- Execution: Provision approved public repo through factory; implement only approved interfaces; unit and packed consumer tests
- Acceptance: Versioned package, API baseline, CI and consumer evidence
- State: ACCEPTED for [isolated package scope](SOLUTION-ROLLOUT.md) only. Assembly marker only, exact exported surface and local package consumption. No identifier or provider API.

### R05 — Declarative metadata MVP
- Repository: `attributes`
- Prerequisites: R01D, R02, R03
- Execution: Provision if approved; implement approved attribute targets and validation semantics; no runtime dependencies unless justified
- Acceptance: Versioned package, reflection/compiler tests and consumer evidence
- State: ACCEPTED for [isolated package scope](SOLUTION-ROLLOUT.md) only. Metadata-only attributes, reflection and local consumer semantics. Wrong targets and duplicate use rejected with CS0592 and CS0579.

### R06 — Native relational connectivity
- Repository: `data-access` (candidate until inventory/approval)
- Prerequisites: R04
- Execution: Approve #82/#88 architecture; implement provider connection, parameters, transactions, cancellation, disposal and redaction
- Acceptance: Real PostgreSQL and SQL Server positive/negative tests; packed consumer
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R07 — Compile-time binding and validation
- Repository: `codegen` (candidate until inventory/approval)
- Prerequisites: R04, R05
- Execution: Approve #80/#87; incremental generator, diagnostics, deterministic output and packed consumer
- Acceptance: Compiler fixtures and invalid-input diagnostics
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R08 — Generated stored-procedure repositories
- Repository: `data-access` (candidate until inventory/approval)
- Prerequisites: R06, R07
- Execution: Typed mapping, CRUD, alternate keys and partial updates; provider-specific procedure semantics
- Acceptance: Real dual-provider tests and generated consumer
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R09 — Database deployment MVP
- Repository: `dbops` (candidate until inventory/approval)
- Prerequisites: R06
- Execution: Approve #61; deterministic migrations, history/checksums, drift, dry run, audited overrides and recovery
- Acceptance: Disposable dual-provider deployment, failure and recovery evidence
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R10 — API testing MVP
- Repository: `testops` (candidate until inventory/approval)
- Prerequisites: R04, R05, R07
- Execution: Approve #60; HTTP actions, typed binding, assertions, cancellation, plugin boundary and redacted reports
- Acceptance: Positive/negative HTTP fixtures, CLI exit codes, report schema
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R11 — Scaffolding MVP
- Repository: `forge` (candidate until inventory/approval)
- Prerequisites: R04, R05, R07
- Execution: Approve scope; deterministic templates, safe output paths, no overwrite by default
- Acceptance: Generated consumer builds and negative overwrite tests
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R12 — Good Look product portfolio and architecture
- Repository: `governance` (candidate until inventory/approval)
- Prerequisites: R00
- Execution: Reconcile six historical repos, epics, tenant model, identity, secrets, geo data, PostgreSQL, client contracts and release gates; owner approve portfolio before issue expansion
- Acceptance: Approved epics, repository mapping, ADRs, MVP scope
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R13 — React design system and shell
- Repository: `goodlooks-web` (candidate until inventory/approval)
- Prerequisites: R12, R01D, R02
- Execution: Approve/provision repo; TypeScript/Vite, responsive navigation, accessible components, mocked API, storefront/admin boundaries
- Acceptance: Component tests, responsive/accessibility evidence
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R14 — Database baseline
- Repository: `goodlooks-database` (candidate until inventory/approval)
- Prerequisites: R12, R09
- Execution: Approve/provision; PostgreSQL schemas, tenant keys, migrations, reference geography and synthetic seed; preserve SQL Server compatibility plan
- Acceptance: Clean install, upgrade, tenant isolation and rollback/recovery
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R15 — API modular monolith foundation
- Repository: `goodlooks-platform-api` (candidate until inventory/approval)
- Prerequisites: R12, R08, R14, R10
- Execution: Approve/provision; Clean Architecture/CQRS, /api/v1, DI, health, OpenTelemetry, error contract, RabbitMQ only where approved
- Acceptance: API build, integration tests, OpenAPI and no direct client DB
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R16 — Disposable environment and CI
- Repository: `goodlooks-infrastructure` (candidate until inventory/approval)
- Prerequisites: R12, R09, R10
- Execution: Approve/provision; WSL Compose, PostgreSQL, RabbitMQ if required, secret injection, database deployment and API test gates
- Acceptance: Reproducible local/CI environment and negative gates Owner-approved GL-02 target: owned disposable synthetic fixtures, positive/negative/recovery; no unbuilt product dependency. See GOODLOOKS-DEPLOYMENT-DESIGN.md; see owner decisions.
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R17 — Identity and tenant entitlements
- Repository: `goodlooks-platform-api` (candidate until inventory/approval)
- Prerequisites: R15, R10
- Execution: Password/OTP and approved identity provider; CustomerAccount hierarchy, RBAC, tenant isolation, audit and rate limits
- Acceptance: Cross-tenant denial, token expiry, OTP abuse and authorization tests
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R18 — Authenticated storefront/admin and governed forms
- Repository: `goodlooks-web` (candidate until inventory/approval)
- Prerequisites: R13, R17
- Execution: Session handling, role navigation, reusable list/form/detail, CRUD actions and error states
- Acceptance: E.5 web acceptance, accessibility and authorization tests
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R19 — MAUI client foundation
- Repository: `goodlooks-mobile` (candidate until inventory/approval)
- Prerequisites: R12, R17
- Execution: Approve/provision; Android/iOS/Windows as applicable; secure token storage, shared API, native forms and navigation
- Acceptance: Platform build evidence and auth tests; unavailable platforms explicit
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R20 — WPF desktop foundation
- Repository: `goodlooks-desktop` (candidate until inventory/approval)
- Prerequisites: R12, R17
- Execution: Approve/provision; system-browser PKCE, collapsible DB-driven menu, tabs, unsaved changes, reusable governed forms
- Acceptance: E.5 desktop acceptance; duplicate tabs and unauthorized actions denied
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R21 — Catalogue and inventory vertical slice
- Repository: `goodlooks-platform-api` (candidate until inventory/approval)
- Prerequisites: R17, R18, R10
- Execution: Apply approved E.5 web governed forms gate; native foundations gated separately; products, variants, categories, images, stock, pricing, admin CRUD and public browse API; database changes coordinated with database owner
- Acceptance: Tenant-safe CRUD, inventory concurrency and catalogue consumer tests
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R22 — Catalogue storefront and admin
- Repository: `goodlooks-web` (candidate until inventory/approval)
- Prerequisites: R21
- Execution: Browse/search/filter, product detail, stock display, catalogue management
- Acceptance: Responsive end-to-end browse and authorized admin CRUD
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R23 — Cart and wishlist
- Repository: `goodlooks-platform-api` (candidate until inventory/approval)
- Prerequisites: R21, R10
- Execution: Persist customer cart, quantities, pricing recalculation, wishlist and stock validation
- Acceptance: Concurrent updates, invalid quantity and tenant isolation tests
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R24 — Shopping journey
- Repository: `goodlooks-web` (candidate until inventory/approval)
- Prerequisites: R22, R23
- Execution: Cart, wishlist, search and checkout preparation
- Acceptance: End-to-end browse-to-cart tests
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R25 — Checkout payments and orders
- Repository: `goodlooks-platform-api` (candidate until inventory/approval)
- Prerequisites: R23, R10
- Execution: Owner approve payment provider; server-side totals, idempotency, signed webhooks, order state and stock reservation
- Acceptance: Sandbox payment success/failure/replay, no live charges
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R26 — Checkout and order history
- Repository: `goodlooks-web` (candidate until inventory/approval)
- Prerequisites: R24, R25
- Execution: Address, delivery options, payment redirect, order confirmation and history
- Acceptance: Sandbox purchase and failure recovery E2E
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R27 — Fulfilment and support
- Repository: `goodlooks-platform-api` (candidate until inventory/approval)
- Prerequisites: R25, R10
- Execution: Shipping, notifications, returns/refunds, SignalR support chat; approve external providers
- Acceptance: State transitions, redaction, authorization and retry tests
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R28 — Mobile shopping journey
- Repository: `goodlooks-mobile` (candidate until inventory/approval)
- Prerequisites: R19, R21, R23, R25, R27
- Execution: Catalogue, cart, checkout, order history and support
- Acceptance: Device/platform E2E and secure storage evidence
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R29 — Desktop operational workflows
- Repository: `goodlooks-desktop` (candidate until inventory/approval)
- Prerequisites: R20, R21, R25, R27
- Execution: Catalogue, stock, orders, fulfilment and governed actions
- Acceptance: Role-based operational acceptance
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R30 — Web release acceptance
- Repository: `goodlooks-infrastructure` (candidate until inventory/approval)
- Prerequisites: R16, R26, R27, R31, R01
- Execution: Security, accessibility, load, backups/restore, observability, deployment and rollback; owner approve hosting/costs
- Acceptance: Staging E2E, recovery evidence and explicit production authorization Owner-approved GL-02 target: actual staging product journeys; fixtures insufficient. See GOODLOOKS-DEPLOYMENT-DESIGN.md; see owner decisions.
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

### R31 — Reusable product CI integration
- Repository: `devops` (candidate until inventory/approval)
- Prerequisites: R09, R10, R01
- Execution: Pin verified DbOps/TestOps packages; integrate reports and negative gates without circular bootstrap dependency
- Acceptance: Disposable DB/API CI positive/negative/recovery Owner-approved GL-02 target: owned disposable synthetic fixtures, positive/negative/recovery; no unbuilt product dependency. See GOODLOOKS-DEPLOYMENT-DESIGN.md; see owner decisions.
- State: UNVERIFIED; link approved issue, owner and exact evidence before execution.

## Completion
Business release is accepted only after owner-approved staging journey from sign-in through catalogue, cart, sandbox payment, order, fulfilment and support, with admin/mobile/desktop scope accepted, tenant isolation, restore and rollback demonstrated. Production release is a separate explicit approval. No implementation or repository creation authorized by this proposal.

## Executable task selection
Run `python3 scripts/resolve-goodlooks-tasks.py --test --agents 1` or `--agents 3`. Empty eligible list is expected while proposal is unapproved. Owner-approved updates must populate issue, owner, approvalEvidence and acceptance evidence; never use fixture values in live graph. Resolver validates structure and selects candidates only; it cannot authenticate evidence or atomically claim work. Recheck GitHub live state before acting.

## Mandatory reusable theme-driven UI
R13/R18/R19/R20 establish shared semantic design tokens and client-native reusable component libraries (React, MAUI, WPF). Support light/dark/system and validated brand overrides, persisted preference and fallback. Tokens cover colors, typography, spacing, radius, focus, breakpoints and motion. Use primitives, composed forms/tables/dialogs/notifications, responsive shells and governed entity list/form/detail templates. No duplicated controls or hardcoded feature styling. Feature milestones R22/R24/R26/R28/R29 must consume shared components; missing controls require reviewed library extension. R21 requires E.5 acceptance. Test theme switching, contrast, keyboard/focus, responsive sizes, loading/error states and reuse. Server-side authorization remains mandatory. Exact package boundaries and theme persistence require approved ADR; no new repo implied.

## Detailed commerce design
R00/R12 must reconcile [commerce design baseline](GOODLOOKS-COMMERCE-DESIGN.md) with original epic portfolio. Each domain must become approved child issues with universal feature contract and negative scenarios before implementation. This catalogue does not override owner-approved policies.

## Internationalization, regionalization and automated testing (owner direction)
All customer and administration clients must be localization-ready from first implementation. Externalize UI text, validation messages, notifications, CMS and catalogue translations; use stable resource keys, locale fallback, pluralization, interpolation, Unicode, RTL-ready layout and locale-aware accessibility. Persist language preference independently of market, tenant, brand and currency; allow explicit selection and safe defaults. No hardcoded English strings in feature UI except approved exceptions. Initial languages require owner approval; English/Hindi are candidates, not committed launch scope.
Market configuration controls supported currencies, tax rules, price lists, address/postal formats, shipping serviceability, payment methods, legal content, units, phone formats and regional availability. Use ISO currency codes, decimal amounts, explicit rounding and UTC instants with IANA time zones for display/business rules. Never infer tax jurisdiction from language or silently convert charged currency. Regional policies, exchange-rate source, residency and launch countries require approval. Multi-region commerce does not imply multi-region cloud deployment. Translate product content and SEO metadata; locale URLs, hreflang and canonical policy require approved design. Test missing translations, fallback, long strings, RTL, locale formatting, regional restrictions and cross-tenant isolation.
Backend: unit/component/provider integration tests remain mandatory; TestOps is the required black-box HTTP/API acceptance and regression runner for Good Look. R10 delivers its usable version before dependent API acceptance. TestOps suites cover auth, tenant denial, CRUD, validation, idempotency, concurrency, locale/market contracts and checkout failures; run against disposable seeded environments with redacted reports and nonzero failure exit. Do not replace unit tests with HTTP tests.
Web UI: Playwright is mandatory for React storefront/admin browser end-to-end tests. Verify compatible pinned version, browser binaries, licensing and CI resources before adoption. Use stable role/label locators, deterministic fixtures, isolated sessions, no arbitrary sleeps, traces/screenshots on failure with sensitive data redacted. Cover Chromium, Firefox and WebKit subject to approved CI matrix, mobile viewport, themes, locale/RTL, keyboard navigation, guest/auth shopping, sandbox checkout and admin permissions. Native MAUI/WPF require separate approved native automation; Playwright is not native desktop/mobile automation. CI must fail on required test failures, retain evidence and consolidate TestOps/Playwright results through DevOps; no real payments or production data.

## Mandatory responsive and localized component contracts
Every reusable primitive, composite control and page template must inherit locale, text direction, theme and responsive layout context; feature callers supply resource keys or explicitly localized content, not hardcoded strings. Localize placeholders, labels, tooltips, accessible names, validation, dialog actions, empty/loading/error states, table headers, pagination, sorting, search, date-picker calendar labels, number/currency formatting and notifications. Preserve user-entered data; use invariant API/storage contracts and locale-aware parsing with explicit validation. Locale changes update mounted controls without losing unsaved input, focus or selection; support fallback, pluralization, long translations, RTL logical layout and bidirectional mixed content. Responsive controls adapt to container/viewport using shared breakpoint tokens, flexible sizing and appropriate touch targets; no fixed desktop-only widths, clipped text or unintended horizontal page scrolling. Tables may use accessible bounded scrolling or card/priority-column layout; dialogs adapt to small screens; navigation collapses; forms reflow without changing logical tab order. WPF/MAUI use native adaptive layouts, not browser CSS. Proposed web test widths 320/375/768/1024/1440 CSS px plus zoom/reflow and orientation; approve exact matrix. Playwright tests component consumers across locale, direction, theme, viewport, keyboard and long text, including runtime language switch and unsaved input preservation. Native clients use approved native test equivalents. Component acceptance precedes feature adoption; missing capabilities require shared library extension, not page-level duplication.

## UI identity, typed values and reference data (proposed design)
R03/R12/R13: define deterministic hierarchical semantic control IDs from stable application/page/region/component/field keys, e.g. admin.product.edit.details.name. Generate DOM-safe IDs from scoped keys; use separate runtime instance suffix for repeated controls, stable row keys (not indexes or PII), detect collisions, preserve IDs across locale/theme/viewport changes. Never use random IDs for stable test selectors. Distinguish semantic control ID, DOM instance ID, translation resource key, Playwright locator and database entity ID. Prefer accessible role/name locators; use stable data-testid for ambiguous or locale-independent tests. Source-controlled typed registry is default for static controls; database stores only approved dynamic form definitions, translation overrides and preferences keyed by semantic ID, with versioning, fallback, tenant scope and audit. Do not persist every rendered DOM element. Validate ID syntax, collision, repeat instances, accessibility associations and stable locale/theme behavior. R03/R04 assess typed text/number/money/date/domain value objects and structured validation errors; approve contracts before generation, no unnecessary wrapper for every primitive. R14/R12 reconcile existing demographic reference data and value-object patterns through read-only legacy discovery; verify source provenance, license, freshness, schema and stable external codes before import. Shared geographic reference store, country/state/city/language/timezone hierarchy, localized labels, market configuration separate from geography, idempotent import and update evidence. No copying private legacy code/data into public repositories without explicit clearance. Exact legacy interfaces and source version remain discovery items.

## Canonical proposed system design entry point
Read [GOODLOOKS-SYSTEM-DESIGN.md](GOODLOOKS-SYSTEM-DESIGN.md) before task selection. R03 evaluates pragmatic Elegant Objects and decorator composition; R12 reconciles and approves product design. Existing governance and owner-approved ADRs take precedence. Missing detailed artifacts remain blockers for affected implementation.

Owner decisions: [GOODLOOKS-OWNER-DECISIONS.md](GOODLOOKS-OWNER-DECISIONS.md) supersedes conflicting proposed release and provider scope. Native release gates remain separate.


### R01D — Isolated development tooling readiness
- Prerequisites: none; owner authorization still required
- Acceptance: independently accepted exact tooling scope, compatibility, security and licensing evidence. No publication or production adoption.
