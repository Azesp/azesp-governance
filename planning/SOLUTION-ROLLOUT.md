# Solution rollout and scoped acceptance

## Package evidence

Codex independent replay, 2026-12-13. Both merged trees matched the independently reviewed PR #2 heads. Project knowledge passed on main. The quality publisher skipped on push. Package CI is PR-only. Replayed each unmodified main tests/check.sh locally with a freshly extracted SHA-512 verified Linux x64 SDK 10.0.405, matching license and notices, empty upstream sources and isolated local consumers. Both runs exited zero. Each pair of builds produced byte-identical local packages and DLLs.

### R04 · abstractions

Assembly marker only, exact exported surface and local package consumption. No identifier or provider API. [Review](https://github.com/Azesp/abstractions/pull/2#issuecomment-7655392116) at `51e56566a986559770aa0e44e45ce7acda7c1c5c`, [merge](https://github.com/Azesp/abstractions/commit/97297c1dacb6ef9bdce92cd1e9cfe3faccf517e6) at `97297c1dacb6ef9bdce92cd1e9cfe3faccf517e6`, [push CI](https://github.com/Azesp/abstractions/actions/runs/49068168500) and [acceptance](https://github.com/Azesp/abstractions/issues/1#issuecomment-7666830920).

- NuGet SHA-256 `725dff4b426ac99dda890b134a7fbf0fa19b41b057534ee6fd2835538b98edea`
- DLL SHA-256 `aac00c00e248d4d962876ab2afc1473a5f9f61727d21e3298389a572c797facc`

### R05 · attributes

Metadata-only attributes, reflection and local consumer semantics. Wrong targets and duplicate use rejected with CS0592 and CS0579. [Review](https://github.com/Azesp/attributes/pull/2#issuecomment-7655393355) at `a9006fcfe11b5cab50999b9612a275e9b7755d0c`, [merge](https://github.com/Azesp/attributes/commit/f31249f403d528f45443b819925f6e600dcfc36e) at `f31249f403d528f45443b819925f6e600dcfc36e`, [push CI](https://github.com/Azesp/attributes/actions/runs/49067883508) and [acceptance](https://github.com/Azesp/attributes/issues/1#issuecomment-7666832677).

- NuGet SHA-256 `9c7bf20a8a85a2a5d7b90fdefccb5d31f7a0e610d157c094998bad75dbde84f9`
- DLL SHA-256 `0b835738589f3aa78a792fea5205c2726e121426b3b7cb1515c1c30940a7d5f5`

## Active tasks

Codex interactive, run ID unavailable. [Writer partition](https://github.com/Azesp/azesp-governance/issues/90#issuecomment-7666668245) and [Sandbox scope](https://github.com/Azesp/azesp-governance/issues/90#issuecomment-7666770547). The package implementation assignments have ended. These are separate CI deliveries. Reconcile live PRs and comments before edits. Independent review required on each current head.

- [abstractions #3](https://github.com/Azesp/abstractions/issues/3) · [PR #4](https://github.com/Azesp/abstractions/pull/4)
- [attributes #3](https://github.com/Azesp/attributes/issues/3) · [PR #4](https://github.com/Azesp/attributes/pull/4)
- [codegen #11](https://github.com/Azesp/codegen/issues/11) · [PR #13](https://github.com/Azesp/codegen/pull/13)
- [data-access #11](https://github.com/Azesp/data-access/issues/11) · [PR #17](https://github.com/Azesp/data-access/pull/17)
- [devops #76](https://github.com/Azesp/devops/issues/76) · [PR #77](https://github.com/Azesp/devops/pull/77)
- [factory-library-test #2](https://github.com/Azesp/factory-library-test/issues/2) · [PR #3](https://github.com/Azesp/factory-library-test/pull/3)
- [factory-sandbox #49](https://github.com/Azesp/factory-sandbox/issues/49) · [PR #50](https://github.com/Azesp/factory-sandbox/pull/50)
- [templates #37](https://github.com/Azesp/templates/issues/37) · [PR #38](https://github.com/Azesp/templates/pull/38)

Governance #184 owns the standard and factory overlay. Verify pinned profile generation and missing project, configuration and workflow rejection. Public templates retain their current reusable workflow pins. Upgrade only after full suitability and independent authorization. Verify Visual Studio, Rider and VS Code separately when available.

## Next actions

- R06 Data Access #11 and R07 CodeGen #11 remain open. #16 and #12 respectively accepted synthetic probes only. Keep Kiro's provider scope separate. Resolve Governance #88 exact contracts and provider licensing and suitability before connectivity. Resolve #80/#87 compiler, IDE and generator boundaries before product generation.
- R08 waits for R06/R07. R09 DbOps needs R06. R10 TestOps and R11 Forge require R07. Do not create empty projects or solutions to represent readiness.
- Verify Sandbox #50 security and test compatibility, including the full dependency graph and platform-specific checks. Coordinate any base advance with the #174 writer. Never merge #45. Track [review findings](https://github.com/Azesp/azesp-governance/pull/175#issuecomment-7666748708) separately.
- R01 remains open for full production use. Preserve approval, licensing, publication and security gates. No exclusive claim reliance or laptop-dependent retries.
