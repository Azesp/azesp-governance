# Baseline repository catalogue
Status: naming approved; repository boundaries and creation sequence subject to architecture validation. All new repositories private in Azesp. Do not provision all at once.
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
| forge | Azesp.Forge.Core / Azesp.Forge.Generators / Azesp.Forge.Tool |
| query | Azesp.Query.Core / Azesp.Query.Tool |
| goodlooks-api | Backend |
| goodlooks-web | React frontend |
| goodlooks-desktop | WPF application |
| goodlooks-database | Schemas and migrations |

24 planned repositories including governance. One repository per cohesive library family; avoid unnecessary fragmentation. Data packages initially proposed: Abstractions, Core, SqlServer, PostgreSql, DependencyInjection under Azesp.Data. Default registry proposed: GitHub Packages and GHCR; no artifacts published yet.

## Approved engineering sandbox
`factory-sandbox` — permanent private infrastructure validation repository, separate from the 24 production/foundation candidates. Owner approved sandbox pilot and parallel read-only legacy audit. No production dependencies or public publishing.

## Approved public repository exception
`Azesp/dbops` (product Azesp DbOps, root namespace Azesp.DbOps, proposed CLI azdbops) may be provisioned as an empty public repository in parallel with foundation acceptance, per user approval. No legacy source, internal configuration, credentials or unapproved license/release may be published. Product implementation remains gated by foundation and architecture acceptance. All other visibility defaults remain unchanged. Repository creation is pending: current connector exposes no create-repository action.

## Approved testing product name
Azesp TestOps (`Azesp/testops`, root namespace `Azesp.TestOps`, proposed CLI `aztestops`) replaces the working product name API Tester. API testing is a capability of TestOps. Existing `probe` and `testing` catalogue entries require architecture reconciliation; do not provision duplicate products. Default private visibility remains applicable unless separately approved. Implementation remains gated.
