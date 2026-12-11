# Good Look by Joey — detailed commerce design baseline

PROPOSED, not implementation authorization. Map to R00/R12 and original epic portfolio before approval. All policies (tax, returns, payment, COD, guest checkout, providers, hosting) require owner decisions; do not invent commercial or legal rules. PostgreSQL first; native SQL/stored procedures, no EF; modular monolith; tenant boundary CustomerAccount. Use synthetic data only.

## Universal feature contract
Every child issue must specify persona, permission, tenant scope, route, component reuse, request/response schema, validation, database migration/procedure, transaction/concurrency, idempotency where relevant, audit/telemetry, loading/empty/error/offline states, responsive/accessibility, positive/negative tests and exact acceptance evidence. If not applicable explain why. API is authoritative; never trust client totals or role checks. No implementation until approved issue, architecture and dependency gates. Each domain below is a discovery checklist, not a claim of approved behavior.

## C01 — Storefront shell
Milestones: R13,R22.

Functional design: Responsive header, announcement bar, logo, search autocomplete, category navigation, account, wishlist, cart badge, mobile drawer, breadcrumbs, footer, legal links, cookie preferences; home hero, curated collections, new arrivals, best sellers, recently viewed.

Required negative and acceptance scenarios: Keyboard navigation, empty search, slow network, image fallback, mobile touch targets.

Before implementation: enumerate child issues, exact routes, contracts, storage, permissions, policy decisions and test fixtures; obtain owner approval.

## C02 — Catalogue
Milestones: R21,R22.

Functional design: Category hierarchy, collections, tags, SKU, variants, metal finish, plating, stone, dimensions, weight, care, material disclosures, images/video, alt text, price/MRP, tax class, stock, publication schedule, SEO slug, related products; filter/sort/paging and shareable URLs.

Required negative and acceptance scenarios: Unique SKU/slug, unpublished inaccessible, variant-specific stock and price, invalid filters, image failures.

Before implementation: enumerate child issues, exact routes, contracts, storage, permissions, policy decisions and test fixtures; obtain owner approval.

## C03 — Search and discovery
Milestones: R22.

Functional design: Keyword normalization, synonyms, suggestions, facets, relevance, typo handling, no-result suggestions, recently viewed, merchandising rules.

Required negative and acceptance scenarios: Tenant-safe results, unpublished exclusion, bounded queries, accessible suggestions.

Before implementation: enumerate child issues, exact routes, contracts, storage, permissions, policy decisions and test fixtures; obtain owner approval.

## C04 — Identity and profile
Milestones: R17,R18.

Functional design: Guest browsing, registration, password/OTP, verification, reset, session revocation, account profile, address book, consent, account deletion request, role/tenant selection.

Required negative and acceptance scenarios: OTP expiry/replay/rate limits, enumeration resistance, cross-tenant denial, secure cookies, no ROPC.

Before implementation: enumerate child issues, exact routes, contracts, storage, permissions, policy decisions and test fixtures; obtain owner approval.

## C05 — Cart and wishlist
Milestones: R23,R24.

Functional design: Guest cart, login merge, variant selection, quantity limits, remove/save for later, wishlist, totals, shipping estimate, coupon entry, stock and price revalidation.

Required negative and acceptance scenarios: Concurrent updates, stale prices, out-of-stock, duplicate merge, invalid coupon, server authoritative totals.

Before implementation: enumerate child issues, exact routes, contracts, storage, permissions, policy decisions and test fixtures; obtain owner approval.

## C06 — Pricing and promotions
Milestones: R21,R23,R25.

Functional design: Currency INR initially, decimal money, MRP/sale price, tax-inclusive display policy, coupon validity, minimum spend, usage limits, stacking rules, rounding, promotion audit.

Required negative and acceptance scenarios: Boundary dates/time zones, concurrent coupon redemption, refund allocation, no negative totals.

Before implementation: enumerate child issues, exact routes, contracts, storage, permissions, policy decisions and test fixtures; obtain owner approval.

## C07 — Checkout
Milestones: R25,R26.

Functional design: Guest checkout policy, contact, address, PIN code serviceability, shipping method, order summary, consent, payment selection, review, confirmation, retry/resume.

Required negative and acceptance scenarios: Double submit, stale stock, invalid address, payment timeout, back navigation, accessible errors.

Before implementation: enumerate child issues, exact routes, contracts, storage, permissions, policy decisions and test fixtures; obtain owner approval.

## C08 — Payments
Milestones: R25.

Functional design: Provider adapter, sandbox first, hosted checkout, signed webhook, idempotency, reconciliation, payment pending/success/failure, refunds, partial refunds, COD only if approved.

Required negative and acceptance scenarios: Replay/out-of-order events, signature failure, duplicate charge prevention, no card storage, no live charges.

