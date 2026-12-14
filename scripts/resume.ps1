$ErrorActionPreference = 'Stop'
if (-not $env:AZESP_GOVERNANCE) { throw 'Set AZESP_GOVERNANCE to trusted governance clone' }
function Invoke-Git {
    & git @args
    if ($LASTEXITCODE -ne 0) { throw "Git failed: $args" }
}
Push-Location -LiteralPath $env:AZESP_GOVERNANCE
try {
    $origin = Invoke-Git remote get-url origin
    if ($origin -notin @('https://github.com/Azesp/azesp-governance','https://github.com/Azesp/azesp-governance.git','git@github.com:Azesp/azesp-governance.git')) { throw 'Unexpected governance origin' }
    Invoke-Git fetch --no-tags origin refs/heads/main
    $sha = Invoke-Git rev-parse FETCH_HEAD
    Write-Output "Governance revision: $sha"
    foreach ($path in @('AGENTS.md','planning/AGENT-REVIEW-PROTOCOL.md','planning/LOCAL-RESUME.md','planning/managed-steering.json')) {
        Write-Output "--- $path ---"
        Invoke-Git show "${sha}:$path"
    }
    Invoke-Git status --short
} finally { Pop-Location }
