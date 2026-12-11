# Engineering tool version audit

Issue #52. Initial inventory, 2026-12-11. No production approvals implied.

Source: [Factory Sandbox revision 95eac724](https://github.com/Azesp/factory-sandbox/tree/95eac72466418cef7ade51477972bf92be43d04b).

| Component | Observed pin | Official evidence to verify | Status |
|---|---|---|---|
| .NET SDK | 10.0.100, latestFeature roll-forward | [Support](https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core), [global.json](https://learn.microsoft.com/en-us/dotnet/core/tools/global-json) | Actual resolved SDK and servicing policy pending |
| xUnit v3 | 4.0.4 | [Exact package](https://www.nuget.org/packages/xunit.v3/4.0.4) | Lifecycle/license/compatibility review pending |
| TRX extension | 2.5.3 | [Exact package](https://www.nuget.org/packages/Microsoft.Testing.Extensions.TrxReport/2.5.3) | Transitive MTP resolution and license pending |
| Coverlet MTP | 10.1.1 | [Exact package](https://www.nuget.org/packages/coverlet.MTP/10.1.1) | Exact license and compatibility pending |
| Gitleaks | 8.24.3 sandbox; 8.30.1 candidate | [Releases](https://github.com/gitleaks/gitleaks/releases) | Refresh fixture passed; maintenance/license review pending |
| Semgrep | 1.120.0 sandbox; 1.189.0 candidate | [Releases](https://github.com/semgrep/semgrep/releases) | Refresh fixture passed; license/inventory review pending |

Observed source paths: global.json, generated-library/global.json, generated-library/Directory.Packages.props, .github/workflows/security-acceptance.yml. Candidate evidence: [DevOps PR 57](https://github.com/Azesp/devops/pull/57).

Outstanding: inventory Templates and DevOps, resolved dependency graph, GitHub Actions, CycloneDX, Trivy, official upstream evidence and alternatives. Record exact source references and review dates before approval. Existing successful CI is functional evidence only.

## Additional observed pins

Templates dotnet/library/Directory.Packages.props matches sandbox xUnit, TRX and Coverlet versions. DevOps .github/workflows/dotnet-sbom.yml installs CycloneDX 5.2.0 ([package](https://www.nuget.org/packages/CycloneDX/5.2.0)); lifecycle, runtime and license review pending.

Observed action pins in SBOM workflow (not a complete action inventory):
- [checkout](https://github.com/actions/checkout/commit/11d5960a326750d5838078e36cf38b85af677262): 11d5960a326750d5838078e36cf38b85af677262
- [setup-dotnet](https://github.com/actions/setup-dotnet/commit/67a3573c9a986a3f9c594539f4ab511d57bb3ce9): 67a3573c9a986a3f9c594539f4ab511d57bb3ce9
- [upload-artifact](https://github.com/actions/upload-artifact/commit/ea165f8d65b6e75b540449e92b4886f43607fa02): ea165f8d65b6e75b540449e92b4886f43607fa02

Action release mapping, runner support and advisories pending. Container-security workflow accepts caller-provided Trivy digest; enumerate callers before declaring a version. SDK 10.0.x setup and latestFeature roll-forward are not exact servicing pins; capture resolved SDK in evidence. No adoption approvals.

## Upstream test stack evidence (2026-12-11)
- [xUnit 4.0.4](https://www.nuget.org/packages/xunit.v3/4.0.4): Apache-2.0, published Dec 4, 2026, exact xunit.v3.mtp-v2 4.0.4 dependency, net8.0 compatible with net10.0. Latest listed stable in inspected metadata.
- [Coverlet MTP 10.1.1](https://www.nuget.org/packages/coverlet.MTP/10.1.1): MIT, published Nov 15, 2026; latest listed stable on [registry](https://www.nuget.org/packages/coverlet.MTP/). net10.0 dependency minimum MTP 2.5.2. Native threshold enforcement and report merging are not supported; implement external fail-closed threshold gate without VSTest fallback.
- [TRX Report 2.5.3](https://www.nuget.org/packages/Microsoft.Testing.Extensions.TrxReport): MIT, published Nov 11, 2026, latest listed stable in inspected metadata.
Recent releases indicate activity, not a formal support guarantee. Existing sandbox CI provides functional evidence. Exact resolved transitive graph, security advisories, upstream support policy, alternatives and reviewer approval remain outstanding. No pin changes.

## CycloneDX preliminary review (2026-12-11)
[5.2.0 registry metadata](https://www.nuget.org/packages/CycloneDX/5.2.0) lists Apache-2.0, release 2025-04-27, net8/net9 assets and newer stable 6.3.2 (2026-11-20). [Upstream release notes](https://github.com/CycloneDX/cyclonedx-dotnet/releases) document 6.0 breaking CLI and runtime changes. [Current upstream README](https://github.com/CycloneDX/cyclonedx-dotnet/blob/master/README.md) describes development/test dependency scope classification and .NET 10 support; verify these at exact candidate tag, not master alone. Candidate 6.3.2 is not approved: exact license, lifecycle, advisories, runtime assets, alternatives and CLI compatibility pending. Compare output with existing SPDX export, license enforcement and transitive inventory fixtures before changing any pin. Existing 5.2.0 is older, not proven unsupported. No version change.

## Active GitHub Actions exact-revision license evidence (2026-12-11)
Retrieved official upstream LICENSE files at the exact adopted commits; each identifies MIT, GitHub Inc. and contributors. Standalone CI use is within the upstream MIT grant; retain notices if redistributing. No proprietary exception needed for these upstream licenses.

| Action | Exact upstream license |
|---|---|
| checkout | [MIT](https://github.com/actions/checkout/blob/11d5960a326750d5838078e36cf38b85af677262/LICENSE) |
| setup-dotnet | [MIT](https://github.com/actions/setup-dotnet/blob/67a3573c9a986a3f9c594539f4ab511d57bb3ce9/LICENSE) |
| upload-artifact | [MIT](https://github.com/actions/upload-artifact/blob/ea165f8d65b6e75b540449e92b4886f43607fa02/LICENSE) |
| download-artifact | [MIT](https://github.com/actions/download-artifact/blob/d3f86a106a0bac45b974a628896c90dbdf5c8093/LICENSE) |

This verifies upstream license terms only, not bundled dependency notices, complete action inventory, lifecycle, security or formal approval. Existing package metadata evidence covers xUnit, TRX, Coverlet and CycloneDX; remaining active-tool review must reconcile SDK and resolved dependency evidence. Candidate scanner adoption is nonblocking under PR #69; no exceptions authorized.

## Resolved SDK license evidence (2026-12-11)
Template generation [run 48706315333](https://github.com/Azesp/templates/actions/runs/48706315333/job/149718297718) logs show Microsoft builds.dotnet.microsoft.com Linux x64 SDK archive 10.0.405 downloaded and installed; generated test/pack passed. Baseline global.json 10.0.100 is not the resolved install version. Retrieved upstream [v10.0.405 LICENSE.TXT](https://github.com/dotnet/sdk/blob/v10.0.405/LICENSE.TXT): MIT, .NET Foundation and contributors. Retrieved [source third-party notices](https://github.com/dotnet/sdk/blob/v10.0.405/THIRD-PARTY-NOTICES.TXT); this source file does not establish the complete binary distribution notices. Review binary archive notices and resolved SDK/runtime inventory separately; no pin change or proprietary exception. SDK source license verified, full binary inventory and formal approval remain pending.

## Independently inspected resolved template SBOM (2026-12-11)
[Template reusable workflow run 48706315594](https://github.com/Azesp/templates/actions/runs/48706315594), exact PR #21 head 849b4cd024b7db427913edde17b44a91951b00db. Downloaded [artifact 16483089331](https://github.com/Azesp/templates/actions/runs/48706315594/artifacts/16483089331) and independently parsed ZIP contents: bom.json, bom.spdx.json, license-compliance.json. CycloneDX components: 29 total, 20 MIT and 9 Apache-2.0, no other license identifiers in component entries. Compliance JSON passed=true, findings=[]; SBOM job 149718299088 succeeded. This verifies reported template dependency inventory and policy result, not independent upstream license verification of every package, binary SDK/action/tool bundled notices or completeness of inventory. No exceptions or pin changes.

## Current sandbox and template readback (2026-12-11)

Compared [sandbox main workflow](https://github.com/Azesp/factory-sandbox/blob/c91e31663df4973df5dc646df8a2cbc72cb78d24/.github/workflows/sandbox-quality.yml) with [template main workflow](https://github.com/Azesp/templates/blob/30841f330e1e61c5f47d6b8c4798266ca42d0b37/dotnet/library/.github/workflows/quality.yml). All eight reusable workflow references match and use exact SHAs. The test-stack package pins still match. The [adopted SBOM workflow](https://github.com/Azesp/devops/blob/f168baa1eb4cbe196dab2c9c6fddeeb79c112d48/.github/workflows/dotnet-sbom.yml) installs CycloneDX 5.2.0. Checked the [official exact-tag LICENSE](https://github.com/CycloneDX/cyclonedx-dotnet/blob/v5.2.0/LICENSE), which contains Apache-2.0 terms and corroborates the NuGet metadata. [Sandbox run 48819386832](https://github.com/Azesp/factory-sandbox/actions/runs/48819386832) passed all seven published categories, including SBOM. Exact binary distribution notices, full active-action inventory, resolved SDK servicing/advisories for the current run, and formal suitability remain open. No pin or exception changes. The optional [6.3.2 candidate PR](https://github.com/Azesp/azesp-governance/pull/57) remains separate.

## Active quality and publisher runtime readback (2026-12-11)

The [sandbox quality](https://github.com/Azesp/factory-sandbox/blob/c91e31663df4973df5dc646df8a2cbc72cb78d24/.github/workflows/sandbox-quality.yml) and [publisher](https://github.com/Azesp/factory-sandbox/blob/c91e31663df4973df5dc646df8a2cbc72cb78d24/.github/workflows/publish-sandbox-quality.yml) and the corresponding [public template quality](https://github.com/Azesp/templates/blob/30841f330e1e61c5f47d6b8c4798266ca42d0b37/dotnet/library/.github/workflows/quality.yml) and [publisher](https://github.com/Azesp/templates/blob/30841f330e1e61c5f47d6b8c4798266ca42d0b37/dotnet/library/.github/workflows/publish-quality.yml) resolve to nine distinct pinned reusable workflow files. The four entry files and those nine callees contain the four upstream action revisions below. This scope covers the quality and PR-comment publisher chains. It does not include factory provisioning, optional security acceptance, or database integration workflows.

| Action | Adopted manifest | Latest upstream alternative observed | Alternative evidence |
| --- | --- | --- | --- |
| actions/checkout | [Node 20 manifest](https://github.com/actions/checkout/blob/11d5960a326750d5838078e36cf38b85af677262/action.yml) | [v7.0.1](https://github.com/actions/checkout/releases/tag/v7.0.1) | [Node 24 manifest](https://github.com/actions/checkout/blob/3d3c42e5aac5ba805825da76410c181273ba90b1/action.yml), [MIT grant](https://github.com/actions/checkout/blob/3d3c42e5aac5ba805825da76410c181273ba90b1/LICENSE) |
| actions/setup-dotnet | [Node 20 manifest](https://github.com/actions/setup-dotnet/blob/67a3573c9a986a3f9c594539f4ab511d57bb3ce9/action.yml) | [v6.1.0](https://github.com/actions/setup-dotnet/releases/tag/v6.1.0) | [Node 24 manifest](https://github.com/actions/setup-dotnet/blob/0f4a354dd5547a28c70b7853dbd95d5b67886e73/action.yml), [MIT grant](https://github.com/actions/setup-dotnet/blob/0f4a354dd5547a28c70b7853dbd95d5b67886e73/LICENSE) |
| actions/upload-artifact | [Node 20 manifest](https://github.com/actions/upload-artifact/blob/ea165f8d65b6e75b540449e92b4886f43607fa02/action.yml) | [v7.0.2](https://github.com/actions/upload-artifact/releases/tag/v7.0.2) | [Node 24 manifest](https://github.com/actions/upload-artifact/blob/cf430e030ddbb5b0abf93d22962f4752f3646cd9/action.yml), [MIT grant](https://github.com/actions/upload-artifact/blob/cf430e030ddbb5b0abf93d22962f4752f3646cd9/LICENSE) |
| actions/download-artifact | [Node 20 manifest](https://github.com/actions/download-artifact/blob/d3f86a106a0bac45b974a628896c90dbdf5c8093/action.yml) | [v8.0.2](https://github.com/actions/download-artifact/releases/tag/v8.0.2) | [Node 24 manifest](https://github.com/actions/download-artifact/blob/9000827ccba6bdab643e8b6fd33ac0654aef8333/action.yml), [MIT grant](https://github.com/actions/download-artifact/blob/9000827ccba6bdab643e8b6fd33ac0654aef8333/LICENSE) |

GitHub's [build job](https://github.com/Azesp/factory-sandbox/actions/runs/48821057010/job/150109684423) and [consolidation job](https://github.com/Azesp/factory-sandbox/actions/runs/48821057010/job/150110069582) together report that all four of the adopted Node 20 actions were forced to run on Node 24. All eight jobs passed at sandbox main `c91e31663df4973df5dc646df8a2cbc72cb78d24`. The [Node.js schedule](https://github.com/nodejs/Release/blob/main/schedule.json) lists Node 20 end of life on 2026-04-30 and Node 24 support through 2028-04-30. [GitHub's migration notice](https://github.blog/changelog/2025-09-19-deprecation-of-node-20-on-github-actions-runners/) covers the runner transition. The successful run verifies the effective runtime in that run. For R01 disposition, review replacement pins and exercise a disposable producer/consumer fixture covering artifact upload/download, consolidated counts and negative gates. The alternatives above are discovery evidence. Their bundled notices, advisories and release-specific behavior, including checkout credentials and artifact compatibility, remain to be verified before selection. No pins were changed.

The [SBOM job](https://github.com/Azesp/factory-sandbox/actions/runs/48821057010/job/150109683802), [build job](https://github.com/Azesp/factory-sandbox/actions/runs/48821057010/job/150109684423), [quality job](https://github.com/Azesp/factory-sandbox/actions/runs/48821057010/job/150109684323) and [dependency audit](https://github.com/Azesp/factory-sandbox/actions/runs/48821057010/job/150109684617) logs corroborate SDK 10.0.405 with runtime 10.0.16 on Ubuntu 26.04 Linux x64. The SBOM log confirms CycloneDX 5.2.0 installed. Microsoft's [10.0 release metadata](https://github.com/dotnet/core/blob/main/release-notes/10.0/releases.json) identifies 10.0.405 as the current security SDK release on the review date, published 2026-12-08, and .NET 10 support through 2028-11-14. It provides a SHA-512 for the Linux x64 archive. The observed logs identify the archive and version. Binary digest verification and distribution notice inspection remain open. The successful dependency audit is specific to the sandbox package graph and its high/critical threshold.

## SDK binary and isolated action evidence (2026-12-11)

See the [R01 binary and action evidence](../planning/assessments/GOODLOOKS-R01-BINARY-AND-ACTION-EVIDENCE.md) for verified archive hashes and notices, exact candidate bundled license and advisory findings, and [validation run 48855113286](https://github.com/Azesp/azesp-governance/actions/runs/48855113286). The candidate single-artifact download layout differs from the adopted action. Candidate approval and full publisher validation remain open.
