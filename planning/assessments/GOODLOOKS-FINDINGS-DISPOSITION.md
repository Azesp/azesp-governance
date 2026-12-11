# Codex findings disposition and closure register
Status: proposed dispositions, not owner approval. Assessment #128 merged preserving commits; #126 tracks closure. GL01 technical parity CI verified at 1bc43fde (48847897267/48847896871); GL02 changes at ebdb1eac (48848191664/48848191747 workflows success). Final combined head still requires validation.
| Finding | Disposition proposed | Gate / evidence remaining |
|---|---|---|
| GL01 | Retain existing proposed DAG edges; synchronize prose and negative tests | Owner accepts gate policy; final CI |
| GL02 | Accept synthetic fixture tooling gates R16/R31; actual product gates R15 onward/R30 | Owner accepts scope; executable fixtures later |
| GL03 | Reconcile existing public foundation evidence; private access deferred #125; independent cold-start demonstrated partially by #128 | #6, #42, #52, #90 remain open; applicable active pins and writer partition evidence required |
| GL04 | Keep existing client edges until portfolio recovered; propose React storefront/admin first release, MAUI/WPF separate release gates only if owner approves | R12 owner decision; no edge changes yet |
| GL05 | Canonical candidate goodlooks-platform-api; Abstractions and Attributes distinct candidate packages; Primitives initially local pilot, separate package only on evidence | R03 owner approves repository/package map; no provisioning |
| GL06 | Native ADO.NET only, PostgreSQL first product, SQL Server provider contract parity for reusable tools; no Dapper unless approved ADR | R03 provider matrix and routine contract; actual pinned consumer tests R06/R08 |
| GL07 | Progressive slice approval; tenant, permissions, money, transaction and idempotency contracts before affected feature | R12 portfolio and per-slice approval; no invented business rules |
| GL08 | Synthetic geography fixtures now; verify original dataset provenance/license/version/stable codes before import | R14 adoption gate; no dataset copied |
| GL09 | PostgreSQL license candidate policy addition only after exact package expression, official terms, transitive inventory and owner review | #42/#52 and R03; no allowlist change or version adoption |
| GL10 | Minimal semantic identifier pilot: native string, immutable value, Composite; text/number/decorator candidates only with real consumers | Owner approves pilot scope, test workload and benchmark; no public API yet |
| GL11 | Reuse behavior scenarios from legacy; no copying private code/data; per-capability rights and contract tests | R00 discovery and applicable adoption gates |
## Immediate owner decision packet
Approve or amend: (1) existing graph and fixture boundaries GL01/02; (2) package/repository mapping GL05; (3) native provider scope GL06; (4) pilot scope GL10; (5) release clients GL04. GL07/08/09/11 are staged adoption gates, not blanket authorization. Mandatory foundation #6/#42/#52/#90 evidence must still be reconciled; do not mark accepted from this document.
## Live issue readback
#6 open: SHA pins, positive/negative, artifacts, custom contract, private access, manual and consolidated reporting. Existing public evidence and private deferral require explicit acceptance reconciliation. #42 open: exact development tool license approvals separate from product dependencies. #52 open: active exact pins lifecycle/security/license/compatibility; optional tools nonblocking only per existing decisions. #90 open: repository knowledge and cold-start, ownership. #126 open: roadmap approval. No issue closed.
## Execution after approval
One governance coordinator reconciles evidence and decisions. Independent read-only checks may parallelize. Only approved tasks with accepted prerequisites, live issue, owner and evidence may be assigned. Preserve individual commits; regular merge only. No product code or repository provisioning authorized.

## Owner decision checkpoint
Owner approved GL01/02/04/05/10 direction and revised GL06 to require IDataSource. See ../GOODLOOKS-OWNER-DECISIONS.md. Technical acceptance remains gated.
