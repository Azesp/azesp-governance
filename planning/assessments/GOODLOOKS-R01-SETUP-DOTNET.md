# R01-suitability-setup-dotnet · owner decision for #150

**Recommend retaining the adoption hold.** The [v6.1.0 release](https://github.com/actions/setup-dotnet/releases/tag/v6.1.0) merits a separate staged decision for SDK setup alone. The candidate removes the previously observed high and critical package matches in both entry points. Four lower-severity matches remain. The product license checker cannot enforce an expiring development-tool approval, and one dependency has a source metadata discrepancy.

**Decision requested from the Azesp owner:** after independent replay, determine whether the notice and source evidence below is sufficient for internal commercial CI. If sufficient, authorize separate implementation of scoped enforcement in DevOps before changing a pin. Otherwise require clarified publisher evidence or a replacement build. No exception, approval date, independent sign-off or adoption is recorded here.

Codex, owner-directed interactive Resume, run ID unavailable. Reviewed 2026-12-12 against governance `0bcdb36943ede3cd4edac11ea8d77e8cfff01f05`. Parent issues #42 and #52. [PR #149](https://github.com/Azesp/azesp-governance/pull/149) accepted the earlier evidence and continuation rules only. This fresh build by the same author still needs independent review. Checkout, upload and download remain held. Templates #33 remains gated.

## Scope and compatibility

Limit any later decision to [0f4a354dd5547a28c70b7853dbd95d5b67886e73](https://github.com/actions/setup-dotnet/tree/0f4a354dd5547a28c70b7853dbd95d5b67886e73), hosted Ubuntu x64, Node 24, runner [2.327.1 or newer](https://github.com/actions/setup-dotnet/blob/0f4a354dd5547a28c70b7853dbd95d5b67886e73/README.md), current 10.0.x input, default installation, no cache, feeds, authentication, custom architecture or workloads. The latest stable release API returned v6.1.0, published 2026-11-03. No guaranteed support end date was established. Recheck at approval and each update. Adopted [v4.3.1](https://github.com/actions/setup-dotnet/tree/67a3573c9a986a3f9c594539f4ab511d57bb3ce9) uses Node 20 metadata and has the unresolved [E03/E04 findings](R01-entry-points.tsv).

Reviewed 12 direct calls in [DevOps](https://github.com/Azesp/devops/tree/9ff96d61a96a824e002f8f15e06a2111946b681b/.github/workflows) and two in [Templates](https://github.com/Azesp/templates/tree/b78780d1c6b14c50cff6a6370c769ae609b533a4/.github/workflows). All pass only dotnet-version 10.0.x. [Sandbox](https://github.com/Azesp/factory-sandbox/tree/3eb3bf66347873c8df0f6d93be2a593deba7ad0a) had no direct call. Their root global.json files select 10.0.100 with latestFeature and Microsoft.Testing.Platform. The wildcard is not a reproducible SDK pin. Check the actual selected stable SDK against the approved SDK inventory on every run. Exclude DOTNET_CHECK_LATEST overrides.

### Isolated evidence

The [temporary probe](https://github.com/Azesp/azesp-governance/blob/e9fccdcb46b35cdcd0a2239d35f2025227a7fb0c/.github/workflows/r01-setup-probe.yml) used no checkout, repository permissions or project secrets. It was removed before review. Its [three jobs](https://github.com/Azesp/azesp-governance/actions/runs/48927904271) passed at `e9fccdcb46b35cdcd0a2239d35f2025227a7fb0c`. These results belong to that revision. Final-head governance checks are recorded separately in [#151](https://github.com/Azesp/azesp-governance/pull/151).

| Evidence | Result |
| --- | --- |
| [Default installation](https://github.com/Azesp/azesp-governance/actions/runs/48927904271/job/150482775737) | Action output and dotnet --version both gave 10.0.405. A synthetic library packed with no npm files or NuGet dependencies. Invalid architecture failed with the expected input error. Recovery reused 10.0.405. |
| [Post-job save](https://github.com/Azesp/azesp-governance/actions/runs/48927904271/job/150482776015) | A run-specific lock file missed, then cache-save persisted only the isolated synthetic sentinel directory. Local reuse selected 10.0.404. |
| [Restore and recovery](https://github.com/Azesp/azesp-governance/actions/runs/48927904271/job/150482831879) | An absent lock path failed. The valid path restored the same key on another runner, byte comparison passed and the post step skipped the existing key. Local reuse again selected 10.0.404. Cache transport compatibility does not authorize cache use. |

Separately verified the official [SDK archive and metadata](GOODLOOKS-R01-BINARY-AND-ACTION-EVIDENCE.md) by SHA-512 and ran the tagged setup entry locally with check-latest false against that single SDK. It returned 10.0.405. Exported Templates dotnet/library and Sandbox generated-library from the revisions above. For each, restored the src project from an empty local feed and ran dotnet pack --no-restore in Release mode. Both Azesp.Sample and Azesp.FactoryValidation 1.0.0 contained only NuGet metadata, a net10.0 DLL and documentation XML. Each project.assets.json had zero libraries and neither nuspec declared dependencies. Both reported missing README guidance. These checks cover the two library outputs only. No product or test-runner rollout is implied.

## Fresh module and advisory review

Rebuilt both [entry points](https://github.com/actions/setup-dotnet/blob/0f4a354dd5547a28c70b7853dbd95d5b67886e73/action.yml) from a fresh Git archive with offline npm ci, scripts disabled, Node 24.22.3, ncc 0.44.0 and TypeScript 6.0.3. The setup and cache-save outputs matched the pinned bytes and [E05/E06 digests](R01-entry-points.tsv) exactly. Their 59 and 44 package versions form a union of 59. All cached archives passed integrity, identity and license-declaration checks. All external imports resolved to Node built-ins. Statistics generated alongside the rebuild are local evidence, not signed provenance.

Queried GitHub global advisories for actions/setup-dotnet@6.1.0 and each exact emitted npm version. No direct action matches. The following three medium and one low records matched both builds. Static review of [setup](https://github.com/actions/setup-dotnet/blob/0f4a354dd5547a28c70b7853dbd95d5b67886e73/dist/setup/index.js) and [cache-save](https://github.com/actions/setup-dotnet/blob/0f4a354dd5547a28c70b7853dbd95d5b67886e73/dist/cache-save/index.js) narrows applicability without granting an exclusion.

| Record and first fixed dependency | Scoped assessment |
| --- | --- |
| [GHSA-c859-jr93-m5j4](https://github.com/advisories/GHSA-c859-jr93-m5j4), minimatch 11.0.8 | The escape API is exported. The traced glob pattern constructor uses new Minimatch at setup 60359. No call to minimatch.escape was identified from the current setup inputs. |
| [GHSA-g3hv-75wg-m249](https://github.com/advisories/GHSA-g3hv-75wg-m249), minimatch 11.0.1 | Cache restore hashes dependency patterns at setup 105497. The cache input defaults to false. No custom pattern is supplied. Require a new review for cache paths or untrusted patterns. |
| [GHSA-7cfw-w2rf-f3jc](https://github.com/advisories/GHSA-7cfw-w2rf-f3jc), fast-xml-parser 5.12.1 | Azure adapters validate XML at setup 69564 and cache-save 61952. Cache service paths can select Azure. Keep cache disabled. NuGet source authentication is separately gated by source-url at setup 105664–105667. |
| [GHSA-474x-hrwr-fgx4](https://github.com/advisories/GHSA-474x-hrwr-fgx4), fast-xml-parser 5.12.0 | Azure parser options forward stopNodes. The current workflows supply neither cache nor a NuGet source. The authentication parser uses ignoreAttributes false and no explicit stopNodes. No invocation of the affected path was established for default setup. |

The default setup cache guard is at 105670 and the post-action guard at 97886. Keep these records open for independent disposition. Prefer upstream fixes in a supported release. Do not patch the distribution.

## Terms for internal use and redistribution

The [action MIT grant](https://github.com/actions/setup-dotnet/blob/0f4a354dd5547a28c70b7853dbd95d5b67886e73/LICENSE) permits commercial use. The bundled [shell](https://github.com/actions/setup-dotnet/blob/0f4a354dd5547a28c70b7853dbd95d5b67886e73/externals/install-dotnet.sh) and [PowerShell](https://github.com/actions/setup-dotnet/blob/0f4a354dd5547a28c70b7853dbd95d5b67886e73/externals/install-dotnet.ps1) installers identify MIT terms. SDK licensing remains separate. The [package inventory](R01-emitted-packages.tsv) supplies exact archive URLs and integrity. Readback found 53 MIT, two ISC, two Apache-2.0, one Blue Oak and one composite declaration. Preserve applicable copyright, permission and disclaimer text. Check copied materials for attribution, modification, NOTICE and patent obligations. Do not redistribute the tool as product content.

- **minimatch 10.2.5.** The [bundled terms](https://github.com/actions/setup-dotnet/blob/0f4a354dd5547a28c70b7853dbd95d5b67886e73/.licenses/npm/minimatch.dep.yml) and [Blue Oak 1.0.0](https://blueoakcouncil.org/license/1.0.0) permit commercial use subject to acceptance. Give every recipient of any copied portion the license or link, including modified copies. Written notice of noncompliance triggers a 30-day cure condition. No global allowlist change.
- **@protobuf-ts/runtime 2.11.1.** The [archive](https://registry.npmjs.org/@protobuf-ts/runtime/-/runtime-2.11.1.tgz) declares Apache-2.0 AND BSD-3-Clause. Retain Apache terms, notices and change markings and both embedded BSD conditions, disclaimers and non-endorsement restrictions. Google and Daniel Wirtz notices occur in goog-varint.js and protobufjs-utf8.js and at setup 2873/3941 and cache-save 2030/3098. Apache alone is insufficient.
- **Archive exceptions.** Two MIT packages carry README declarations without root license files. All four xml-naming 0.1.0 files matched [this MIT source revision](https://github.com/NaturalIntelligence/xml-naming/tree/c0afc395948730bed124859d7fc7cccabe0aac8a). For [@nodable/entities 3.0.0](https://registry.npmjs.org/@nodable%2fentities/3.0.0), npm gitHead and tag v3.0.0 resolve to [the MIT repository](https://github.com/nodable/val-parsers/tree/d2070d76a8ba07e6c7fa142caeb51ffd756e47eb). Every archived file matched Entity/ except package.json, whose sole difference was version 2.2.0 at source versus 3.0.0 in npm. Require independent provenance disposition or publisher clarification. No equivalence assumed.

## Archive verification after PR #151 review

The first verifier trusted the TSV digest when locating and hashing cached bytes. An edited TSV and a replacement archive could therefore agree even though the archive differed from the upstream lock. Earlier archive checks alone did not establish that connection.

Both verifiers now read package-lock.json from the pinned Git commit, require an identical build lock and resolve each emitted module at its installed path. For nested packages the innermost installation selects the record. For aliases the installed path selects the record and the declared package name identifies the inventory row. Conflicting URLs or integrity values for the same package version in one revision fail verification. The inventory URL and digest must match the locked source before cache access. Across revisions the full inventory uses the strongest recorded digest for lookup and checks the same bytes against every pinned digest, including legacy SHA-1 for once and wrappy. Without a cache the full inventory check compares records only.

Replayed both setup entries and the full twelve-entry inventory with the local cache. A temporary copy of the setup inventory and cache passed cleanly. Replacing minimatch 10.2.5 with a repacked archive retaining its package.json and replacing the TSV digest failed against the pinned integrity. Changing the TSV URL alone also failed. Restoring the original row passed. [Offline CI](../../.github/workflows/r01-module-tests.yml) runs the synthetic fixtures without upstream registries. It does not rebuild upstream bundles or authenticate compiler statistics.

## Enforcement and handback

[DevOps check_licenses.py](https://github.com/Azesp/devops/blob/9ff96d61a96a824e002f8f15e06a2111946b681b/reporting/check_licenses.py) evaluates product components. The existing three test groups passed. Synthetic inputs confirmed it rejects BlueOak-1.0.0 and unknown terms and accepts the allowed Apache AND BSD expression. Preserve that behavior. A separate pre-use tool check must bind the repository, workflow, exact SHA, both digests, inventory, permitted inputs and purpose to an owner-approved record with reviewer, approval date, expiry or next review, evidence and advisory disposition. Reject missing, stale or mismatched approvals, unexpected features, changed inventories and any tool content in product output. Test each rejection and a scoped positive case before enabling use. No external implementation assignment or exception is inferred.

To replay, follow the [rebuild procedure](GOODLOOKS-R01-REBUILD.md) for setup-dotnet alone. From governance run `python3 -B scripts/test-r01-modules.py` and `python3 -B scripts/verify_r01_setup.py PARENT --cache "$(npm config get cache)/_cacache" --refresh`. Omit --refresh only for offline replay. A failed request or changed advisory set cannot establish approval. If evidence changes, repeat both compatibility and rights checks. Rollback of this assessment leaves production unchanged.

## R01-S07 · clean upstream replay for #150

**Keep the hold.** Codex performed two fresh hosted builds on 2026-12-12 after #151 merged at `52e3d4c4509763d319c6975862057315b3290be7`. Owner-directed interactive Resume, Codex run ID unavailable. This supplies reproducible author evidence for the independent reviewer. No approval, exception, runtime exclusion or pin change follows.

| Check | Evidence and limits |
| --- | --- |
| Registry signatures | [First hosted job](https://github.com/Azesp/azesp-governance/actions/runs/48931461513/job/150494497996) at `5ebd799323c5fb5853b6ee01e4c8c5d84651bbea` verified registry signatures for all 471 installed packages. The local npm signature command failed during download. The hosted run completed without a shared npm cache. |
| Clean build | [Second hosted job](https://github.com/Azesp/azesp-governance/actions/runs/48931604192/job/150494963054) at `d2fe5777e92a025387c7b642b8c4f24199f63c81` used Node 24.22.3 and npm 11.19.1. Both jobs resolved the exact v6.1.0 commit and reproduced the [E05 and E06 bytes](R01-entry-points.tsv). Each verified the 59 emitted package archives against pinned lock records. The build did not execute either action payload. |
| Attestations | npm reported 99 verified attestation records across the build. Joining by name and version to the emitted set yielded 20 distinct matches and 39 without reported attestations. The job log lists both sets. A registry signature covers publication metadata and integrity. It cannot by itself establish source equivalence. Absence of an attestation alone does not show tampering. |
| Source exceptions | Neither @nodable/entities 3.0.0 nor xml-naming 0.1.0 had an attestation reported. All four xml-naming files matched the source revision above. Of nine @nodable/entities files, eight matched exactly. Only the package.json version field differed. The verifier reports this as requiring review and rejects new differences. It compares published files to source, not the entire source tree to a packed tarball. |
| Advisory refresh | A separate local run of verify_r01_setup.py with --refresh matched the four advisory IDs and severities above and found no new action-level match. The hosted replay did not use the advisory API. |

### Independent replay

Use a disposable Linux runner with Git, tar, Python 3, Node 24 and npm 11.19.1, public GitHub and npm access, and no secrets. From the reviewed governance revision run:

```sh
python3 -B scripts/test-r01-modules.py -v
python3 -B scripts/replay_r01_setup.py --refresh
```

The [replay script](../../scripts/replay_r01_setup.py) creates a new temporary home and npm cache, checks the Git tag, requires SHA-512 npm registry records and disables npm lifecycle scripts. It executes the locked build compiler, so use an isolated environment. It compares the two source exceptions, generates ncc statistics with the builds, invokes the archive verifier and runs npm audit signatures. The temporary directory is removed on exit. Omit --refresh to reproduce the hosted check alone. Treat registry failures or changed upstream records as requiring investigation. The temporary [probe workflow](https://github.com/Azesp/azesp-governance/blob/d2fe5777e92a025387c7b642b8c4f24199f63c81/.github/workflows/r01-clean-probe.yml) was removed. Routine module tests remain offline. See the retained reviewer workflow below.

**Handback.** Independent reviewers should replay the reviewed revision and evaluate the source discrepancy. The owner must decide whether this evidence suffices or publisher clarification is required. DevOps enforcement and all earlier approval gates remain outstanding. Neither an npm signature nor a green replay resolves the four lower-severity records. Production rollback is unnecessary because this change affects only evidence and tests.

### Reviewer-triggered replay after #152 feedback

The [retained workflow](../../.github/workflows/r01-clean-replay.yml) supports manual dispatch and runs when its own workflow file changes in a pull request. It uses an ephemeral Ubuntu runner, read-only repository access, no saved checkout credentials and no shared npm cache. The workflow selects a cached Node 24 installation with npm 11.19.1. The script independently checks the exact npm version before any Git fetch or install and stops on mismatch. No automatic upgrade or fallback is allowed by the script.

Once the workflow is on the default branch, open [R01 reviewer replay](https://github.com/Azesp/azesp-governance/actions/workflows/r01-clean-replay.yml), choose **Run workflow** and select the reviewed ref. Verify the logged checkout SHA against the intended revision before relying on the result. Before merge, rerun the PR job or use the disposable Linux commands above from that SHA. The workflow omits the separate advisory refresh. Record reviewer identity, SHA, run URL and any differences. A successful run remains evidence only.

The [author validation job](https://github.com/Azesp/azesp-governance/actions/runs/48932454998/job/150497779985) on `83ffbe3514e945131e4eeb57c554834e08b36709` confirmed Node 24.22.3, npm 11.19.1, both builds and 59 archive checks. Attestation coverage remained 20 of 59 and the source discrepancy remains open. Offline tests reject older, newer, prerelease and empty npm output before fetch or installation. Independent reviewer execution is still outstanding.
