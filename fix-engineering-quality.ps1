#!/usr/bin/env pwsh
# Fix engineering quality workflows for affected repositories
# This creates the full quality pipeline (build, test, quality, coverage, dependency-security, sbom, knowledge)

$repositories = @(
    @{Name="dbops"; Solution="Azesp.DbOps.sln"; TestProject="tests/Azesp.DbOps.Tests/Azesp.DbOps.Tests.csproj"},
    @{Name="testops"; Solution="Azesp.TestOps.sln"; TestProject="tests/Azesp.TestOps.Tests/Azesp.TestOps.Tests.csproj"},
    @{Name="data-access"; Solution="Azesp.Data.sln"; TestProject="tests/Azesp.Data.Tests/Azesp.Data.Tests.csproj"},
    @{Name="codegen"; Solution="Azesp.CodeGen.sln"; TestProject="tests/Azesp.CodeGen.Tests/Azesp.CodeGen.Tests.csproj"},
    @{Name="forge"; Solution="Azesp.Forge.sln"; TestProject="tests/Azesp.Forge.Tests/Azesp.Forge.Tests.csproj"},
    @{Name="abstractions"; Solution="Azesp.Abstractions.sln"; TestProject="tests/Azesp.Abstractions.Tests/Azesp.Abstractions.Tests.csproj"},
    @{Name="attributes"; Solution="Azesp.Attributes.sln"; TestProject="tests/Azesp.Attributes.Tests/Azesp.Attributes.Tests.csproj"}
)

$baseDir = "d:\repos\Azesp\repos"

foreach ($repo in $repositories) {
    Write-Host ""
    Write-Host "=== Processing $($repo.Name) ==="
    
    $repoPath = Join-Path $baseDir $repo.Name
    $workflowsPath = Join-Path $repoPath ".github\workflows"
    
    if (-not (Test-Path $workflowsPath)) {
        New-Item -ItemType Directory -Path $workflowsPath -Force | Out-Null
    }
    
    # Create quality.yml
    $qualityYaml = "name: Engineering quality
on:
  pull_request:
  push:
    branches: [main]
  workflow_dispatch:
permissions:
  contents: read
jobs:
  build:
    uses: Azesp/devops/.github/workflows/dotnet-build.yml@4e62e1abbe9a12c8eb9c676b9af3225c3a4e270e
    with:
      solution: $($repo.Solution)
  test:
    uses: Azesp/devops/.github/workflows/dotnet-build-test.yml@f168baa1eb4cbe196dab2c9c6fddeeb79c112d48
    with:
      solution: $($repo.Solution)
  quality:
    uses: Azesp/devops/.github/workflows/dotnet-quality.yml@f168baa1eb4cbe196dab2c9c6fddeeb79c112d48
    with:
      solution: $($repo.Solution)
  coverage:
    uses: Azesp/devops/.github/workflows/dotnet-coverage.yml@f168baa1eb4cbe196dab2c9c6fddeeb79c112d48
    with:
      project: $($repo.TestProject)
  dependency-security:
    uses: Azesp/devops/.github/workflows/dotnet-security.yml@f168baa1eb4cbe196dab2c9c6fddeeb79c112d48
    with:
      solution: $($repo.Solution)
  sbom:
    uses: Azesp/devops/.github/workflows/dotnet-sbom.yml@f168baa1eb4cbe196dab2c9c6fddeeb79c112d48
    with:
      solution: $($repo.Solution)
      contract-ref: f168baa1eb4cbe196dab2c9c6fddeeb79c112d48
  knowledge:
    uses: Azesp/azesp-governance/.github/workflows/project-knowledge.yml@f65ed045cf723c2a12a3e31f892d94289cef93b8
  consolidate:
    if: always()
    needs: [build, test, quality, coverage, dependency-security, sbom, knowledge]
    uses: Azesp/devops/.github/workflows/consolidated-report.yml@9985a028e175469cb470a7a9d2e557fefdd6c28c
    with:
      expected-categories: build test code-quality coverage dependency-security sbom knowledge"
    
    $qualityPath = Join-Path $workflowsPath "quality.yml"
    Set-Content -Path $qualityPath -Value $qualityYaml -Encoding utf8 -NoNewline
    Write-Host "Created quality.yml"
    
    # Update publish-quality.yml
    $publishYaml = "name: Publish engineering quality
on:
  workflow_run:
    workflows: [Engineering quality]
    types: [completed]
permissions:
  contents: read
  actions: read
  pull-requests: write
jobs:
  publish:
    uses: Azesp/devops/.github/workflows/publish-quality-comment.yml@9985a028e175469cb470a7a9d2e557fefdd6c28c
    with:
      source-workflow: Engineering quality
      source-workflow-path: .github/workflows/quality.yml
      expected-categories: build test code-quality coverage dependency-security sbom knowledge"
    
    $publishPath = Join-Path $workflowsPath "publish-quality.yml"
    Set-Content -Path $publishPath -Value $publishYaml -Encoding utf8 -NoNewline
    Write-Host "Updated publish-quality.yml"
    
    # Remove old project-knowledge.yml
    $oldPath = Join-Path $workflowsPath "project-knowledge.yml"
    if (Test-Path $oldPath) {
        Remove-Item $oldPath
        Write-Host "Removed project-knowledge.yml"
    }
    
    Write-Host "Done processing $($repo.Name)"
}

Write-Host ""
Write-Host "=== All repositories updated ==="