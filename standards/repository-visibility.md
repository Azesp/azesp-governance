# Repository visibility policy

The authoritative configuration is config/repository-policy.json. Provisioners and agents must read it at creation time, honor per-repository overrides and explicit private requests, and fail closed if configuration is unavailable. Confidentiality and licensing restrictions take precedence.

Existing repositories may be reconciled only by explicitly approved administration using scripts/Manage-Repositories.ps1 (PowerShell 7 and authenticated GitHub CLI). Run List or Plan first; Apply requires typed confirmation, administrative access and a public-release review. Exclusions protect existing repositories. Changes are sequential, not atomic; inspect the local audit log and re-plan after any failure. Never run Apply automatically.

Public release cannot retract copies already obtained. Private conversion may affect Actions, forks and protection rules. Never commit credentials, personal data or confidential fixtures. Retain issue-first development, mandatory quality gates and foundation acceptance before DbDeploy or API Tester creation.
