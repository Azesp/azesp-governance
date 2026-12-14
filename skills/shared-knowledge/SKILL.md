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
