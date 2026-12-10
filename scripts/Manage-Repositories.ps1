[CmdletBinding()]
param(
    [ValidateSet('List','Plan','Apply')][string]$Action = 'Plan',
    [string]$Confirmation,
    [ValidateSet('Configured','public','private')][string]$TargetVisibility = 'Configured',
    [string]$PolicyPath = (Join-Path $PSScriptRoot '../config/repository-policy.json')
)
$ErrorActionPreference = 'Stop'
function Invoke-Gh {
    param([string[]]$Arguments)
    $result = & gh @Arguments
    if ($LASTEXITCODE -ne 0) { throw "GitHub CLI request failed." }
    return ($result -join "`n")
}
$policy = Get-Content -Raw -LiteralPath $PolicyPath | ConvertFrom-Json
$org = $policy.organization
$v = $policy.repository.visibility
if ($org -ne 'Azesp' -or $v.default -notin @('public','private') -or $v.require_approval -ne $true) { throw 'Invalid policy.' }
$pages = Invoke-Gh -Arguments @('api','--paginate','--slurp',"orgs/$org/repos?type=all&per_page=100") | ConvertFrom-Json -NoEnumerate
$plan = @(foreach ($page in $pages) {
    foreach ($repo in $page) {
        $target = if ($TargetVisibility -eq 'Configured') { $v.default } else { $TargetVisibility }
        $override = $v.overrides.PSObject.Properties[$repo.name]
        if ($override) { $target = $override.Value }
        if ($target -notin @('public','private')) { throw "Invalid target for $($repo.name)" }
        $excluded = $repo.name -in $v.exclusions
        [pscustomobject]@{ Name=$repo.name; Current=$repo.visibility; Target=$target; Excluded=$excluded; Admin=($repo.permissions.admin -eq $true); Fork=$repo.fork; Archived=$repo.archived }
    }
})
$plan | Format-Table | Out-Host
if ($Action -ne 'Apply') { return }
if ($v.apply_to_existing -ne $true) { throw 'Existing repository changes disabled.' }
$changes = @($plan | Where-Object { -not $_.Excluded -and $_.Current -ne $_.Target })
if ($changes.Count -eq 0) { return }
if (@($changes | Where-Object { -not $_.Admin -or $_.Fork -or $_.Archived }).Count) { throw 'Plan contains repositories requiring manual administrative review.' }
Write-Warning 'Public release is irreversible for existing copies. Private conversion can affect Actions, forks and branch protection. Review all repositories before proceeding.'
if (-not $Confirmation) { $Confirmation = Read-Host "Type APPLY $org to approve the displayed plan" }
if ($Confirmation -cne "APPLY $org") { throw 'Cancelled.' }
$log = Join-Path (Get-Location) ("visibility-audit-" + (Get-Date -Format 'yyyyMMdd-HHmmss') + ".jsonl")
foreach ($item in $changes) {
    $path = "repos/$org/$($item.Name)"
    $before = Invoke-Gh -Arguments @('api',$path) | ConvertFrom-Json
    if ($before.visibility -ne $item.Current -or $before.permissions.admin -ne $true) { throw "Repository changed since plan: $($item.Name)" }
    @{repository=$item.Name; before=$item.Current; target=$item.Target; state='attempt'; utc=[DateTime]::UtcNow.ToString('o')} | ConvertTo-Json -Compress | Add-Content -LiteralPath $log
    $null = Invoke-Gh -Arguments @('api','-X','PATCH',$path,'-f',"visibility=$($item.Target)")
    $after = Invoke-Gh -Arguments @('api',$path) | ConvertFrom-Json
    if ($after.visibility -ne $item.Target) { throw "Verification failed: $($item.Name)" }
    @{repository=$item.Name; before=$item.Current; after=$after.visibility; state='verified'; utc=[DateTime]::UtcNow.ToString('o')} | ConvertTo-Json -Compress | Add-Content -LiteralPath $log
}
