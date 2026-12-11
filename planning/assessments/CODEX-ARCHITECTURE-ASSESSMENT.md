# Codex architecture assessment

**Recommendation for owner review** — Keep [PR #127](https://github.com/Azesp/azesp-governance/pull/127) in draft and hold implementation. The modular monolith, PostgreSQL-first product design, client-native UI components and separate engineering tools are compatible in principle. Historical decisions, acceptance gates, contract details and dependency licensing remain open.

Reviewed head `6a219f0cbb49e7d9710755e02bca791eee1320e7`, comparison base `e4e9b78777c9a073733ef6bdf8ab0d699fbe2d28`. Codex performed the original independent architecture assessment in a user-directed execution. This documentation pass records its findings and checks the assessment packet as its author. Run ID unavailable. Sources include the pinned governance instructions, system and foundation design, design index, architecture standards, roadmap, task cards, DAG and accessible repository snapshots. See the [tracking issue](https://github.com/Azesp/azesp-governance/issues/126) and [pinned design index](https://github.com/Azesp/azesp-governance/blob/6a219f0cbb49e7d9710755e02bca791eee1320e7/planning/GOODLOOKS-DESIGN-INDEX.md).

## Verified behavior and limitations

- Independent traversal covered all 32 tasks without cycles. All tasks were unverified, and the pinned resolver self-tests returned an empty eligible list. The [reviewed revision's roadmap CI](https://github.com/Azesp/azesp-governance/actions/runs/48842843478) succeeded. That run belongs to the original review SHA.
- Comparing each direct prerequisite set against the roadmap and cards exposed seven differences in each. R15 and R30 affect eligibility. See [GL-01](CODEX-FINDINGS-REGISTER.md#gl-01--milestone-dependency-drift).
- The original review used the GitHub connection after direct Git transport failed. No product restore, native runner verification, dataset import or benchmark was executed. The review environment lacked `dotnet` on PATH.

## Proposed dispositions

| Surface | Proposal for owner review |
| --- | --- |
| Architecture | Decide exact API repository name and package placement. Keep business rules in domain modules, provider execution behind narrow adapters, and compile-time or CI tooling outside the product runtime. Specify native ADO.NET/Dapper and provider parity in the shared ADR before generated routines are accepted. See GL-05 and GL-06. |
| Execution DAG | Reconcile the existing R10 and R31 edges with both prose sources. For R16/R31, identify disposable fixture prerequisites and add producer dependencies only for product-target acceptance after owner disposition. Keep E.5 and release edges pending launch scope approval. See GL-01, GL-02 and GL-04. |
| Task cards | Add fixture or product target, owning issue, executable suite, expected negative evidence and acceptance links to affected cards. On approved product slices, identify tenant and permissions, API/schema contract, transaction owner and provider behavior. See GL-02, GL-03 and GL-07. |
| Dependencies and reference data | Confirm upstream exact pins, transitive licenses and runtime compatibility. Resolve the Npgsql policy mismatch and verify geographic provenance before adoption. See GL-08 and GL-09. |

The entries here are proposed dispositions. Existing approved decisions remain authoritative. Any follow-up amendment should cite the finding and owner decision and update the affected architecture, graph and cards together.

## Pragmatic object design

Use simple immutable values for genuine invariants and small behavioral interfaces when a consumer must compose or interchange behavior. Use Composite for real hierarchy, Decorator for same-contract behavior such as tracing, Strategy where multiple approved policies need selection, and Adapter for provider boundaries. Test decorators for delegation, failure, cancellation and order. Give each provider adapter the same contract tests. Defer general scalar, text and number wrappers, generated decoration and standalone primitive packages until a real consumer warrants them. See GL-10 and the [pilot proposal](CODEX-IMPLEMENTATION-READINESS.md#r03-primitive-pilot).

[Findings register](CODEX-FINDINGS-REGISTER.md) · [Legacy reuse matrix](CODEX-LEGACY-REUSE-MATRIX.md) · [Implementation readiness](CODEX-IMPLEMENTATION-READINESS.md)
