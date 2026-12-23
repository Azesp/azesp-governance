---
name: engineering-reporting
description: Implement and verify shared evidence producers, publication and adoption.
---
# Engineering reporting

Use for workflow, metadata, parser, dashboard and adoption changes. Read [minimum evidence](../../standards/engineering-quality-reporting.md) and the relevant stack skill. Start from the current reviewed DevOps SHA and an empty run directory.

1. Capture restore and build independently. Inspect MSBuild ProjectStarted and ProjectFinished by event context and target. Use measured elapsed time only. Check warning, compile failure and restore failure separately.
2. Follow [native testing](../dotnet-build-test/SKILL.md). Name new tests Subject_Condition_ExpectedResult and require a plain-language description explaining the observable guarantee. Use xUnit v3 Trait keys Description, Category (Unit, Integration, Regression, Contract, Security or Performance) and Scenario (Positive or Negative). Inspect real reporter output before relying on trait transport. If dropped, require a reviewed metadata mapping keyed by assembly and qualified method, with case keys for distinct descriptions. Mark absent or ambiguous values unavailable. Never infer prose from a method name.
3. Join TRX results within each file by testId to UnitTest.id and verify executionId against Execution.id when present. Preserve case identity. Check failed, skipped, cancelled, aborted, not executed and unknown outcomes. Compare counters and process status. Inspect Coverlet.MTP production classes, branch totals and exclusions against configured thresholds.
4. From DevOps run the following, using the exact candidate run and repository. Keep downloads in a private temporary directory.

       python3 -B -m unittest discover -s reporting
       gh run view "$RUN" --repo "$REPO" --json headSha,attempt,jobs
       gh run download "$RUN" --repo "$REPO" --dir "$EVIDENCE_DIR"
       find "$EVIDENCE_DIR" -name report.json -exec python3 -m json.tool {} /dev/null \;

5. Validate each envelope against reporting/schemas/report-v1.schema.json and run consolidation. Open offline HTML and verify drill-down, escaping, links and timing against native evidence. Replay missing, malformed, stale, injection and upstream failure cases in Sandbox. Require failed gates with safe diagnostics and one updated PR comment on rerun. Record exact SHA, artifact IDs, expiry and independent review before pinning through Templates.

Source: Governance #37 and DevOps #60. A green job alone cannot establish acceptance.

## Native reporter verification

DevOps #84 at ce78ae873fa0160406d382c1a1adf3477c3d523a, [run 51277000659](https://github.com/Azesp/devops/actions/runs/51277000659), verified xunit.v3 4.0.4 and Microsoft.Testing.Extensions.TrxReport 2.5.3 on SDK 10.0.405. The downloaded test-details.json retained the Description property and Unit category for ReportTests.PassingTest. Use [Trait("Description", "Adding two and two returns four.")] above the method alongside a Category and Scenario trait. Recheck property transport when versions change. Coverage project references may use different package and assembly names. Verify the project's AssemblyName or project filename against Cobertura, never just its package ID.
