param([Parameter(Mandatory=$true)][string]$Workspace,[switch]$CloneMissing)
$ErrorActionPreference = 'Stop'
$arguments = @((Join-Path $PSScriptRoot 'sync-organization.py'), $Workspace)
if ($CloneMissing) { $arguments += '--clone-missing' }
& python @arguments
if ($LASTEXITCODE -ne 0) { throw 'Organization refresh incomplete' }
