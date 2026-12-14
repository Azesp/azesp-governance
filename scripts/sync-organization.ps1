param([Parameter(Mandatory=$true)][string]$Workspace,[string[]]$CloneMissing)
$ErrorActionPreference = 'Stop'
$arguments = @((Join-Path $PSScriptRoot 'sync-organization.py'), $Workspace)
if ($CloneMissing) { $arguments += '--clone-missing'; $arguments += $CloneMissing }
& python @arguments
if ($LASTEXITCODE -ne 0) { throw 'Organization refresh incomplete' }
