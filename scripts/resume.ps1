$ErrorActionPreference = 'Stop'
if (-not $env:AZESP_GOVERNANCE) { throw 'Set AZESP_GOVERNANCE to trusted governance clone' }
& python -I -B (Join-Path $PSScriptRoot 'local-bootstrap.py') --read-only
if ($LASTEXITCODE -ne 0) { throw 'Governance preflight incomplete' }
