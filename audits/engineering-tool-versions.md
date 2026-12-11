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
