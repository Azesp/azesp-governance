# Roadmap

Prioritize the first working end-to-end delivery across all Azesp repositories.
Use [milestones](MILESTONES.md) to track acceptance. Start a scoped consumer
as soon as its actual inputs are available. Separate agents can own disjoint
increments concurrently. Recheck live issues and reviews before writing.

1. Deploy an ordered migration through DbOps. Prove repeatability, drift
   detection and rollback. Retain a redacted deployment report.
2. Connect through Data Access and serve a .NET API. Test parameter binding,
   missing and duplicate rows, cancellation and connection ownership.
3. Run TestOps against that API. Verify positive and negative HTTP responses,
   safe failure output and a machine-readable test report. Include a replay
   from a clean workspace. Use Forge for repeatable inputs where useful.

Build Attributes, Abstractions and CodeGen alongside concrete consumers.
Prefer standard .NET contracts. Share reusable metadata and interfaces only
when demonstrated by use. Keep domain behavior with its owner and avoid
circular dependencies. A disconnected fixture can validate development
behavior without establishing SQL Server or PostgreSQL suitability.

Routine CI does not require branch protection. Honor configured rules,
independent review, testing, security and licensing. Apply environment-specific
controls to live integration, production, credentials, release and publication.
Keep legacy discovery read-only. See [execution trust](standards/EXECUTION-TRUST.md)
and the [product catalogue](planning/GOODLOOKS-MASTER-ROADMAP.md).
