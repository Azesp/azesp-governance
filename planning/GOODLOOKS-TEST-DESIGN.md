# Verification catalogue
Proposed minimum suite; every case linked to approved feature issue, fixture, expected result and evidence. Unit tests for domain/patterns; provider integration for SQL/transactions; DbOps migrations; TestOps HTTP black-box; Playwright React UI; native UI tools separately approved.
| ID | Scenario | Required evidence |
|---|---|---|
| T01 | Invalid/expired/replayed OTP | TestOps denial, no session |
| T02 | Cross-tenant resource access | TestOps denial and DB constraint test |
| T03 | Concurrent last-item purchase | Integration + TestOps, no oversell |
| T04 | Stale price/coupon | TestOps recalculation, Playwright notification |
| T05 | Duplicate checkout submit | TestOps one logical order |
| T06 | Duplicate/out-of-order webhook | Integration + TestOps reconciliation |
| T07 | Payment timeout/recovery | Sandbox TestOps + Playwright |
| T08 | Partial return/refund limit | Domain + integration + TestOps |
| T09 | Locale switch with dirty form | Playwright preserved input/focus |
| T10 | RTL/long text/theme/mobile | Playwright responsive/accessibility evidence |
| T11 | Repeated control IDs | Component + Playwright uniqueness/stability |
| T12 | Country/state dependent selector | TestOps + Playwright stale response handling |
| T13 | Unauthorized admin action | TestOps deny + Playwright route/control |
| T14 | Migration failure/drift | DbOps negative gate and recovery |
| T15 | Outbox duplicate/crash | Integration recovery |
| T16 | Missing translation/cache update | Unit + TestOps + Playwright |
| T17 | Backup restore | Disposable operational drill |
| T18 | Required test intentionally fails | CI nonzero gate, consolidated evidence |
Use deterministic seeded data, isolated sessions, role/label locators then stable test IDs, no arbitrary sleeps. Browser/version matrix approved after compatibility review; proposed Chromium/Firefox/WebKit and mobile viewports. Redact traces/screenshots/logs. No live charges. Report counts, duration, exact head, failed cases and artifacts through DevOps. Do not treat skipped required tests as pass.
