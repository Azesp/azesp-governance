# Codex legacy reuse matrix

Read-only scope. The public references below locate the existing governance evidence. Restricted source, assets and private implementation details are omitted from this packet.

| Capability | Evidence and reuse disposition | Required verification |
| --- | --- | --- |
| Validated values and results | Legacy capability discovery supports validated construction and typed results as design references. Implement locally for meaningful invariants. Avoid a shared equality hierarchy or mediator dependency for the pilot. Historical text and number interfaces remain unverified. [Public closure register](../GOODLOOKS-INITIAL-CLOSURE.md#legacy-evidence) | Value and equality semantics, applicable rights, concrete consumers, unit and allocation evidence. GL-10/GL-11. |
| Demographic reference data | Legacy sources include geography and language assets, loaders and procedure abstractions. Use synthetic contract fixtures initially. Separate stable identity from display translation and market availability. [Public closure register](../GOODLOOKS-INITIAL-CLOSURE.md#legacy-evidence) | Verify source licensing, freshness, stable codes, asset selection, repeatable import and update ownership. GL-08. |
| Relational access | Legacy audit records typed queries, stored procedures, cancellation and SQL Server/Oracle provider separation. Carry forward test scenarios. Start with a narrow async command/query and caller-owned transaction contract. [Public legacy audit](../../audit/LEGACY-DISCOVERY.md#data-access) | Verify explicit parameters, cardinality, disposal, cancellation, rollback and approved PostgreSQL/SQL Server scope. GL-06/GL-11. |
| Database deployment | Legacy audit identifies a deployment CLI within a database-access repository. Use migration and recovery scenarios as discovery input. [Public legacy audit](../../audit/LEGACY-DISCOVERY.md#dbdeploy-and-api-tester-follow-up) | Confirm deterministic ordering, drift, history, failed migration recovery and provider coverage. GL-11. |
| HTTP action pipelines | Legacy audit identifies a pipeline with async actions, registration, assertions and generated metadata. Adopt negative cases for duplicates and explicit version selection. Define version precedence and lifecycle in TestOps. [Public legacy audit](../../audit/LEGACY-DISCOVERY.md#testops-implementation-located--60) | Verify exact version precedence, lifetime, cancellation, redacted reporting and provenance of any material proposed for reuse. GL-11. |

The installation lookup returned 14 Azesp and 22 legacy-owner repositories. Data Access, CodeGen, DbOps, TestOps and Forge were accessible with knowledge and CI scaffolding and no implementation project manifests in the inspected trees. DevOps contains reusable CI and smoke projects. Candidate repositories returned 404 in the connected lookup, which leaves their existence unverified. See GL-05 and the [repository catalogue](../REPOSITORY-CATALOGUE.md).

Some legacy projects carry MIT license files. Rights for other projects and separately sourced assets remain unverified. Any redistribution requires a file or dataset provenance review. Npgsql's inspected license and Azesp's fail-closed allowlist require the exact-version disposition in GL-09.

[Findings register](CODEX-FINDINGS-REGISTER.md) · [Architecture assessment](CODEX-ARCHITECTURE-ASSESSMENT.md)
