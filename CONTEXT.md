# Platform context
Azesp: A to Z Enterprise Solution Provider. Greenfield modular platform, public source repositories by default, one repository per cohesive library family. Cross-repository consumption via versioned binary artifacts. See planning/REPOSITORY-CATALOGUE.md.
Target defaults: .NET 10 LTS, C#, Dapper/ADO.NET (no EF), SQL Server and PostgreSQL, React/TypeScript, WPF, xUnit, Testcontainers, GitHub Actions. Validate architecture against actual legacy capabilities before implementation. No wholesale copying or migration of old repositories. Product tools: Schema, Probe, Forge, Query. ChatGPT handles architecture/implementation/PRs; Kiro manages Jira. User approves major architecture changes; routine greenfield merges are pre-authorized.

## Owner visibility policy (2026-12-11)
New Azesp repositories are public by default, including CodeGen and Forge. Convert to private later only on explicit owner approval after validating cross-repository access and CI. This supersedes earlier private-default wording. Preserve existing visibility; never publish secrets or internal-only material. Explicit public visibility in factory manifests is mandatory for new repositories.
