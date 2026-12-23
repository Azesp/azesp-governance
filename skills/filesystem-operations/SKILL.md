---
name: filesystem-operations
description: Apply Azesp filesystem operations practices.
---
# Filesystem operations
Trigger: local file read/write/search/delete or workspace refresh. Follow central local workspace and shared-knowledge rules. Resolve paths and reject symlink/junction escapes before writes. Preserve dirty trees, ignored user files and other agents' work. Use native tools or PowerShell/Bash as appropriate; GitHub CLI is for remote operations.
PowerShell: Get-Content -LiteralPath $path -Raw; Get-ChildItem -LiteralPath $dir; Test-Path -LiteralPath $path; use ConvertFrom-Json and ConvertTo-Json -Depth 100 for JSON; Set-Content -LiteralPath $path -Encoding utf8 for approved text writes. Bash: cat -- "$path", rg -- pattern "$dir", test -f "$path"; use scoped patch tools for edits. Verify encoding, line endings, JSON parse and diff after writes. Copy/move only reviewed paths; delete only own generated files within authorized root, never recursive destructive cleanup or automatic reset/stash. Inspect git status and staged diff; ignore build outputs, caches and secrets, preserve intentional fixtures. Record failures and stop on uncertain ownership or path resolution. Verify using disposable fixtures, including linked parent paths and existing user data.

## Provenance and validation
Adapted from TestOps PR #13 at 193de246b6f5acdbf02f4a98ade538495833aa5c; Governance #225. Candidate guidance pending independent review and executable Sandbox validation; examples not independently executed by author. Existing governance and approved pins take precedence.
