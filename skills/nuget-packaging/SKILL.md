---
name: nuget-packaging
description: Apply Azesp NuGet packaging standards.
---
# NuGet packaging
Read standards/ENGINEERING.md and NAMING-CONVENTIONS.md.
Use private feed https://nuget.pkg.github.com/Azesp/index.json. Use Azesp package IDs, SemVer, central package management, deterministic Release builds, XML docs and package metadata. Validate API compatibility, dependencies, license metadata and package contents; exclude secrets and embedded source. Build, pack, install into an isolated consumer and run smoke tests before publishing. Use scoped credentials and explicit cross-repo package permissions. Publish only immutable approved versions; never overwrite a release. Public publishing requires approval.
Record commands, evidence, artifact versions and blockers in the PR.
