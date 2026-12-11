# Azesp / Good Look by Joey — system design baseline

Status: proposed, pending owner architecture approval and historical reconciliation. This is the canonical proposed design entry point, not implementation authorization. Existing approved governance takes precedence; stop on conflicts.

## 1. Objective and boundaries
Deliver a deployable jewellery commerce platform, not an endless framework project. Reuse Azesp engineering capabilities only where justified. Modular monolith initially; React storefront/admin, ASP.NET Core API, MAUI mobile and WPF desktop proposed. PostgreSQL first; preserve SQL Server portability where required. Native ADO.NET/stored procedures, no EF. Resolve historical Dapper and SDK decisions before implementation. No live payments, paid resources, production data or repository provisioning without approval.

## 2. Architecture and dependency rules
Presentation -> application contracts/use cases -> domain; infrastructure implements inward-facing contracts. Composition root wires dependencies. DTOs at boundaries, explicit mappings, no UI dependency in domain. Abstractions and Attributes contain minimal stable contracts; CodeGen generates bindings/diagnostics, Data Access handles provider execution, DbOps migrations/drift, TestOps HTTP acceptance, Forge scaffolding, DevOps CI evidence. No circular dependencies or speculative package dependencies. Exact repository/package graph is an R03 ADR. Use the execution DAG for milestone eligibility, not as a package dependency graph.

## 3. Object design
Evaluate pragmatic Elegant Objects under R03 before foundation implementation. Small behavioral interfaces, immutable values, constructor injection, composition, explicit I/O and cancellation. Decorator for meaningful orthogonal behavior; Composite for hierarchy, Strategy for market policies, Adapter for providers, Factory for creation, State for lifecycle, Specification for rules, Command for operations. DTOs/records/framework conventions allowed; no blanket primitive wrappers, mandatory inheritance or speculative generators. Decorators preserve contracts, errors, cancellation, lifetimes and thread safety; ordering explicit; retries only when safe/idempotent. Test each decorator and composition. Legacy IText/INumber definitions unverified; inspect read-only, no private source transfer. Prototype text, numbers, hierarchical IDs and localization; assess usability, allocation, performance, trimming/AOT where applicable. ADR required before adoption.

## 4. UI system
Shared semantic tokens for typography, colors, spacing, radius, motion, focus and breakpoints; light/dark/system/brand overrides. Client-native component libraries, not shared incompatible binaries. Primitives, composed controls, forms, grids, dialogs, navigation, entity list/edit/detail and adaptive layouts. All controls inherit locale, direction, theme and responsive context; localize labels, errors, placeholders, accessible names, options and pagination. Preserve unsaved input on locale changes. No duplicated controls or hardcoded feature styling. Stable semantic IDs generated from page/region/component/field scopes; separate DOM instance IDs, translation keys, test IDs and entity IDs. Static keys source-controlled; DB only for approved dynamic definitions/overrides/preferences, versioned and tenant scoped. Detect collisions, stable repeated keys, no PII. Playwright role/label first, stable test IDs where useful. WPF dynamic resources, MAUI resource dictionaries and React context/CSS tokens are proposed mechanisms.

## 5. Localization and market
Separate locale, market, currency, tenant and brand. Resource keys, fallback, pluralization, RTL, Unicode, regional formatting and translated catalogue/CMS/SEO. Market controls price lists, tax, address, shipping, payment and legal policies. Decimal money with currency and explicit rounding; UTC instants and IANA time zones. No assumed exchange rates or jurisdictions. Shared country/state/city/language/timezone reference data; inspect legacy JSON provenance, license, freshness, stable codes and idempotent imports. Geography distinct from market availability. Launch languages/markets and commercial policies require owner approval.

## 6. Business modules and data
CustomerAccount is proposed tenant/entitlement boundary with Organisation -> Business/Brand -> Store, reconcile historical approval. Identity, catalogue, pricing, inventory, cart, checkout, payments, orders, fulfilment, returns, support, content and notifications. Module owns writes; cross-module contracts explicit. Immutable purchase snapshots, stock ledger/reservations, payment and order state machines, idempotency keys, signed webhooks, transactional outbox where justified. Server authoritative totals and permissions. Define schema, constraints, indexes, transactions, migration/recovery and provider tests per approved issue. No live card data. See commerce design for domain scenarios.

## 7. API and security
Versioned contracts, structured error codes, validation, bounded paging, concurrency tokens where needed, correlation IDs. Password/OTP policies, secure sessions, rate limits, WPF system-browser PKCE, no ROPC. Server-side tenant/role/entitlement checks, CSRF/XSS/injection protection, safe uploads, secret handling, redacted logs, audit and retention. Threat model and permission matrix before feature delivery. Public repos contain synthetic fixtures only.

## 8. Runtime and operations
WSL Ubuntu for Linux-compatible services and project-scoped disposable environments; WPF native Windows. RabbitMQ/outbox adoption requires approved use case. OpenTelemetry, health/readiness, bounded retry, backup/restore, rollback and cost review. Multi-market commerce does not imply multi-region hosting. Hosting, SLOs, capacity and production topology require ADR and owner approval.

## 9. Verification and delivery
Unit/component/integration tests plus mandatory TestOps black-box API acceptance and Playwright React browser acceptance. Native UI automation separately approved. Locale/theme/RTL/responsive, accessibility, negative permissions, concurrency, payment recovery and migration failure cases. Pin compatible tools after license/version review. DevOps consolidates exact-head evidence; required failures block merge. No production data or live payment in tests. TestOps readiness gates dependent API acceptance. DbOps validates disposable migrations. Document actual commands, fixtures and evidence.

## 10. Agent execution protocol
Read AGENTS, this document, roadmap, commerce design, task cards, DAG, repository knowledge and applicable ADRs. Verify approved issue, accepted dependencies, live ownership, branch and CI; one writer per repository. Missing contracts or conflicts -> stop and record decision needed. Specify persona, route, components, API, schema/procedures, permission, failure states, concurrency, telemetry and tests before coding. Small cohesive PR, exact-head CI, review/authorization per governance, postmerge evidence and handover. Do not invent requirements, silently change architecture or claim acceptance without evidence.

## 11. Required design artifacts before implementation
R00 historical reconciliation; R03 shared contracts and object design ADRs; R12 approved epic portfolio, module boundaries, deployment/context diagrams, API catalogue, ERD/data ownership, role matrix, screen catalogue, localization and market policy, threat model, SLOs and test strategy. Detailed artifacts are pending, not implied complete by this baseline. Each approved feature issue links its applicable artifacts and test cases.

## 12. Companion documents
- [Master roadmap](GOODLOOKS-MASTER-ROADMAP.md)
- [Commerce design](GOODLOOKS-COMMERCE-DESIGN.md)
- [Task cards](GOODLOOKS-TASK-CARDS.md)
- [Execution graph](goodlooks-execution-dag.json)

Change control: update this baseline and affected ADRs/cards/DAG together; owner approval for material architectural or business changes. Record exceptions and evidence.

## Detailed design entry points
- [Design index](GOODLOOKS-DESIGN-INDEX.md)
- [Foundation design](GOODLOOKS-FOUNDATION-DESIGN.md)
- [UI component and identity design](GOODLOOKS-UI-COMPONENT-DESIGN.md)

## Owner decision checkpoint
Owner-approved React-first release; native clients separate gates. IDataSource is the native ADO.NET boundary. See owner decisions.
