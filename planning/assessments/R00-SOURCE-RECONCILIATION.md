# R00 source reconciliation — owner baseline accepted; artifact review pending

Evidence: [legacy audit](../../audit/LEGACY-DISCOVERY.md), [initial closure](../GOODLOOKS-INITIAL-CLOSURE.md), [owner decisions](../GOODLOOKS-OWNER-DECISIONS.md), [issue checkpoint](https://github.com/Azesp/azesp-governance/issues/126#issuecomment-7651559233). Connected inventory returned 14 Azesp and 22 legacy repositories on 2026-12-12. Historical archive includes an older decisions register and a later independent validation report, not the final authoritative originals. No private archive bytes reproduced.

| Source | Evidence status | Disposition |
| --- | --- | --- |
| Historical decisions register | Older snapshot recovered | Later report states 13 unresolved decisions approved; exact final wording unavailable |
| Historical portfolio | Later report identifies 13 epics | Original portfolio bytes missing; do not infer acceptance criteria |
| Legacy Data Access and DbDeploy | Existing audit locates source | Native ADO.NET direction supersedes Dapper allowance; no code copying |
| Legacy TestOps and CodeGen | Existing audit locates source | Behavior scenarios only pending rights and compatibility |
| Organisation naming | Current Azesp inventory | Supersedes historical AzaspOrg |
| Release sequence | Current owner decisions | React first; native clients separately gated |
| Shared packages | Current owner decisions and R03 proposal | Separate Abstractions and Attributes; local identifier pilot; exact APIs pending |
| Tenant and identity | Historical register | Preserve CustomerAccount boundary, PKCE and no ROPC; exact implementation gated |
| Geography | Historical register | Provenance and licensing before import |

Historical portfolio identifiers: 0R, A, B, C, D, E, E.5, F, G, H, I, J, K. Map against current roadmap before final acceptance; no new product authorization. Owner disposition 2026-12-12: accept recovered historical evidence and current repository approved architecture as baseline. Missing originals no longer independently block R00; do not invent historical wording. Independent artifact review remains pending; R03 acceptance and provisioning remain separately gated.

## Historical portfolio crosswalk

This is a topic-level reconciliation against the current execution DAG, not recovered historical acceptance criteria. Multiple epics can map to one task. Current owner decisions prevail.

| Historical epic | Current roadmap | Disposition |
| --- | --- | --- |
| 0R — bootstrap | R00–R05, R11–R12 | Factory and shared package gates retained |
| A — engineering | R01–R02, R06–R11, R16, R31 | Reusable tooling and CI prerequisites |
| B — identity | R15, R17 | Exact identity provider decision remains gated |
| C — client authentication | R17–R20 | PKCE/no ROPC; web first |
| D — account/organisation/role | R14–R15, R17 | Tenant boundary retained; schema review required |
| E — navigation and WPF shell | R13, R18, R20, R29 | Web first; desktop separate |
| E.5 — common data-entry UI | R13, R18, R21 | Governed web forms before catalogue; native separately gated |
| F — catalogue | R21–R22 | Catalogue and inventory vertical slice |
| G — cart/order | R23–R26 | Cart, checkout and order history |
| H — payments | R25–R26 | Payment integration and checkout acceptance |
| I — operational readiness | R16, R27, R30–R31 | Release and operational evidence |
| J — WSL lifecycle/Compose | R16, R30–R31 | Disposable environments; exact WSL lifecycle requirements to reconcile in R16 |
| K — shared geography | R14, R17, R21 | No explicit standalone geography task; R12 must reconcile ownership, licensing, pin and import acceptance before implementation |

R28–R29 are separately gated native-client journeys. Crosswalk coverage does not establish task acceptance. The R12 architecture review must explicitly resolve the geography gap and preserve the historical WSL requirements where applicable. Independent reviewer should compare the recovered report, owner baseline decision and current DAG before accepting R00. No original historical wording reconstructed.
