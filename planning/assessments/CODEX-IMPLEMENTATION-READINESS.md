# Codex implementation readiness

**Checkpoint outcome** — The reviewed DAG has zero eligible implementation tasks. The table proposes roles and conditions for owner review. Assignments remain pending.

| Sequence | Proposed parallel work | Acceptance and ownership |
| --- | --- | --- |
| Review preparation | R00 architecture owner and reviewer recover original decisions. R01 foundation/DevOps owner reconciles foundation and tool evidence. R02 owner or authorized coordinator validates cold start and writer coordination. | One governance coordinator assembles evidence. Check [#126](https://github.com/Azesp/azesp-governance/issues/126), [#90](https://github.com/Azesp/azesp-governance/issues/90), [#42](https://github.com/Azesp/azesp-governance/issues/42), [#52](https://github.com/Azesp/azesp-governance/issues/52) and [Sandbox #6](https://github.com/Azesp/factory-sandbox/issues/6). |
| After R00 | R03 platform architect closes shared contracts and dependency decisions. R12 product architect and business owner close portfolio, client scope, E.5 and first slice. | Record approved ADRs and portfolio evidence. Track any amended schedule in the DAG, roadmap and cards. |
| First conditional implementation wave | R04/R05 shared contracts and metadata after R01/R02/R03. R13 web shell after R01/R02/R12. | Confirm repository destinations, owner authorization, component contracts and live issue assignments. |
| Following platform wave | R06 Data Access after R04. R07 CodeGen after R04/R05. | Independent work in existing repositories after applicable gates. Verify provider licenses and compiler/package consumers first. |

## R03 primitive pilot

Compare three equivalent implementations of one semantic control identifier in a disposable .NET project with synthetic inputs.

1. Validated string with direct child composition.
2. Immutable value object with an explicit child operation.
3. Small identifier interface with leaf and Composite implementations.

Agree segment grammar, failure behavior and workload with the owner. Unit cases cover valid nesting, ordering, empty or ambiguous segments, illegal characters, equivalence and hashing where exposed, and culture stability. Cover repeated controls with separate instance identity and scoped collision checks. Benchmark construction and repeated rendering independently in Release mode using the same runtime and machine. Record latency, bytes and allocations per operation for shallow and nested inputs with equivalent results. Compare call-site clarity and debugging alongside measured cost. The pilot remains proposed and has no benchmark result.

## Owner decisions

- Resolve repository and package boundaries and authorize any required provisioning separately. See GL-05.
- Resolve native ADO.NET/Dapper, provider parity, exact dependency suitability and provider licensing. See GL-06 and GL-09.
- Confirm E.5 and first-release clients, admin responsibilities, tenant and business contracts, and geographic data source. See GL-04, GL-07 and GL-08.
- Agree on primitive pilot behavior, workload and adoption criteria. See GL-10.
- Accept foundation evidence and verify writer coordination. Reconcile the direct edges and identify the acceptance target and producer for each CI gate. See GL-01–GL-03.

[Findings register](CODEX-FINDINGS-REGISTER.md) · [Architecture assessment](CODEX-ARCHITECTURE-ASSESSMENT.md)
