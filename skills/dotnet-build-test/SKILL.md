---
name: dotnet-build-test
description: Apply Azesp dotnet build test practices.
---
# .NET build and test
Trigger: any .NET build, test, coverage or CI change. Read engineering standards, global.json, project files, approved dependency records and exact adopted DevOps workflow. Verify SDK with dotnet --info. Use .NET 10 native MTP, not MSTest/VSTest or dotnet run substitutes. Verify xUnit v3, TRX extension and Coverlet.MTP compatibility and licensing against accepted Sandbox fixtures; TestOps candidate versions 4.0.4, 2.5.3, 8.0.0 are not blanket approval. MTP executable test projects require OutputType Exe where runner requires it; configure global.json runner Microsoft.Testing.Platform.
From repository root set actual solution and test project paths, then restore, build Debug/Release and run:
```bash
dotnet test --project "$TEST_PROJECT" -c Release --report-trx --coverlet --coverlet-output-format cobertura --results-directory ./TestResults
```
Verify installed runner help and exact workflow flags before use. Example test in approved xUnit project:
```csharp
using Xunit;
public sealed class SampleTests
{
    [Fact]
    public void Addition_returns_expected_value() => Assert.Equal(4, 2 + 2);
}
```
Use real product assertions for delivery. Verify nonzero discovered tests, actual TRX counters and durations, production modules and valid Cobertura totals. Temporarily exercise a failing assertion in isolated fixture, restore and rerun; never fabricate results. Missing reports or zero tests are blockers. Keep bin/obj/TestResults and generated evidence out of Git. Record exact commands, SDK, head and CI links. Troubleshoot missing discovery by checking project/runner packages and OutputType, missing coverage by checking runner flags and output paths. Maintain project testing README with executable examples.

## Provenance and validation
Adapted from TestOps PR #13 at 193de246b6f5acdbf02f4a98ade538495833aa5c; Governance #225. Candidate guidance pending independent review and executable Sandbox validation; examples not independently executed by author. Existing governance and approved pins take precedence.