Before implementation: enumerate child issues, exact routes, contracts, storage, permissions, policy decisions and test fixtures; obtain owner approval.

## C09 — Orders
Milestones: R25,R26,R27.

Functional design: Order number, immutable purchase snapshot, state machine, history, invoice, cancellation, split fulfilment policy, status tracking, customer/admin views.

Required negative and acceptance scenarios: Unauthorized order access, invalid transition, duplicate events, payment/order reconciliation.

Before implementation: enumerate child issues, exact routes, contracts, storage, permissions, policy decisions and test fixtures; obtain owner approval.

## C10 — Inventory
Milestones: R21,R25,R27.

Functional design: SKU stock ledger, available/reserved/on-hand, reservation expiry, adjustments, low stock, stock movements, store allocation, return inspection.

Required negative and acceptance scenarios: Concurrent last-item purchase, release on failed payment, no negative stock, audit.

Before implementation: enumerate child issues, exact routes, contracts, storage, permissions, policy decisions and test fixtures; obtain owner approval.

## C11 — Shipping and returns
Milestones: R27.

Functional design: Serviceability, shipping quotes, tracking, carrier adapter, dispatch, delivery, failed delivery, return request, eligibility window, reason, inspection, refund/exchange policy.

Required negative and acceptance scenarios: Duplicate tracking events, partial return, lost parcel, provider outage, policy boundaries.

Before implementation: enumerate child issues, exact routes, contracts, storage, permissions, policy decisions and test fixtures; obtain owner approval.

## C12 — Customer support
Milestones: R27.

Functional design: Contact form, FAQ, support tickets, order-linked conversation, notification preferences, optional SignalR chat, escalation and moderation.

Required negative and acceptance scenarios: Access control, spam limits, redaction, delivery retries.

Before implementation: enumerate child issues, exact routes, contracts, storage, permissions, policy decisions and test fixtures; obtain owner approval.

## C13 — Admin and desktop
Milestones: R18,R20,R29.

Functional design: Role dashboard, catalogue editor, bulk import/export preview, inventory adjustments, order queues, returns, promotion management, users/roles, store/brand settings, audit log, configurable navigation, tabs, unsaved changes.

Required negative and acceptance scenarios: Server permission checks, CSV injection protection, invalid import rows, audit, destructive confirmation.

Before implementation: enumerate child issues, exact routes, contracts, storage, permissions, policy decisions and test fixtures; obtain owner approval.

## C14 — Content and marketing
Milestones: R22,R29.

Functional design: CMS banners, collections, landing pages, SEO metadata, sitemap, robots, canonical URLs, structured product data, social sharing, consent-aware analytics, newsletter opt-in.

Required negative and acceptance scenarios: Draft preview authorization, sanitized content, broken links, no tracking before required consent.

Before implementation: enumerate child issues, exact routes, contracts, storage, permissions, policy decisions and test fixtures; obtain owner approval.

## C15 — Notifications
Milestones: R17,R27.

Functional design: Email/SMS templates, OTP, order/payment/shipping/return events, locale, outbox, retry, dead-letter, opt-out for marketing.

Required negative and acceptance scenarios: Duplicate event, provider outage, no secrets/OTP in logs, transactional vs marketing distinction.

Before implementation: enumerate child issues, exact routes, contracts, storage, permissions, policy decisions and test fixtures; obtain owner approval.

## C16 — Design system
Milestones: R13,R18,R19,R20.

Functional design: Semantic tokens, brand/light/dark/system themes, typography, spacing, responsive grids, primitives, composed controls, form schema, data grids, dialogs, loading/empty/error/offline states, accessibility, component examples.

Required negative and acceptance scenarios: Theme contrast, keyboard/focus, screen reader, reduced motion, mobile widths, reuse and no hardcoded feature styling.

Before implementation: enumerate child issues, exact routes, contracts, storage, permissions, policy decisions and test fixtures; obtain owner approval.

## C17 — Platform security
Milestones: R14,R15,R17,R30.

Functional design: Tenant isolation, RBAC/entitlements, secrets, CSRF/XSS/SQL injection defenses, CSP, upload validation, audit, privacy retention, backups, rate limits, dependency scanning.

Required negative and acceptance scenarios: Cross-tenant tests, malicious uploads, injection, token revocation, restore drill, no real PII in public repos.

Before implementation: enumerate child issues, exact routes, contracts, storage, permissions, policy decisions and test fixtures; obtain owner approval.

## C18 — Operations and reliability
Milestones: R16,R30,R31.

Functional design: WSL disposable environment, migrations, CI gates, OpenTelemetry, correlation IDs, health/readiness, alerts, queues, retry/backoff, backup/restore, rollback, performance budgets, cost review.

