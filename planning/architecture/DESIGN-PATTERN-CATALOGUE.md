# Pattern catalogue (proposed)
| Pattern | Trigger | Example | Reject when |
|---|---|---|---|
| Decorator | Orthogonal same-contract behavior | TracedAction | Changes semantics silently |
| Composite | Recursive hierarchy | HierarchicalId | Flat data sufficient |
| Strategy | Interchangeable policy | ShippingPolicy | One trivial rule |
| Adapter | External contract mismatch | ProviderExecutor | Unnecessary wrapper |
| Factory | Variable creation/lifetime | ProviderFactory | Constructor sufficient |
| State | Explicit lifecycle | Order transitions | Simple immutable value |
| Specification | Reusable predicate | Eligibility rule | Translation semantics unclear |
| Command | Explicit operation | Checkout | Plain query |
| Observer | Independent notifications | Order event | Synchronous invariant |
| Repository | Persistence boundary | Product repository | Generic CRUD bypasses rules |
| Unit of Work | Atomic multi-operation write | Checkout transaction | Hidden transaction ownership |
| Null Object | Safe optional behavior | No-op telemetry | Hides required failure |
Use framework conventions for middleware, React composition and native binding. Each pattern requires a real use case and positive/negative tests. No mandated pattern count.
