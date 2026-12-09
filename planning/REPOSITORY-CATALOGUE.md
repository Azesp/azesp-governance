# Baseline repository catalogue
Status: naming approved; repository boundaries and creation sequence subject to architecture validation. All new repositories private in AzaspOrg. Do not provision all at once.
| Repository | Package family / responsibility |
|---|---|
| azasp-governance | Governance (existing) |
| devops | Reusable CI/CD |
| templates | Project templates |
| abstractions | Azasp.Abstractions |
| data-access | Azasp.Data.* |
| http | Azasp.Http.* |
| security | Azasp.Security.* |
| identity | Azasp.Identity.* |
| validation | Azasp.Validation.* |
| serialization | Azasp.Serialization.* |
| hosting | Azasp.Hosting.* |
| observability | Azasp.Telemetry.* |
| caching | Azasp.Caching.* |
| messaging | Azasp.Messaging.* |
| testing | Azasp.Testing.* |
| desktop | Azasp.Desktop.* |
| schema | Azasp.Schema.Core / Azasp.Schema.Tool |
| probe | Azasp.Probe.Core / Azasp.Probe.Tool |
| forge | Azasp.Forge.Core / Azasp.Forge.Generators / Azasp.Forge.Tool |
| query | Azasp.Query.Core / Azasp.Query.Tool |
| goodlooks-api | Backend |
| goodlooks-web | React frontend |
| goodlooks-desktop | WPF application |
| goodlooks-database | Schemas and migrations |

24 planned repositories including governance. One repository per cohesive library family; avoid unnecessary fragmentation. Data packages initially proposed: Abstractions, Core, SqlServer, PostgreSql, DependencyInjection under Azasp.Data. Default registry proposed: GitHub Packages and GHCR; no artifacts published yet.
