# Development tool licensing

For public open-source development tools and actions, the [development evidence entry](ENGINEERING.md#engineering-gates-by-operation) may serve as the scoped license record. Include the fields below and record independent reviewer acceptance before PR integration. No separate full R01 dossier is required for development. Product and distributed dependencies, including transitives, retain fail-closed license controls. Proprietary no-cost tools still require separate approval after review of authoritative version-specific terms.

Approval records must identify tool, exact version and immutable source, official license URL, evidence of permitted internal/commercial CI use, redistribution and other restrictions, dependency scope, owner, reviewer, approval date and next review date. No-cost marketing or missing metadata is not approval. Unknown or expired approvals fail closed. Never globally allow a proprietary license identifier or suppress findings based only on a package name. Verify that development-only tools and their dependencies are not shipped; inspect packaged output and dependency graph. Keep tool inventory and approval evidence separate from product SBOM; do not omit dependencies from inventory.

## Reference candidates (not approvals)

- Coverlet MTP: default native MTP coverage candidate, MIT; verify exact package and transitive licenses: https://www.nuget.org/packages/coverlet.MTP/10.1.1 and https://github.com/coverlet-coverage/coverlet/blob/master/LICENSE
- Microsoft dotnet-coverage: optional development tool candidate, not approved by this document. Official documentation: https://learn.microsoft.com/en-us/dotnet/core/additional-tools/dotnet-coverage and https://learn.microsoft.com/en-us/dotnet/core/testing/microsoft-testing-platform-extensions-code-coverage . Obtain exact package license terms from https://www.nuget.org/packages/dotnet-coverage before approval; documentation is not a substitute for license terms.

DevOps must implement scoped approval enforcement and negative tests before any exception is used. Until then existing gates remain unchanged.
