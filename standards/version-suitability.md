# Mandatory version suitability preflight

For eligible development and PR inputs use the [scoped preflight](ENGINEERING.md#engineering-gates-by-operation) before use, including automated scans and immutable pins. Track deeper assessment separately. This is the applicable suitability check for that scope. Preserve existing explicit restrictions and native .NET 10 Microsoft.Testing.Platform compatibility with no VSTest fallback.

For other new or upgraded inputs and full R01, apply the detailed preflight below before adoption. Candidate experiments still require applicable source, lifecycle, security and license checks and separate authority where required.

- Verify official upstream identity, exact published stable release, release date, immutable digest/commit where applicable, and actual artifact availability. Compare latest stable and supported alternatives; newest is not automatically best.
- Check archived/discontinued/deprecated/yanked status, maintenance activity, security-only mode, support horizon, EOL and migration path. Reject unsupported or abandoned choices unless explicitly approved with mitigation and expiry.
- Check exact-version license, free commercial/internal CI use, closed-source or paid feature restrictions, redistribution and transitive dependencies. Apply development-tool-licensing.md; unknown terms block adoption.
- Check official compatibility matrix, target framework/runtime, SDK, OS/architecture, runner, CLI flags, API/config/report formats and interacting dependency versions. For Azesp preserve .NET 10 and native Microsoft.Testing.Platform; no VSTest fallback.
- Review release notes, breaking changes, known issues, vulnerabilities, provenance and relevant advisories. Compare viable alternatives and justify selection.
- Record issue-linked evidence: official URLs, verification date, current/latest/selected versions, rationale, lifecycle, license, compatibility matrix, risks, rollback and owner. Missing or contradictory evidence blocks adoption.
- Run isolated smoke and positive/negative integration tests on exact pins, then required CI on the actual PR revision. Do not change production pins before acceptance. Never weaken gates to accommodate a version.
- Recheck existing pins and weekly update proposals; track unsupported, stale or unverified components with remediation issues. A successful download or green unrelated CI is not suitability evidence.

References: [NuGet compatibility](https://learn.microsoft.com/en-us/dotnet/standard/library-guidance/nuget-package-compatibility-rules), [.NET support](https://learn.microsoft.com/en-us/dotnet/core/releases-and-support), [NuGet deprecation metadata](https://learn.microsoft.com/en-us/nuget/api/registration-base-url-resource).

Automated evidence enforcement and retrospective inventory are tracked separately; documentation alone is not a CI gate.
