# Baseline repository catalogue
Status: naming approved; repository boundaries and creation sequence subject to architecture validation. New repositories public by default; later private transition requires owner approval and access validation. Do not provision all at once.
| Repository | Package family / responsibility |
|---|---|
| azesp-governance | Governance (existing) |
| devops | Reusable CI/CD |
| templates | Project templates |
| abstractions | Azesp.Abstractions |
| data-access | Azesp.Data.* |
| http | Azesp.Http.* |
| security | Azesp.Security.* |
| identity | Azesp.Identity.* |
| validation | Azesp.Validation.* |
| serialization | Azesp.Serialization.* |
| hosting | Azesp.Hosting.* |
| observability | Azesp.Telemetry.* |
| caching | Azesp.Caching.* |
| messaging | Azesp.Messaging.* |
| testing | Azesp.Testing.* |
| desktop | Azesp.Desktop.* |
| schema | Azesp.Schema.Core / Azesp.Schema.Tool |
| probe | Azesp.Probe.Core / Azesp.Probe.Tool |
| codegen | Azesp.CodeGen reusable attributes, generators and analyzers |
| forge | Azesp.Forge.Core / Azesp.Forge.Tool; scaffolding and external orchestration |
| query | Azesp.Query.Core / Azesp.Query.Tool |
| goodlooks-platform-api | Backend |
| goodlooks-web | React frontend |
| goodlooks-desktop | WPF application |
| goodlooks-database | Schemas and migrations |

25 planned baseline repositories including governance. One repository per cohesive library family; avoid unnecessary fragmentation. Data packages initially proposed: Abstractions, Core, SqlServer, PostgreSql, DependencyInjection under Azesp.Data. Default registry proposed: GitHub Packages and GHCR; no artifacts published yet.

## Approved engineering sandbox
`factory-sandbox` — permanent private infrastructure validation repository, separate from the 24 production/foundation candidates. Owner approved sandbox pilot and parallel read-only legacy audit. No production dependencies or public publishing.

## Approved public repository exception
`Azesp/dbops` (product Azesp DbOps, root namespace Azesp.DbOps, proposed CLI azdbops) may be provisioned as an empty public repository in parallel with foundation acceptance, per user approval. No legacy source, internal configuration, credentials or unapproved license/release may be published. Product implementation remains gated by foundation and architecture acceptance. All other visibility defaults remain unchanged. Repository creation is pending: current connector exposes no create-repository action.

## Approved testing product name
Azesp TestOps (`Azesp/testops`, root namespace `Azesp.TestOps`, proposed CLI `aztestops`) replaces the working product name API Tester. API testing is a capability of TestOps. Existing `probe` and `testing` catalogue entries require architecture reconciliation; do not provision duplicate products. Public visibility explicitly approved. Implementation remains gated.

## Standing owner authorization — DbOps and TestOps
Owner explicitly approved public `Azesp/dbops` and `Azesp/testops` provisioning through the governance repository factory, in parallel with foundation acceptance. No further confirmation is required for routine factory changes, validated PR merges or creation of these two repositories. Track #63; extend manifest with explicit visibility, preserve existing private repositories, fail closed on visibility mismatch, and review public-safe initial content. Use factory rather than asking owner to create repositories manually. Verify actual creation, visibility and initial content. Product implementation remains gated by mandatory foundation and applicable architecture acceptance. No legacy writes, secrets or unapproved releases.

## Approved CodeGen and Forge provisioning
Owner approved separate public codegen and forge repositories (#78). CodeGen owns reusable compile-time infrastructure; Forge consumes it as needed. Product-specific contracts remain with products; no reverse dependencies. Provision through factory, verify metadata after merge. No implementation or release approval implied.

## Owner visibility policy (2026-12-11)
New Azesp repositories are public by default, including CodeGen and Forge. Convert to private later only on explicit owner approval after validating cross-repository access and CI. This supersedes earlier private-default wording. Preserve existing visibility; never publish secrets or internal-only material. Explicit public visibility in factory manifests is mandatory for new repositories.

Owner-approved #82: provision public Azesp/data-access through factory. Prioritize first shared connectivity and transaction slice for SQL Server and PostgreSQL alongside CodeGen; DbOps and TestOps design may proceed concurrently. Detailed architecture and dependency suitability gates remain. CodeGen and Forge provisioning verified public in #78.

## Owner decision checkpoint
Canonical candidate API repository goodlooks-platform-api; provisioning still gated.

## Approved Magic Snake designer (#219)
Owner approved public `Azesp/magic-snake-designer` through the existing generic factory profile. Scope: standalone browser-local 72-piece puzzle editor and folding guide on free GitHub Pages; no login, backend, paid infrastructure or third-party source without verified reuse rights. Product and Pages deployment require repository-local issue, reviewed implementation, compatible CI and independent acceptance. Existing repository visibility and factory profiles remain unchanged.

## Approved cube puzzle studio (#221)
Owner-directed public `Azesp/cube-puzzle-studio` through existing generic factory profile. Future original mobile-friendly cube-puzzle simulator, scramble, manual turns, solve guidance and browser-local states. Repository provisioning only; no product implementation or release, backend, paid infrastructure, or third-party copied interface/assets. Feature scope and dependencies reviewed independently later.
