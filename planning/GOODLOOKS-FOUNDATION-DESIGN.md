# Foundation design — R03
Status: proposal; owner ADR approval required.
## Dependency boundaries
Abstractions: minimal stable behavioral contracts, no provider dependencies. Attributes: metadata only. Candidate Primitives: implementations/decorators, depends on abstractions only; package placement TBD, no repository creation. CodeGen: compiler-time generation, separate analyzer/runtime dependencies. Data Access: native provider adapters, parameter binding, transactions. DbOps: migration planning/execution/drift. TestOps: HTTP pipeline execution and assertions. Forge: scaffolding, not runtime dependency. DevOps: CI orchestration, not application dependency. Product domain owns commerce rules; application owns use cases; infrastructure implements ports; composition root wires implementations. React consumes HTTP contracts, not .NET binaries.
## Pragmatic Elegant Objects
Use small behavioral interfaces for actual variation, immutable objects, explicit constructor dependencies. DTOs, records, static pure functions and framework conventions permitted. Prototype IText, INumber, identifier and localization only where meaningful; exact legacy signatures unknown. Compare simple implementation vs composition for allocations, latency, debugging and agent usability. No universal wrappers or speculative generator. Verify legacy provenance and license before reuse.
## Patterns and acceptance
Decorator: same contract, explicit ordering, cancellation/errors/lifetimes preserved, independent and composition tests. Composite: hierarchy, cycle and duplicate detection. Strategy: market pricing/tax/shipping policy, deterministic selection and unsupported-market failure. Adapter: provider boundary, contract tests. State: explicit legal transitions, concurrent update protection. Specification: composable predicates with explicit translation limitations. Factory: creation/lifetime only. Command: explicit operation and idempotency where needed. No blanket pattern enforcement.
## Example contracts (illustrative, not approved)
```csharp
public interface IIdentifier { string Value(); }
public sealed class HierarchicalId(IIdentifier parent, IIdentifier child) : IIdentifier
{
    public string Value() => $"{parent.Value()}.{child.Value()}";
}
```
Validate individual segments before composition; escaping and instance IDs separate. Async translation I/O uses cancellation-aware contracts; no blocking async calls. Retry only eligible transient operations with explicit idempotency. DI composition tests verify order and scope; no service locator.
## ADR gates
Approve package graph, primitive API, target frameworks, dependency/license suitability, async/cancellation, serialization boundaries and exception conventions. Evidence: build/test prototype, compatibility and benchmark comparison, examples and anti-patterns. R03 remains unaccepted until owner approval. Do not block unrelated work on speculative primitives.

## Agent object design standards (proposed)
- [ELEGANT-OBJECTS-STANDARD.md](architecture/ELEGANT-OBJECTS-STANDARD.md)
- [DESIGN-PATTERN-CATALOGUE.md](architecture/DESIGN-PATTERN-CATALOGUE.md)
- [PRIMITIVE-CATALOGUE.md](architecture/PRIMITIVE-CATALOGUE.md)
- [DECORATOR-STANDARD.md](architecture/DECORATOR-STANDARD.md)
- [ARCHITECTURE-ENFORCEMENT.md](architecture/ARCHITECTURE-ENFORCEMENT.md)
R03 approval and pilot evidence required before these become mandatory implementation standards.

## Owner decision checkpoint
Separate Abstractions and Attributes approved; local identifier pilot before standalone Primitives. IDataSource contract review mandatory.
