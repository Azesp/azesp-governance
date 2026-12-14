---
name: shared-knowledge
description: Capture reusable engineering knowledge at task checkpoints.
---
# Shared knowledge
Before implementation search governance skills and relevant repository instructions. At each checkpoint record reusable discoveries, verified commands, failure modes, prerequisites, evidence and limitations. Add or improve a skill through an issue-linked governance PR, with independent review. Record provenance and avoid duplicates. Keep product code in its owning repository. Never commit secrets, private data, raw transcripts or temporary logs. If no reusable learning exists record that in the task handover. Do not claim unverified techniques as accepted.

## Local refresh verification (#212)
When changing the sync wrappers, run `python scripts/test-sync-organization.py`
with Git and Bash on Linux or PowerShell on Windows. The disposable upstream
tracks paths ignored by a clean local clone. Require identical local HEAD and
bytes, including a directory/file collision, and the exact incoming commit
even with a narrow fetch refspec. A clean porcelain result cannot demonstrate
that ignored data is safe. No workspace refresh is needed for this test.

For installer changes also run `python -I -B scripts/test-local-bootstrap.py`.
Check both an absent destination and an existing customized one. A missing
leaf can still have a linked parent. Exercise the Windows junction and Linux
link cases and verify the target remains empty. A failed clone may leave
a reserved directory. Preserve it for manual reconciliation (#211 B01–B04).

For #212 discovery on GitHub CLI 2.46, use paginated API output with
`--jq '.[] | @json'`. That version rejects `--slurp`. Parse the full
result before touching repositories. Test a malformed final record and
an unsuccessful CLI exit. Verify every checkout HEAD before and after
an authorized fetch-only run. A missing checkout grants no clone permission.
