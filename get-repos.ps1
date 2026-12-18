$repos = @()
$page = 1
do {
    try {
        $url = "https://api.github.com/orgs/Azesp/repos?per_page=100&page=$page"
        $result = Invoke-RestMethod -Uri $url -Headers @{Authorization="token $env:GITHUB_TOKEN"} -Method Get -TimeoutSec 30
        if ($result.Count -eq 0) { break }
        $repos += $result
        $page++
    } catch {
        Write-Host "Error on page $page: $($_.Exception.Message)"
        break
    }
} while ($page -le 10)
$repos | Select-Object name,visibility | Format-Table
