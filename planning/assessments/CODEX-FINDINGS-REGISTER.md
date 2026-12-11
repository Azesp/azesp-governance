# Codex findings register

Assessment of [Azesp/azesp-governance `6a219f0cbb49e7d9710755e02bca791eee1320e7`](https://github.com/Azesp/azesp-governance/commit/6a219f0cbb49e7d9710755e02bca791eee1320e7) for [#126](https://github.com/Azesp/azesp-governance/issues/126) and [PR #127](https://github.com/Azesp/azesp-governance/pull/127). References are pinned to the assessed commit or the identified upstream revision. Legacy implementation evidence is summarized against the public governance audit.

## GL-01 — Milestone dependency drift

- **Severity and classification** — Blocker · execution consistency
- **Observed evidence** — Both prose sources omit direct R10 edges at R15, R17, R21, R23, R25 and R27, and R31 at R30. The R10 edge at R15 and the R31 edge at R30 change eligibility. The other R10 edges are already transitive through R15.
- **Expected behavior** — One set of prerequisites governs task selection and human handover.
- **Impact** — An agent following a card can start API or release work before required acceptance.
- **Recommended resolution** — Present the existing JSON edges for owner disposition. After disposition, synchronize the roadmap and cards and add a CI agreement check.
- **Affected milestones** — R10, R15, R17, R21, R23, R25, R27, R30, R31
- **Owner approval required** — Yes for gate disposition. Synchronization can follow the accepted decisions.
- **Acceptance criteria** — All 32 task prerequisite sets agree. Negative fixtures with R10 pending for R15 and R31 pending for R30 reject selection.
- **Resolution status** — Open · parity repair proposed
- **Repository, file, lines and revision** — [planning/goodlooks-execution-dag.json:239-249](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/goodlooks-execution-dag.json#L239-L249) · [planning/goodlooks-execution-dag.json:489-505](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/goodlooks-execution-dag.json#L489-L505) · [planning/GOODLOOKS-MASTER-ROADMAP.md:126-131](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-MASTER-ROADMAP.md#L126-L131) · [planning/GOODLOOKS-TASK-CARDS.md:170-178](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-TASK-CARDS.md#L170-L178) · [planning/GOODLOOKS-TASK-CARDS.md:335-344](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-TASK-CARDS.md#L335-L344)

## GL-02 — Acceptance targets for early CI milestones

- **Severity and classification** — Blocker · dependency and verification
- **Observed evidence** — R16 and R31 can be reached before the product API or web shell. Their gates refer to API and browser evidence without identifying the fixture or product target.
- **Expected behavior** — Each acceptance gate names a test target and runs after that target is available.
- **Impact** — A task may wait on a service outside its graph or satisfy a product gate with fixture-only evidence.
- **Recommended resolution** — Assign disposable fixture acceptance to tooling bootstrap. Put product-specific checks on the relevant consumer milestones or link an explicit producer dependency after agreement.
- **Affected milestones** — R13, R15, R16, R30, R31
- **Owner approval required** — Yes for acceptance scope and any edge changes.
- **Acceptance criteria** — Each gate names target, fixture or product owner, executable suite, prerequisite, and expected positive and negative evidence. Updated graph is acyclic.
- **Resolution status** — Open · fixture boundary proposed
- **Repository, file, lines and revision** — [planning/goodlooks-execution-dag.json:257-267](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/goodlooks-execution-dag.json#L257-L267) · [planning/goodlooks-execution-dag.json:509-517](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/goodlooks-execution-dag.json#L509-L517) · [planning/GOODLOOKS-DEPLOYMENT-DESIGN.md:2-4](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-DEPLOYMENT-DESIGN.md#L2-L4)

## GL-03 — Foundation evidence and writer handover

- **Severity and classification** — Blocker · governance and authorization
- **Observed evidence** — Sandbox #6 and governance #42, #52, #90 and #126 were open at review. The roots R00, R01 and R02 share governance. The resolver consumes declared state and evidence rather than consulting live issue ownership.
- **Expected behavior** — Foundation acceptance, cold start, ownership and task authorization have independently verifiable evidence.
- **Impact** — Parallel review can collect evidence immediately, while parallel writes or implementation could begin before acceptance or collide.
- **Recommended resolution** — Have one coordinator assemble the three evidence streams and record the owner disposition and writer partition in the linked issues.
- **Affected milestones** — R00, R01, R02, R04, R05, R13
- **Owner approval required** — Yes for gate acceptance and ownership handover.
- **Acceptance criteria** — Applicable Sandbox #6 criteria and active-tool reviews have exact evidence, and #90 records validated cold start and authorized writer scope. Approved tasks carry live issue, owner and approval links.
- **Resolution status** — Open · review complete, gates pending
- **Repository, file, lines and revision** — [MILESTONES.md:4-17](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/MILESTONES.md#L4-L17) · [planning/GOODLOOKS-INITIAL-CLOSURE.md:9-12](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-INITIAL-CLOSURE.md#L9-L12) · [planning/goodlooks-execution-dag.json:7-43](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/goodlooks-execution-dag.json#L7-L43)

## GL-04 — First-release clients and E.5 scope

- **Severity and classification** — High · product scope
- **Observed evidence** — R21 depends on the React, MAUI and WPF foundations. R30 depends on all three client journeys. The reconciled release portfolio and web/WPF admin split are pending.
- **Expected behavior** — E.5 and release gates reflect the approved client and workflow scope with measurable evidence.
- **Impact** — Missing native or operational tooling can block catalogue and release under the current graph.
- **Recommended resolution** — Recover the portfolio and confirm E.5, supported native targets, mandatory journeys and admin responsibilities. Keep the current edges pending disposition.
- **Affected milestones** — R12, R18, R19, R20, R21, R28, R29, R30
- **Owner approval required** — Yes.
- **Acceptance criteria** — An approved portfolio maps clients and workflows to E.5 and release tests. Any amended gates appear in all three planning artifacts.
- **Resolution status** — Open · owner decision
- **Repository, file, lines and revision** — [planning/goodlooks-execution-dag.json:338-353](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/goodlooks-execution-dag.json#L338-L353) · [planning/goodlooks-execution-dag.json:489-505](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/goodlooks-execution-dag.json#L489-L505) · [planning/GOODLOOKS-MASTER-ROADMAP.md:251-252](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-MASTER-ROADMAP.md#L251-L252)

## GL-05 — Repository and package ownership

- **Severity and classification** — High · architecture and inventory
- **Observed evidence** — The catalogue names goodlooks-api and the DAG uses goodlooks-platform-api. Separate attributes and abstractions are assumed by the DAG, while the compile-time and primitive package boundaries remain proposals. Direct lookups for the candidate destinations returned 404 in the review connection.
- **Expected behavior** — Each milestone points to a confirmed, authorized destination and each shared package has a real consumer.
- **Impact** — Competing names and speculative packages can create duplicate repos, publishing overhead and artificial dependency edges.
- **Recommended resolution** — Approve one repository/package map. Establish the first consumers and version boundaries before deciding on a standalone metadata or primitives package and a CodeGen dependency for tools.
- **Affected milestones** — R03–R07, R10–R13, R15
- **Owner approval required** — Yes.
- **Acceptance criteria** — Map ties each approved destination to owner, visibility, package, first consumer and acceptance evidence. Provisioning, if required, has its own authorization.
- **Resolution status** — Open · owner decision
- **Repository, file, lines and revision** — [planning/REPOSITORY-CATALOGUE.md:24-31](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/REPOSITORY-CATALOGUE.md#L24-L31) · [planning/goodlooks-execution-dag.json:60-88](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/goodlooks-execution-dag.json#L60-L88) · [planning/goodlooks-execution-dag.json:239-249](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/goodlooks-execution-dag.json#L239-L249) · [planning/GOODLOOKS-PACKAGE-CONTRACTS.md:1-8](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-PACKAGE-CONTRACTS.md#L1-L8) · [planning/GOODLOOKS-INITIAL-CLOSURE.md:3-4](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-INITIAL-CLOSURE.md#L3-L4)

## GL-06 — Database provider and routine contracts

- **Severity and classification** — Blocker · shared contract
- **Observed evidence** — Native-only ADO.NET differs from the historical Dapper allowance. PostgreSQL is first while SQL Server parity scope and concrete provider routine signatures remain unresolved.
- **Expected behavior** — The provider ADR and first consuming slice set the execution and transaction semantics and engine matrix.
- **Impact** — Generated repositories may encode wrong result, null, cancellation or rollback behavior.
- **Recommended resolution** — Decide Dapper scope and provider parity. Set parameter types and presence, result cardinality, transaction ownership, disposal, cancellation, error mapping and generator/runtime boundaries.
- **Affected milestones** — R03, R06, R07, R08, R09, R14, R15
- **Owner approval required** — Yes.
- **Acceptance criteria** — Approved ADR and packed consumer test cover one real routine contract, including success, omitted versus null, error, cancellation and rollback on the approved engine matrix.
- **Resolution status** — Open · owner decision
- **Repository, file, lines and revision** — [planning/GOODLOOKS-MASTER-ROADMAP.md:5-6](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-MASTER-ROADMAP.md#L5-L6) · [planning/GOODLOOKS-FOUNDATION-DESIGN.md:3-6](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-FOUNDATION-DESIGN.md#L3-L6) · [planning/GOODLOOKS-DATABASE-CONTRACTS.md:2-10](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-DATABASE-CONTRACTS.md#L2-L10)

## GL-07 — Product boundary and business contracts

- **Severity and classification** — Blocker · product and data contracts
- **Observed evidence** — The tenant model, route catalogues and initial physical contracts are proposals. Historical portfolio, session/permission rules, module writes, and checkout policy and state transitions require reconciliation.
- **Expected behavior** — Each accepted slice defines its API, authorized actor and tenant, database ownership and behavioral acceptance.
- **Impact** — Product code could institutionalize unapproved tenant, money, session or checkout semantics.
- **Recommended resolution** — Close the historical portfolio, then approve contracts per slice. Decide markets, currency and rounding, tax, guest checkout, payment/shipping and returns before affected delivery. Specify checkout replay, reservation and payment boundaries before R25.
- **Affected milestones** — R00, R12, R14, R15, R17, R21, R23, R25–R27
- **Owner approval required** — Yes.
- **Acceptance criteria** — Owner-approved slice issues link API examples, permission assertions, tenant constraints, transaction contract and positive/negative fixtures. Checkout tests cover replay, concurrency and provider outcomes.
- **Resolution status** — Open · owner decision
- **Repository, file, lines and revision** — [planning/GOODLOOKS-SYSTEM-DESIGN.md:18-24](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-SYSTEM-DESIGN.md#L18-L24) · [planning/GOODLOOKS-SYSTEM-DESIGN.md:35-36](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-SYSTEM-DESIGN.md#L35-L36) · [planning/GOODLOOKS-API-DESIGN.md:2-8](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-API-DESIGN.md#L2-L8) · [planning/GOODLOOKS-DATABASE-CONTRACTS.md:5-10](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-DATABASE-CONTRACTS.md#L5-L10)

## GL-08 — Geographic reference data provenance

- **Severity and classification** — High · data licensing and integrity
- **Observed evidence** — Legacy evidence shows geographic and language reference assets. Source provenance, redistribution terms, freshness and stable identifiers remain unverified.
- **Expected behavior** — Each imported dataset has traceable rights, stable codes and repeatable versioned loading.
- **Impact** — Import could expose restricted data or repoint existing geographic references on refresh.
- **Recommended resolution** — Use synthetic fixtures for contract tests. Establish the import source, version and rights, validate asset selection and define update ownership, stale-code handling and locale-independent identity.
- **Affected milestones** — R00, R12, R14
- **Owner approval required** — Yes before adopting a dataset.
- **Acceptance criteria** — Recorded provenance and redistribution terms, stable-code policy, and repeated imports with unchanged and updated snapshots demonstrate idempotence and reference stability.
- **Resolution status** — Open · provenance pending
- **Repository, file, lines and revision** — [planning/GOODLOOKS-INITIAL-CLOSURE.md:5-6](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-INITIAL-CLOSURE.md#L5-L6) · [planning/GOODLOOKS-MASTER-ROADMAP.md:266-267](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-MASTER-ROADMAP.md#L266-L267) · [planning/GOODLOOKS-SYSTEM-DESIGN.md:17-18](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-SYSTEM-DESIGN.md#L17-L18)

## GL-09 — Dependency pin compatibility and Npgsql policy

- **Severity and classification** — Blocker · suitability and licensing
- **Observed evidence** — The inspected Npgsql tag uses the PostgreSQL License, absent from the fail-closed allowlist. Legacy target and dependency pins differ from Azesp's .NET 10 direction. No product dependency restore or runtime matrix was executed.
- **Expected behavior** — Selected packages and transitive assets meet exact-version compatibility and license policy.
- **Impact** — A provider restore might succeed while license enforcement rejects adoption. Unverified runtime pins can fail at build or deployment.
- **Recommended resolution** — Obtain the exact selected NuGet license expression and SBOM, an approved policy disposition, and restore/build/integration evidence for the approved SDK, database, generator and browser matrix.
- **Affected milestones** — R01, R03, R06, R07, R10, R13, R14, R19, R20, R31
- **Owner approval required** — Yes for policy disposition and version selection under governance.
- **Acceptance criteria** — Pinned matrix includes upstream evidence and resolved dependency/license inventory. Applicable clean fixtures pass and negative license fixtures reject unapproved inputs.
- **Resolution status** — Open · selected pins and disposition pending
- **Repository, file, lines and revision** — [planning/GOODLOOKS-PACKAGE-CONTRACTS.md:7-8](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-PACKAGE-CONTRACTS.md#L7-L8) · [Azesp/devops reporting/license-policy.json:2–11](https://github.com/Azesp/devops/blob/68b1c0c4b481e037238cd6eedd9645995c3da80d/reporting/license-policy.json#L2-L11) · [Npgsql v8.0.9 LICENSE:1–14](https://github.com/npgsql/npgsql/blob/v8.0.9/LICENSE#L1-L14) · [Azesp/devops global.json:1–4](https://github.com/Azesp/devops/blob/68b1c0c4b481e037238cd6eedd9645995c3da80d/global.json#L1-L4)

## GL-10 — Speculative primitive abstractions

- **Severity and classification** — Medium · simplicity and reuse
- **Observed evidence** — The primitive proposal includes overlapping generic and specialized abstractions. Accessible default-branch evidence did not verify legacy IText or INumber signatures.
- **Expected behavior** — A shared primitive exists only when a proven invariant or variability and declared consumers justify it.
- **Impact** — Premature interfaces add package dependencies, object allocation and debugging work.
- **Recommended resolution** — Compare a local semantic identifier value against a string baseline and a Composite. Defer generic wrappers and generated composition pending evidence.
- **Affected milestones** — R03, R04, R13
- **Owner approval required** — Yes for pilot behavior and shared API adoption.
- **Acceptance criteria** — Owner agrees pilot semantics and workload. Three equivalent implementations pass tests and report allocation and timing. Adoption cites a consumer and observed benefit.
- **Resolution status** — Open · pilot proposed
- **Repository, file, lines and revision** — [planning/architecture/PRIMITIVE-CATALOGUE.md:1-4](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/architecture/PRIMITIVE-CATALOGUE.md#L1-L4) · [planning/GOODLOOKS-COMPONENT-CONTRACTS.md:7-8](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-COMPONENT-CONTRACTS.md#L7-L8) · [planning/GOODLOOKS-INITIAL-CLOSURE.md:5-6](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-INITIAL-CLOSURE.md#L5-L6)

## GL-11 — Legacy reuse boundaries

- **Severity and classification** — High · architecture and source rights
- **Observed evidence** — Read-only evidence identified typed database queries and deployment, validation and demographics, and a legacy HTTP action pipeline. Some rights are unverified and published repository license files do not establish rights for all third-party assets. Broad database APIs and version selection semantics need fresh contracts.
- **Expected behavior** — Reimplemented capabilities have explicit contracts and copied material, if ever proposed, has verified provenance and permission.
- **Impact** — Wholesale reuse could import legacy dependencies, incorrect version precedence and restricted source or data.
- **Recommended resolution** — Use the public-safe reuse matrix as a source of scenarios. Keep source-specific implementation evidence in its authorized location. Review redistribution before any adoption.
- **Affected milestones** — R00, R03, R06, R09, R10, R14
- **Owner approval required** — Yes for copying or adopting separately licensed material.
- **Acceptance criteria** — Each reused capability has an approved disposition. Tests cover the new typed query, migration or alias/version behavior, and rights are documented for any material carried forward.
- **Resolution status** — Open · behavior references identified
- **Repository, file, lines and revision** — [audit/LEGACY-DISCOVERY.md:11-25](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/audit/LEGACY-DISCOVERY.md#L11-L25) · [audit/LEGACY-DISCOVERY.md:29-30](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/audit/LEGACY-DISCOVERY.md#L29-L30) · [planning/GOODLOOKS-INITIAL-CLOSURE.md:5-6](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-INITIAL-CLOSURE.md#L5-L6)
