# Solution validation

## Independent review follow-up (SOL-01 and SOL-02)

Inventory every C#, F# and VB project below the solution root, including generated source trees. Only .git, bin and obj directories are ignored. A nested project missing from both files must fail validation. Symlinks are unsupported.

Public same-repository PRs and main pushes only. Fork, unavailable head, private source, incomplete tree, submodule and mismatched archive inputs fail closed. The contents-read token is used only to request the immutable Git tree. The job checks each public archive file against its Git blob ID before running repository code. No privileged target event or fallback to a different revision.

The owner-directed Governance #184/#185 compatibility run reuses the existing pinned DevOps build-test workflow and its existing dependency graph for SLNX. The quality workflow retains canonical SLN restore, build and test. R01D authorizes only isolated dependency-free probes. It does not authorize external package adoption. No separate SDK download or external-feed restore is performed by the inventory job. Keep existing audit, SBOM, provider, licensing and independent review gates. Separate suitability approval remains mandatory for new dependencies or production adoption. IDE compatibility is unverified.
