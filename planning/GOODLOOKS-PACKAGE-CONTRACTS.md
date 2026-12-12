# Package and CodeGen contracts (proposal)
Dependency direction: Primitives -> Abstractions; Attributes independent metadata; DataAccess -> Abstractions and approved provider libraries; CodeGen compiler project -> compiler APIs, emits consumer code using approved runtime contracts; DbOps -> DataAccess where needed; TestOps -> Abstractions/Attributes and generated bindings where justified; Forge and DevOps are tooling, not runtime dependencies. Product modules depend only on necessary contracts. No cycles. Exact repo/package names and target frameworks pending inventory/ADR; no new repository authorized.
## Primitive evaluation
IText, INumber<T>, IIdentifier candidates; prefer built-in values for simple data. Explicit culture for formatting, numeric precision/overflow policy, immutable composition, no synchronous blocking I/O. Decorators preserve semantics, order and lifetime; fake implementations for tests. Benchmark against simple baseline; reject unnecessary wrappers.
## CodeGen
Incremental generator, attribute metadata with stable aliases, typed parameter binding and validation; deterministic output and diagnostics for duplicate alias, invalid type, missing required value and incompatible decorator contract. No runtime reflection requirement unless approved. Generator tests inspect diagnostics and compile generated consumer; package smoke test in clean project. No speculative decorator generator until manual composition proven.
## Compatibility
Check SDK/compiler/provider versions, license, target frameworks, AOT/trimming applicability and transitive dependencies before selection. Pin approved versions, semantic versioning, public API compatibility and migration notes. No dependency on private legacy source. Architecture tests reject forbidden references; exact allowlist owner-approved.

## Owner decision checkpoint
Generated repositories consume approved IDataSource; no Dapper/EF. Separate Abstractions and Attributes approved; exact IDataSource package placement pending contract review.

## R03 review
See the [proposed API and consumer checks](architecture/R03-SHARED-CONTRACTS.md) for the narrower first surface, metadata rules, versioning and Data Access placement decision. R00 reconciliation and API approval remain open.
