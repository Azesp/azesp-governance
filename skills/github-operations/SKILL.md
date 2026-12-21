---
name: github-operations
description: Apply Azesp github operations practices.
---
# GitHub operations
Trigger: issues, PRs, CI, artifacts or reviews. Use existing authenticated gh/Git or approved connector; never read/print tokens or require broad PAT scope. Parameterize repository, PR and run IDs. Verify authorization and canonical remote. Refresh exact head before review or push.
Examples (Bash; PowerShell equivalent with variables):
```bash
gh pr view "$PR" --repo "$REPO" --json headRefOid,baseRefOid,body,state
gh api --paginate "repos/$REPO/issues/$PR/comments"
gh api --paginate "repos/$REPO/pulls/$PR/comments"
gh api --paginate "repos/$REPO/pulls/$PR/reviews"
gh api "repos/$REPO/commits/$HEAD/check-runs"
gh api --paginate "repos/$REPO/actions/runs?head_sha=$HEAD"
gh run view "$RUN" --repo "$REPO" --json headSha,conclusion,jobs
gh run download "$RUN" --repo "$REPO" --dir "$EVIDENCE_DIR"
```
Set HEAD from PR response and verify run head, attempt, expected jobs and actual artifacts; never infer success from comment text. Handle pagination, API errors, expiry and missing artifacts explicitly. Inspect downloaded archives safely; do not execute untrusted contents. Select latest comment by timestamp and identity, not per_page=1. Use gh pr comment with reviewed body file or approved connector; preserve managed report comments and never overwrite another author's content. Read back mutations. No direct main pushes, self-approval or merge. Record exact SHA, run, evidence and limitations.

## Provenance and validation
Adapted from TestOps PR #13 at 193de246b6f5acdbf02f4a98ade538495833aa5c; Governance #225. Candidate guidance pending independent review and executable Sandbox validation; examples not independently executed by author. Existing governance and approved pins take precedence.