Required negative and acceptance scenarios: Cold start, failed migration, provider outage, load tests, restore and rollback, no paid resources without approval.

Before implementation: enumerate child issues, exact routes, contracts, storage, permissions, policy decisions and test fixtures; obtain owner approval.

## C19 — Mobile experience
Milestones: R19,R28.

Functional design: MAUI navigation, secure storage, deep links, product browse, cart, checkout, orders, push permission, offline read cache policy, platform-specific accessibility.

Required negative and acceptance scenarios: Expired token, offline/online transition, duplicate submit, device builds and explicit unsupported targets.

Before implementation: enumerate child issues, exact routes, contracts, storage, permissions, policy decisions and test fixtures; obtain owner approval.

## Release journey
Guest browse → variant → cart → sign-in/guest policy → serviceable address → server-priced checkout → sandbox payment → order confirmation → admin fulfilment → tracking → return/refund → reconciliation. Test failure/recovery at each boundary, across tenant and role. No live payment or production release without explicit approval.

## Internationalization, regionalization and automated testing (owner direction)
All customer and administration clients must be localization-ready from first implementation. Externalize UI text, validation messages, notifications, CMS and catalogue translations; use stable resource keys, locale fallback, pluralization, interpolation, Unicode, RTL-ready layout and locale-aware accessibility. Persist language preference independently of market, tenant, brand and currency; allow explicit selection and safe defaults. No hardcoded English strings in feature UI except approved exceptions. Initial languages require owner approval; English/Hindi are candidates, not committed launch scope.
Market configuration controls supported currencies, tax rules, price lists, address/postal formats, shipping serviceability, payment methods, legal content, units, phone formats and regional availability. Use ISO currency codes, decimal amounts, explicit rounding and UTC instants with IANA time zones for display/business rules. Never infer tax jurisdiction from language or silently convert charged currency. Regional policies, exchange-rate source, residency and launch countries require approval. Multi-region commerce does not imply multi-region cloud deployment. Translate product content and SEO metadata; locale URLs, hreflang and canonical policy require approved design. Test missing translations, fallback, long strings, RTL, locale formatting, regional restrictions and cross-tenant isolation.
Backend: unit/component/provider integration tests remain mandatory; TestOps is the required black-box HTTP/API acceptance and regression runner for Good Look. R10 delivers its usable version before dependent API acceptance. TestOps suites cover auth, tenant denial, CRUD, validation, idempotency, concurrency, locale/market contracts and checkout failures; run against disposable seeded environments with redacted reports and nonzero failure exit. Do not replace unit tests with HTTP tests.
Web UI: Playwright is mandatory for React storefront/admin browser end-to-end tests. Verify compatible pinned version, browser binaries, licensing and CI resources before adoption. Use stable role/label locators, deterministic fixtures, isolated sessions, no arbitrary sleeps, traces/screenshots on failure with sensitive data redacted. Cover Chromium, Firefox and WebKit subject to approved CI matrix, mobile viewport, themes, locale/RTL, keyboard navigation, guest/auth shopping, sandbox checkout and admin permissions. Native MAUI/WPF require separate approved native automation; Playwright is not native desktop/mobile automation. CI must fail on required test failures, retain evidence and consolidate TestOps/Playwright results through DevOps; no real payments or production data.

## Mandatory responsive and localized component contracts
Every reusable primitive, composite control and page template must inherit locale, text direction, theme and responsive layout context; feature callers supply resource keys or explicitly localized content, not hardcoded strings. Localize placeholders, labels, tooltips, accessible names, validation, dialog actions, empty/loading/error states, table headers, pagination, sorting, search, date-picker calendar labels, number/currency formatting and notifications. Preserve user-entered data; use invariant API/storage contracts and locale-aware parsing with explicit validation. Locale changes update mounted controls without losing unsaved input, focus or selection; support fallback, pluralization, long translations, RTL logical layout and bidirectional mixed content. Responsive controls adapt to container/viewport using shared breakpoint tokens, flexible sizing and appropriate touch targets; no fixed desktop-only widths, clipped text or unintended horizontal page scrolling. Tables may use accessible bounded scrolling or card/priority-column layout; dialogs adapt to small screens; navigation collapses; forms reflow without changing logical tab order. WPF/MAUI use native adaptive layouts, not browser CSS. Proposed web test widths 320/375/768/1024/1440 CSS px plus zoom/reflow and orientation; approve exact matrix. Playwright tests component consumers across locale, direction, theme, viewport, keyboard and long text, including runtime language switch and unsaved input preservation. Native clients use approved native test equivalents. Component acceptance precedes feature adoption; missing capabilities require shared library extension, not page-level duplication.
