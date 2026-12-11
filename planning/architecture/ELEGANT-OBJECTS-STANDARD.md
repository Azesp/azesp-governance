# Pragmatic Elegant Objects standard
Proposed ADR; not approved until owner accepts R03. Apply to behavioral domain and reusable infrastructure objects, not all types. Prefer composition, immutable values, explicit constructor dependencies, small behavioral contracts, deterministic behavior and explicit async I/O. Do not wrap every primitive. DTOs, records, framework binding, pure static functions and measured performance exceptions are legitimate. Never block async I/O or hide side effects.
## Decision algorithm
1. Data transport only? Use DTO/record.
2. Simple storage or one-off transformation? Native type/function.
3. Meaningful invariant? Immutable value object with validated creation.
4. Multiple interchangeable behaviors or genuine composition? Small interface; reuse approved implementation first.
5. Orthogonal extension of same contract? Decorator.
6. Hierarchy? Composite; external boundary? Adapter; varying policy? Strategy.
7. New shared interface/package or changed contract? Stop for ADR approval.
Record requirement, alternatives, reuse search, chosen pattern, tests and exceptions in PR. No speculative abstractions. If uncertain choose simplest correct local implementation unless it conflicts with approved contract.
## Acceptance
Pilot text, numeric behavior, identifiers and localization; compare native baseline with composition, correctness, allocations, latency, debugging, cancellation, DI and trimming where applicable. No invented performance thresholds; agree workload/budget before benchmark. Legacy IText/INumber unverified. No private code transfer.
