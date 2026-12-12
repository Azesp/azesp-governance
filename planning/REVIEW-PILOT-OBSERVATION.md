# Live observation pilot

After independent acceptance and merge, dispatch Review pilot observation on main with an existing disposable factory-sandbox PR number. The workflow uses a repository-scoped read-only token; cross-repository access is not assumed. A 403 or 404 is a failed pilot, not permission to broaden credentials. If access fails, move observation into the sandbox repository under independent review.

Expected log: Observed repository/PR and exact head without authorization. Raw evidence is not uploaded or printed. Verify workflow revision and job conclusion. No status context is written. No branch rules change.

Next stage: sandbox-local experimental status context, distinct from Independent Review, with trusted workflow provenance and negative tests. Production activation remains blocked on merge-time invalidation and trusted contributor attribution.

Fixture: Azesp/factory-sandbox#40, draft, do not merge. Initial head 467f266dbcbd82ec6234fb7b45d0fb2891ef1eb7. Dispatch with pr_number=40 after workflow acceptance.
