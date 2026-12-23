---
name: repository-hygiene
description: Apply Azesp repository hygiene practices.
---
# repository hygiene

Trigger: repository creation, file changes and pre-commit. Inspect git status, tracked files, ignore rules and staged diff. Apply stack-specific exclusions: .NET bin/ obj/ TestResults/ .vs/; React node_modules/ dist/ build/ coverage/ .next/; Python __pycache__/ .venv/; Java target/ .gradle/; mobile generated build outputs. Exclude local secrets, logs and generated CI evidence; preserve lockfiles, migrations, intentional fixtures, approved generated source and .env.example without secrets. Do not blindly git add all, delete user files or rewrite history. For already tracked generated files inspect ownership and use scoped git rm --cached only when authorized; secret exposure requires incident handling, not merely ignore rules. Validate with git check-ignore and git ls-files, test positive and negative fixtures in disposable repository. Document exceptions and evidence.

## Provenance and validation
Governance #225; lessons from TestOps #13. Candidate guidance pending independent review and executable Sandbox validation. Existing approved standards and pins take precedence.
