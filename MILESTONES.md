# Execution milestones
GitHub issues and verified CI are canonical. This sequence coordinates approved scope, not new architecture approval. Reconcile live issue state before execution. M01 is the current handover preparation; M02 may proceed independently. No product implementation until applicable mandatory gates pass.

| ID | Scope | Completion evidence |
|---|---|---|
| M01 | Project knowledge (#90) | Root skills and AGENTS discovery in initialized repositories, template/factory enforcement, cold-start test without chat history, current status/handover, agent ownership recorded. Empty repositories receive knowledge on approved initialization. |
| M02 | Mandatory foundation (Azesp/factory-sandbox#6, #42, #52) | Applicable mandatory acceptance criteria verified and closed; active tool suitability and license evidence; optional enhancements and private access deferred as approved. |
| M03 | Native Data Access (#82, #88) | Approved architecture, exact dependency suitability, SQL Server and PostgreSQL connectivity, parameters, transactions and positive/negative integration tests. |
| M04 | CodeGen (#80, #87) | Approved architecture, compiler suitability, typed binding and validation, diagnostics, packed consumer tests. May run alongside M03. |
| M05 | Generated repositories | Approved stored-procedure contracts, typed mapping, CRUD, alternate-key fetch and partial updates verified on both providers. |
| M06 | DbOps (#61) | Incremental deployment, live drift detection, audited overrides, recovery and real dual-provider acceptance. |
| M07 | TestOps (#60) | HTTP actions, assertions, cancellation, redacted reports and positive/negative execution. M06 and M07 may proceed concurrently when dependencies permit. |
| M08 | CI integration | Real database deployment and API testing in CI with consolidated evidence and negative gate validation. |

Forge discovery and approved independent work may proceed in parallel. No optional improvement blocks mandatory delivery. Each milestone can contain multiple PRs. Record exact issue/PR/CI links and remaining criteria; never mark complete on PR creation alone. Before starting Codex implementation, verify cross-repository write and CI capabilities and coordinate ownership with existing scheduled agent.

## Business roadmap proposal
Review [Good Look master roadmap](planning/GOODLOOKS-MASTER-ROADMAP.md) and [execution DAG](planning/goodlooks-execution-dag.json). Existing approved gates remain authoritative until owner accepts the reconciled plan. Do not start new implementation based on proposal alone.
