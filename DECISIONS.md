# Governance decision record

This index summarizes existing decisions and their limits. Follow the linked sources when reviewing a change. Record a superseding decision with its scope and approval evidence before changing an established boundary.

| Decision | Consequence for a delivery | Authority |
| --- | --- | --- |
| Track engineering in GitHub Issues. | Reuse the owning issue, keep a cohesive branch and link evidence to its PR. Planning records alone cannot assign a writer. | [Issue and writer rules](AGENTS.md) |
| Keep legacy azasp repositories read-only. | Verify behavior against source and keep private code, credentials and sensitive fixtures out of Azesp. | [Project boundaries](SKILL.md) |
| Separate implementation, review and merge. | Codex validates its own work and hands back the exact revision. A new commit requires renewed review. Codex cannot approve or merge. | [Codex delivery rules](AGENTS.md) |
| Check tools before adopting a pin. | Verify the exact version, dependencies, licensing and applicability. Record unresolved risks for disposition before rollout. | [Version suitability](standards/version-suitability.md) |
| Keep provisional repository boundaries separate from provisioning. | Check actual authorization and access before initialization or visibility changes. | [Repository catalogue](planning/REPOSITORY-CATALOGUE.md) and [administration guide](docs/repository-administration.md) |

## Product decisions with limited scope

For Good Look, use the [owner decisions D01–D05](planning/GOODLOOKS-OWNER-DECISIONS.md) when older [platform context](CONTEXT.md) differs. D03 requires native ADO.NET behind Azesp IDataSource and excludes Dapper and EF. PostgreSQL is first for the product. Reusable tooling covers PostgreSQL and SQL Server. The exact interface remains subject to contract review.

D05 permits the React storefront and administration release to proceed independently of native journeys once its own gates pass. These decisions grant no production release, package adoption or repository creation authority. Check the [execution graph](planning/goodlooks-execution-dag.json) and live issue evidence before selecting work.
