# Current status

## [Development CI and production boundaries](https://github.com/Azesp/azesp-governance/issues/90#issuecomment-8099222564)

Governance #228 merged at 2910a4cb6189acfccf2700fd153d0c2412e7eeab.
All three main checks passed. The owner requested a narrower distinction
between development reporting and production authority. This change proposes
[operation-specific gates](standards/ENGINEERING.md#engineering-gates-by-operation).
GOV-229-02 distinguishes the production registry task from the
[development route](standards/ENGINEERING.md#development-precedence).
No caller migration or R01 acceptance is claimed.

Full R01 remains parked. Preserve [all independent dispositions](https://github.com/Azesp/factory-sandbox/issues/6#issuecomment-8089605020)
and [owners and outstanding evidence](https://github.com/Azesp/azesp-governance/issues/90#issuecomment-8098770286).
Keep 01 graph fidelity, 02 advisory closure, 03 path rights, 04 Coverlet
qualification, 05 implementation and 06 provenance obligations tracked.
Retain the accepted plan and verified cryptographic subcriterion only within
their scope. Do not replay unchanged checks or infer candidate clearance.

## Historical checkpoints

## [Revised delivery order](https://github.com/Azesp/azesp-governance/issues/90#issuecomment-8098720858)

Governance [engineering gates](standards/ENGINEERING.md#engineering-gates-by-operation)
are the sole active delivery at this checkpoint.
Full R01 is parked and blocking production adoption, releases and publication.
[Independent findings 01–06](https://github.com/Azesp/factory-sandbox/issues/6#issuecomment-8089605020)
remain authoritative. Only the plan in 05 and the cryptographic subcriterion
in 06 have the recorded scoped dispositions. No adoption or exception.
TestOps #13 at fbfa3ea remains parked despite passing quality and parity.
Earlier delivery snapshots below are historical.

## Historical implementation checkpoint

Codex interactive, owner-directed, run ID unavailable. Governance #227 implements monotonic knowledge timing, structured rules and diagnostic failure tests. Independent review resolved GOV-227-01 through GOV-227-04 at e2e9fbcbae5209411ff04a18c438dd24fe311d07. GOV-227-05 adds run identity and measured phase evidence. Fourteen producer tests passed locally. Independent approval and authorized merge remain required. The ordered registry starts with Governance #227, DevOps #84, Factory Sandbox #51, Templates #41, TestOps #13, DbOps #13, Attributes #6 and Abstractions #6. Apply one active implementation PR across repositories. Older priority lists are historical.

## Review format and provider handover

[Owner direction](https://github.com/Azesp/azesp-governance/issues/90#issuecomment-7672747200)
confirms independent review of Governance #195 and DevOps #79. Both
Governance checks and all 42 DevOps checks passed on their respective merge revisions.
Acceptance covers denial-only infrastructure. The [metadata job](https://github.com/Azesp/devops/actions/runs/49113375638/job/151078044749)
skipped under the former guard. Follow [#198 execution policy](standards/EXECUTION-TRUST.md).
DevOps #81 requires independent review, merge and verified main before
manual dispatch. No rule changes, live execution or license grants.

#197 was independently reviewed and merged at de54d3e. Three main checks
passed. Accepted scope covers the central format and offline validation.
Verify Azesp/.github#15 and Azesp/templates#39 independently before rollout
acceptance. Continue Sandbox #50 only with required clearance. Preserve #174.

Engineering foundation acceptance remains open. See MILESTONES.md for execution order and HANDOVER.md for next actions. Historical evidence below is chronological, not an active backlog; later verified decisions supersede earlier entries.
R00 and [limited SDK use](https://github.com/Azesp/azesp-governance/issues/90#issuecomment-7654255423) are accepted. [R02 and R03](https://github.com/Azesp/azesp-governance/issues/90#issuecomment-7654415819) cover explicitly partitioned isolated work and shared package boundaries. R04/R05 [scoped acceptance](planning/SOLUTION-ROLLOUT.md) covers local packages only. Full R01 and all production pins remain unchanged.


Sandbox live reporting was accepted in [#147](https://github.com/Azesp/azesp-governance/pull/147). [R01-S02](planning/assessments/GOODLOOKS-R01-ACTION-BUNDLE-DISPOSITION.md#r01-s02--download-payload-applicability-refs-42-52) traces the candidate download transfer. Whole-action applicability and owner disposition remain open.

## R01 native Git preparation under #42

The #163 follow-up isolates every Git invocation with an environment allowlist and tests inherited Git config, askpass and token exclusion. Package verification checks installed files against local metadata. It cannot establish upstream trust by itself.

The isolated [checkout pilot](.github/workflows/r01-native-checkout.yml) uses anonymous HTTPS on the public base repository. Same-repository and fork PRs target the event merge ref. Branch dispatch targets its event ref. Only an exact commit match permits detached checkout. Depth one, no tags, submodule recursion, LFS downloads, persisted remotes or tokens. Invalid refs and stale SHAs must fail before checkout. The pilot never executes fetched code. It does not cover private access, history-dependent builds or artifact transfer.

The 2026-12-12 upstream release check still shows checkout v7.0.1, setup-dotnet v6.1.0, upload-artifact v7.0.2 and download-artifact v8.0.2. Retain the combined rollout hold and scoped setup exception. Native Git requires separate suitability review.

## R03 synthetic validation under #141

Following #158, the [pilot](scripts/r03-pilot/run.py) requires compiler and reflection rejection for nine invalid models in two alias orders. Independent review and API disposition remain open. IIdentifier stays local.

## R01 exact-bundle remediation checkpoint

The [#152 replay](.github/workflows/r01-clean-replay.yml) checks npm 11.19.1 and supports reviewer dispatch. [Read-only preparation](planning/assessments/RESUME-PREPARATION.md) now appears separately from implementation candidates. Product assignments and prerequisites are unchanged.

[PR #152](https://github.com/Azesp/azesp-governance/pull/152) reproduced both setup-dotnet entries on fresh runners. npm verified 471 registry signatures across the build and reported attestations for 20 of 59 emitted versions. [R01-S07](planning/assessments/GOODLOOKS-R01-SETUP-DOTNET.md#r01-s07--clean-upstream-replay-for-150) documents the remaining source discrepancy and independent replay.

[Setup-dotnet #150](planning/assessments/GOODLOOKS-R01-SETUP-DOTNET.md) has separate hosted SDK, cache and package evidence. Author-side review recommends retaining the hold pending provenance, owner disposition and enforcement. No pin change or approval.

The #151 archive review correction ties cached npm bytes to immutable lock records, including nested and aliased packages. The new CI workflow runs the offline regression suite.

[R01-S05](planning/assessments/GOODLOOKS-R01-REBUILD.md) records 12 reconstructed action entry points, 270 distinct npm package versions and the remaining owner decisions for [#149](https://github.com/Azesp/azesp-governance/pull/149). The emitted inventory supersedes the earlier manifest-only estimates. No approval issued.

The [suitability disposition](planning/assessments/GOODLOOKS-R01-ACTION-BUNDLE-DISPOSITION.md) now maps the critical advisory matches to exact candidate and adopted bundle manifests and their first fixed dependency versions. These are remediation targets for package versions; candidate pin selection, applicability review and R01 acceptance remain open.

## R01 action suitability and reporting fixture

[DevOps PR #70](https://github.com/Azesp/devops/pull/70) passed the candidate multi-artifact fixture with both downloaders. The GitHub publisher API was simulated. The [action bundle disposition](planning/assessments/GOODLOOKS-R01-ACTION-BUNDLE-DISPOSITION.md) records the advisory and license evidence and the remaining live publisher requirement. Tool adoption and R01 acceptance remain open.

## Foundation closure evidence checkpoint

Owner-authorized #127 merge is the current Good Look baseline. Exact merge-head roadmap and reporting policy CI passed. The [foundation closure evidence](planning/assessments/GOODLOOKS-FOUNDATION-CLOSURE-EVIDENCE.md) records the R00 decision and inventory map, current seven-category sandbox publisher evidence for R01, and the five-repository continuation exercise for R02. Historical portfolio, applicable active-tool acceptance and formal writer partition remain open. Product implementation remains gated.

## Good Look architecture assessment

Codex recorded the review of PR #127 at `6a219f0cbb49e7d9710755e02bca791eee1320e7` in the [assessment packet](planning/assessments/CODEX-ARCHITECTURE-ASSESSMENT.md) for #126. All 32 tasks were traversed without a cycle, the pinned resolver self-tests passed and the eligible list was empty. [Roadmap CI at the reviewed revision](https://github.com/Azesp/azesp-governance/actions/runs/48842843478) succeeded.

The [findings register](planning/assessments/CODEX-FINDINGS-REGISTER.md) records the remaining graph and acceptance-target discrepancies, foundation and ownership evidence, product and provider decisions, and licensing. Owner review is pending. Implementation remains gated.

- Manual sandbox execution passed: run 48759945132.
- Template editorconfig parity and negative reporting verified; reconcile remaining mandatory criteria in Azesp/factory-sandbox#6.
- Private cross-repository access deferred for public products; optional scanner adoption, coverage threshold enhancements and CycloneDX upgrades nonblocking.
- Active tool suitability and licensing remain open (#42/#52); verify actual artifacts and official evidence before acceptance.
- Public Data Access, CodeGen, Forge, DbOps and TestOps provisioned; no product implementation completion claimed.
- Native Data Access and CodeGen first slices prioritized after applicable gates (#88/#87); PR #89 merged; architecture acceptance remains outstanding.
- Project skill rollout #90 incomplete; shared CI adopted by five product repositories, cold-start acceptance pending.

## Historical evidence (superseded where conflicting)
Engineering foundation is not yet accepted.

## Verified milestones
- Native .NET 10 MTP and Coverlet MTP: [DevOps PR 43](https://github.com/Azesp/devops/pull/43), [Templates PR 14](https://github.com/Azesp/templates/pull/14).
- Independent build gate and revision-bound negative build validation: [DevOps PR 47](https://github.com/Azesp/devops/pull/47), [CI](https://github.com/Azesp/devops/actions/runs/48615917863).
- Build adoption: [Templates PR 19](https://github.com/Azesp/templates/pull/19), [CI](https://github.com/Azesp/templates/actions/runs/48616808822); [Factory Sandbox PR 14](https://github.com/Azesp/factory-sandbox/pull/14), [CI](https://github.com/Azesp/factory-sandbox/actions/runs/48616857399). Six report categories passed consolidation.
- Original central publisher create/update: [Sandbox PR 12](https://github.com/Azesp/factory-sandbox/pull/12#issuecomment-7595368922). Enhanced numeric publisher merged in DevOps PR 45; real six-category acceptance verified [Sandbox PR 16](https://github.com/Azesp/factory-sandbox/pull/16).
- Organization PR template: [Azesp/.github PR 2](https://github.com/Azesp/.github/pull/2); generated template validation [Templates PR 17](https://github.com/Azesp/templates/pull/17).
- Development-tool licensing policy merged; enforcement remains pending.

## Outstanding acceptance
Full generated sandbox parity (seven core files verified; editor configuration unresolved), coverage thresholds, licensing enforcement and applicable database, packaging, container and provisioning recovery validation. Current-revision missing/failed reporting gates verified; candidate secret/SAST execution passed but production adoption remains gated. Legacy audit remains incomplete. Foundation and applicable architecture approval precede DbOps and TestOps implementation; both empty public repositories are already provisioned. Read-only discovery and architecture preparation for both may proceed now in parallel; implementation tracks proceed concurrently after their gates. Optional enhancements are nonblocking.

## Verified provisioning milestone
- [Azesp/dbops](https://github.com/Azesp/dbops) and [Azesp/testops](https://github.com/Azesp/testops): public, empty, default branch metadata main; verified via direct repository metadata. [Factory run 48703283592](https://github.com/Azesp/azesp-governance/actions/runs/48703283592) succeeded; #63 closed. No further creation approval required. Continue read-only discovery #60/#61 and mandatory factory-sandbox#6 acceptance in parallel; no product implementation until gates pass.

## Latest foundation evidence
- [Sandbox PR 19](https://github.com/Azesp/factory-sandbox/pull/19) merged; current-revision missing and failed report scenarios rejected correctly with successful verification and artifacts ([missing](https://github.com/Azesp/factory-sandbox/actions/runs/48704756140), [failed](https://github.com/Azesp/factory-sandbox/actions/runs/48704756133)). Positive engineering quality and candidate security CI passed. Candidate execution is not licensing approval.
- [Template generation CI](https://github.com/Azesp/templates/actions/runs/48616807944) passed; seven core files match sandbox after expected substitutions, recorded in [Sandbox #6](https://github.com/Azesp/factory-sandbox/issues/6). Full acceptance remains open.

## Mandatory versus optional licensing scope
The default library quality workflow at Templates PR #21 enables build, test, code quality, coverage, dependency security and SBOM/license enforcement only. Gitleaks and Semgrep are acceptance-only candidates, not default gates. Keep their adoption, CycloneDX upgrades and proprietary development-tool exception enforcement on the parallel enhancement track unless required for an active tool. No exception may be used before scoped enforcement and approval. Existing product dependency license gates remain fail closed; complete authoritative license review of active tools before foundation acceptance. DevOps #10 is closed with positive and negative coverage evidence; configurable coverage thresholds are optional, not a new mandatory gate. Templates PR #21 passed actual generation and editorconfig parity; seven previously compared core files also matched. Reconcile remaining applicable acceptance criteria before closing Sandbox #6.

## Current public-product acceptance (2026-12-11)
Owner explicitly deferred private cross-repository access validation until a private visibility transition is proposed; nonblocking for current public products. Decision recorded in [Sandbox #6](https://github.com/Azesp/factory-sandbox/issues/6#issuecomment-7613227789). No private access test is claimed. Live negative colored reporting verified at [Sandbox PR #26](https://github.com/Azesp/factory-sandbox/pull/26), closed unmerged; [run 48730337190](https://github.com/Azesp/factory-sandbox/actions/runs/48730337190). Publisher adoption merged in Sandbox #27 and Templates #23. Manual execution evidence and active tool suitability review remain outstanding; preserve architecture gates. Optional reporting enhancements do not block product work after mandatory acceptance.

DbOps architecture proposal: [planning/DBOPS-ARCHITECTURE.md](planning/DBOPS-ARCHITECTURE.md), #61. Dual-provider, deterministic mixed migrations and configurable connection profiles; review pending, no implementation gate waived.

CodeGen and Forge: owner-approved public provisioning tracked in #78; shared compile-time infrastructure separated from scaffolding. Factory validation and post-merge verification required.

## Owner visibility policy (2026-12-11)
New Azesp repositories are public by default, including CodeGen and Forge. Convert to private later only on explicit owner approval after validating cross-repository access and CI. This supersedes earlier private-default wording. Preserve existing visibility; never publish secrets or internal-only material. Explicit public visibility in factory manifests is mandatory for new repositories.

Owner-approved #82: provision public Azesp/data-access through factory. Prioritize first shared connectivity and transaction slice for SQL Server and PostgreSQL alongside CodeGen; DbOps and TestOps design may proceed concurrently. Detailed architecture and dependency suitability gates remain. CodeGen and Forge provisioning verified public in #78.

Data Access public empty repository verified (ID 1492468987); provisioning PR #83 merged. Architecture proposal PR #84 merged; see planning/DATA-ACCESS-ARCHITECTURE.md. CodeGen architecture proposal #81 merged; detailed contracts remain pending. Implementation remains gated; prioritize shared connectivity and CodeGen, then routine generation and DbOps/TestOps integration.

## Manual acceptance and resolved graph
Manual workflow_dispatch on sandbox main 01e64db0ba334e7102a6d89c6d39fb6a4ef6b8da succeeded, all seven jobs: https://github.com/Azesp/factory-sandbox/actions/runs/48759945132. Fourteen artifacts retained. Actual downloaded SBOM 16509581708 parsed: 29 components, 20 MIT, 9 Apache-2.0. No unknown license identifiers. Manual execution criterion satisfied; private access deferred. Remaining upstream lifecycle, advisory, license notices and active development-tool inventory review tracked #52/#42. No full suitability or architecture approval claimed.

## M01 bootstrap checkpoint
Templates #25 and governance #94–#97 merged. Structural validator and public renderer fixtures passed; isolated Git bootstrap passed in run 48781752501. Owner manually dispatched factory; subsequent direct main-branch readback verified all eight nonempty knowledge documents in each of data-access, codegen, forge, dbops and testops (40/40), including all five AGENTS-to-SKILL links. Individual workflow logs and exact initial commit IDs remain unverified. Initial document bootstrap is complete. Complete project-specific knowledge, target enforcement and cold-start checks. Codex transfer requires verified single-writer coordination. Data Access proposal #89 is merged; applicable architecture acceptance remains outstanding.

## Knowledge enforcement checkpoint
Governance #99 and #100 merged. Data Access, CodeGen, Forge, DbOps and TestOps #4 merged after exact-head shared workflow fixtures and repository validation passed. See #90 for run IDs and merge evidence. Post-merge CI, required sections and directories, freshness, template alignment and remaining repository coverage are outstanding. No product implementation or Codex transfer acceptance claimed.

## Factory profile checkpoint
Public generic baseline and protected merge gate verified; see governance #90. Versioned generic and public library profiles implemented in #124 pending exact-head CI and live acceptance. Private generic initialization requires owner review and live CI; no paid branch protection. API and private library profiles are not yet supported. No Codex transfer claimed.

## Owner decision checkpoint
Owner architecture direction recorded in planning/GOODLOOKS-OWNER-DECISIONS.md; final contracts, foundation evidence and combined CI pending.

## Governance knowledge for [#90](https://github.com/Azesp/azesp-governance/issues/90)
The [architecture](ARCHITECTURE.md) and [decisions](DECISIONS.md) now cover the two missing root documents. This resolves the local file gap only. Organization-wide rollout remains tracked separately in #90.

## Live Resume discovery (#138)
The selector now collects open issues, related closed roadmap and registry issues, comments with attribution, and open PR heads. It separates possible conflicts from independent candidates without changing any task state. Use [the active handover](HANDOVER.md) for verification.

PR #155 review fixes retain deferred PR evidence while separating unrelated candidates. Live discovery includes branch SHAs and PR head repository identity. A snapshot is advisory and requires independent writer checks before every write.

## R03 contract preparation (#141)
The [reference-only proposal](planning/architecture/R03-SHARED-CONTRACTS.md) tests two isolated surfaces, three synthetic consumers and five compiler rejections. R00, owner API disposition and provisioning prerequisites remain open. No product implementation or package release.

## R03 pilot after #156
The [isolated examples](planning/architecture/R03-SHARED-CONTRACTS.md#isolated-evidence) compare generated and reflected metadata, input presence and default handling, and three identifier representations. The recovered R00 baseline is accepted. Shared API disposition, packed compatibility and provisioning remain gated.

## Cross-agent review
See [review protocol](planning/AGENT-REVIEW-PROTOCOL.md). Run selector --test and --live; reviewCandidates is advisory. Independent acceptance of this governance change and live authority verification are required before adopting the review protocol; existing merge policy remains unchanged. Structural validation is not branch protection.

Review evidence preflight: `python3 scripts/validate-review-evidence.py RECORD.json LIVE_HEAD LIVE_BASE Azesp/repository#PR` validates current technical review records, including changes-required and blocked dispositions with actionable findings. Passing structural validation is not technical acceptance. Verify identity, actual logs and authority separately. CI runs synthetic regression tests, not live review enforcement.

## Solution rollout (#184)
Codex interactive, owner-directed via Azesp/azesp-governance#184 and #90 comment 7666668245. Record scoped R04/R05 acceptance and enforce paired solutions in the library factory without moving its template pin. Persist continuation rules and rollout tracking. Verify exact-head CI, both formats and configuration parity before independent acceptance. IDE verification remains pending. No publication or production pin change.

Codex review follow-up for SOL-01 and SOL-02 on #184. Recheck current CI and request independent review of the corrected head. See HANDOVER.md.

## SOL-05/06/07 review corrections

Codex interactive, issue #184. Regression coverage updated. Recheck CI and obtain fresh independent review on the new head.

## #184 post-merge verification

All eight rollout deliveries merged independently. Verified 31 successful push workflows against their exact main commits. [Evidence by repository](planning/SOLUTION-ROLLOUT.md). Sandbox #50 is an existing Codex delivery under #49, pending provider and license clearance and fresh independent review. The review pilot remains separate.

#184 continuation requires an open, explicitly unmerged PR even with an intact branch and exact tip. Discovery rejects inconsistent snapshots. No write authorization. Sandbox #50 at 38f14c60b40a068cde11cb38f60417020e62166e adds offline provider evidence only. Both providers retained pending independent terms, security and runner review per #90.

#194 registers the pending provider evidence and reconciles Sandbox #50 at b2e6582. See planning/providers/README.md. DevOps #78 may test independently. Adoption is blocked on both reviews and explicit clearance.

#194 review follow-up separates structure and expiry and adds offline sibling verification. Record #195 acceptance only after merge and main verification via #90. Preserve #174 partition.

DevOps #79 policy CI 49112646133 at b4cedf8 passed the workflow and snapshot fixtures. #196 is queued after #195 per owner direction. Reconcile #194 with independent merge evidence first, then deliver #196 separately before template propagation.

## Magic Snake designer provisioning (#219)
Owner authorized the public generic repository and GitHub Pages target. Factory catalogue/manifest registration is proposed; repository creation, baseline readiness, product CI and Pages deployment are not yet verified. The independent browser-local prototype is a checkpoint only, not a release. See #219 for scope, local geometry test evidence and outstanding browser/physical calibration checks.

## Cube puzzle studio provisioning (#221)
Owner directed a separate factory registration PR for future cube-puzzle work. Repository lookup returned 404; registration proposed only, no product or deployment. Magic Snake #6 main deployment verified; #8 awaits review with both hosted workflows passing. No changes to existing factory pins or profiles.

## Reporting #37

Shared policy, Kiro steering and reporting skill cover native evidence, disclosure and staged rollout.

## Owner-directed implementation transfer

Codex interactive now owns the remaining Kiro implementation queue. Retain Kiro attribution on TestOps kiro/12-loopback-api-assertions, DbOps kiro/12-disconnected-migrations and the two kiro/12-quality-fixes branches in Attributes and Abstractions. No wait for Kiro. Preserve existing PRs and enforce the original offline package proofs. Recheck #90 and active heads before handback. Product fixes need independent review and reviewed reporting pins before adoption. Never substitute synthetic provider results for live acceptance.
