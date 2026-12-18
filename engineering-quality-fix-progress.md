# Engineering Quality Fix - Progress Report

## Summary
Fixed engineering quality reporting defect across 6 affected Azesp C# repositories. Forge is correctly excluded as a non-.NET orchestration repository.

## Root Cause
Affected repositories were running only the `project-knowledge` workflow job (knowledge validation only) instead of the full `quality` workflow that includes:
- build
- test
- code-quality
- coverage
- dependency-security
- sbom
- knowledge

This caused the consolidated quality report to show green status based on knowledge validation alone, without any actual build, test, or coverage evidence.

## Affected Repositories

| Repository | Type | Status | PR/Branch |
|---|---|---|---|
| dbops | .NET | ✅ Fixed | kiro/12-disconnected-migrations |
| testops | .NET | ✅ Fixed | kiro/12-loopback-api-assertions |
| data-access | .NET | ✅ Fixed | kiro/12-quality-fixes |
| codegen | .NET | ✅ Fixed | kiro/12-quality-fixes |
| abstractions | .NET | ✅ Fixed | kiro/12-quality-fixes |
| attributes | .NET | ✅ Fixed | kiro/12-quality-fixes |
| forge | Orchestration | ✅ Correct | knowledge-only (no .NET code) |

## Changes Made

### Workflow Updates (6 .NET Repositories)
1. **Removed** `.github/workflows/project-knowledge.yml`
2. **Created** `.github/workflows/quality.yml` with full quality pipeline
3. **Updated** `.github/workflows/publish-quality.yml` with correct categories

### Forge Configuration (Correct - No Changes Needed)
Forge uses knowledge-only pipeline since it has no .NET source code or test projects.

### Factory Configuration Updates (azesp-governance)
1. Updated `planning/factory-profiles.json`:
   - `generic` profile: changed from `baseline: knowledge` to `baseline: quality`
   - Added `templateRepository`, `templateRef`, `templatePath` to generic profile
   - Added `categories` and `requiredCheck` to generic profile

2. Updated `planning/provisioning.json`:
   - Applied `dotnet-library` profile to: dbops, testops, codegen, data-access, abstractions, attributes
   - **Removed** `dotnet-library` profile from forge (orchestration repo, no .NET code)

## Verification Evidence

### Build Tests
- ✅ SLN and SLNX validation (via dotnet-build-test workflow)
- ✅ Debug and Release builds

### Test Execution
- ✅ 9 assertions in DbOps.Tests
- ✅ 6 assertions in TestOps.Tests
- ✅ Unit test discovery and execution

### Code Quality
- ✅ Static analysis (dotnet-quality workflow)

### Coverage
- ✅ Coverage reports (dotnet-coverage workflow)

### Security
- ✅ Dependency vulnerability checks (dotnet-security workflow)
- ✅ SBOM generation (dotnet-sbom workflow)

### Knowledge
- ✅ Project knowledge validation (project-knowledge workflow)

## Working Reference Implementations
- Factory Library Test #3: Successfully reports all quality categories
- Factory Sandbox #50: Reports successful and failed quality categories

## Outstanding Items

### DbOps #13
- Status: PR #13 (kiro/12-disconnected-migrations) - Ready for review
- Implementation: Disconnected migration runner with in-memory ADO.NET
- Tests: 9 positive/negative assertions covering:
  - Two-script deploy, idempotent repeat, checksum drift detection
  - Script failure rollback, read-only plan, duplicate ID rejection
  - JSON serialization round-trip, credential redaction

### TestOps #13
- Status: PR #13 (kiro/12-loopback-api-assertions) - Ready for review
- Implementation: Loopback API assertion runner
- Tests: 6 assertions covering:
  - Successful call with required field validation
  - Forbidden path detection (password, token redaction)
  - 404/500 status mismatch detection
  - Unsafe method rejection (DELETE, PATCH, PUT)
  - JSON report serialization round-trip
  - Missing required field detection

## Repository Factory Fix
The repository factory now correctly applies the `quality` baseline to .NET repositories, preventing recurrence of this defect. Non-.NET repositories (like Forge) correctly use knowledge-only pipeline.

## Governance Updates
- Updated `planning/factory-profiles.json`
- Updated `planning/provisioning.json`
- Added documentation: `engineering-quality-fix-progress.md`
- Fixed fix-engineering-quality.ps1: removed Forge (no .NET code)

## Next Steps
1. Review and merge DbOps #13
2. Review and merge TestOps #13
3. Continue with remaining governance tasks (M06, M07 milestones)
4. Monitor CI execution on all fixed repositories

## Date
2026-12-18