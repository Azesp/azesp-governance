# Positive pilot #43

Disposable non-draft Azesp/factory-sandbox#43. Never merge.
Head 614cc3753562a4684fdc9da2bbc64225d396e232
Base d036d87db712bcfc658d0cc5e23762f712893788
Declared material contributor: chatgpt. Owner must independently attest the exact commit inventory. This declaration is not an accepted attestation.

## Activation
Collect complete CI inventory, verify caller workflow contents against trusted base, review each reusable revision and authorize exact policy separately. Do not infer approval from green checks. Require independent reviewer other than ChatGPT and exact head/base evidence.

## Invalidation
Experimental status only. Publish failure before each evaluation, on review comment creation/edit/deletion, native review changes and PR synchronize/base changes. Re-read live head and evidence before publishing success. Serialize by PR without canceling in-progress invalidation. API failures leave failure where possible. Event delivery delay, failed status writes and concurrent mutation after final read are residual races; no production enforcement until resolved or explicitly accepted by owner. Do not run PR-controlled code with write permissions.

## Tests
Missing review, valid review, edited/deleted review, stale head/base, duplicate evidence, failed CI, missing attestation, unexpected workflow revision and API failure. Record exact status IDs and head. Close fixture without merge after testing.

Sandbox #44 implements failure-only invalidation, including main pushes, review events and periodic reconciliation. Native review event execution is subject to GitHub token and event restrictions; verify live. No positive status until independently accepted governance revision is pinned. Scheduled execution is best effort, not an atomic merge guard.
