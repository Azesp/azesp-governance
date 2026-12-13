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

## Verified main rollout

Codex interactive follow-up under [#90](https://github.com/Azesp/azesp-governance/issues/90#issuecomment-7667637806). The eight rollout merges below had successful push workflows on these exact revisions. The package and compiler probes run on PRs only. Knowledge-only pushes are not a second package test. No publication, production adoption or IDE acceptance follows from these runs.

| Merged delivery | Main commit | Successful push workflows |
|---|---|---|
| [data-access #17](https://github.com/Azesp/data-access/pull/17) | [`0770d19863`](https://github.com/Azesp/data-access/commit/0770d19863d512981d5779dccf3d51b867726337) | [Project knowledge](https://github.com/Azesp/data-access/actions/runs/49077562250) |
| [codegen #13](https://github.com/Azesp/codegen/pull/13) | [`dd2c4a3dcb`](https://github.com/Azesp/codegen/commit/dd2c4a3dcb91f2c29be85a3044ec32f60a6fbdb1) | [Project knowledge](https://github.com/Azesp/codegen/actions/runs/49077567247) |
| [abstractions #4](https://github.com/Azesp/abstractions/pull/4) | [`4298915f5c`](https://github.com/Azesp/abstractions/commit/4298915f5c09afc166f29ae8f8caddb5fb615b5a) | [Project knowledge](https://github.com/Azesp/abstractions/actions/runs/49077551705) |
| [attributes #4](https://github.com/Azesp/attributes/pull/4) | [`ba8ab710ef`](https://github.com/Azesp/attributes/commit/ba8ab710effdc04fc0cab915a3e42ebfacf97812) | [Project knowledge](https://github.com/Azesp/attributes/actions/runs/49077557256) |
| [devops #77](https://github.com/Azesp/devops/pull/77) | [`fea0f3e58e`](https://github.com/Azesp/devops/commit/fea0f3e58ed8587b33c01fe7181cdf52eefb5f09) | [Validate pinned scanner fixtures](https://github.com/Azesp/devops/actions/runs/49077546071), [Validate security rules](https://github.com/Azesp/devops/actions/runs/49077546247), [Legacy reusable workflow contracts](https://github.com/Azesp/devops/actions/runs/49077546315), [Validate consolidated reporting](https://github.com/Azesp/devops/actions/runs/49077546242), [Validate report contract](https://github.com/Azesp/devops/actions/runs/49077546053), [Validate secret redaction](https://github.com/Azesp/devops/actions/runs/49077546137), [Validate license policy](https://github.com/Azesp/devops/actions/runs/49077546233), [Validate custom publisher](https://github.com/Azesp/devops/actions/runs/49077546229), [Validate formatting workflow](https://github.com/Azesp/devops/actions/runs/49077546216), [Validate quality publisher](https://github.com/Azesp/devops/actions/runs/49077546246), [Validate security adapter evidence](https://github.com/Azesp/devops/actions/runs/49077546095), [Validate reusable workflow](https://github.com/Azesp/devops/actions/runs/49077546194), [Validate build report](https://github.com/Azesp/devops/actions/runs/49077546275), [Validate coverage workflow](https://github.com/Azesp/devops/actions/runs/49077546293), [Validate .NET code quality](https://github.com/Azesp/devops/actions/runs/49077546245), [Validate .NET SBOM](https://github.com/Azesp/devops/actions/runs/49077546269), [Validate dependency security](https://github.com/Azesp/devops/actions/runs/49077546319) |
| [templates #38](https://github.com/Azesp/templates/pull/38) | [`cb3c35fcdd`](https://github.com/Azesp/templates/commit/cb3c35fcdd80bd75e8aa96921e97196782b98122) | [Validate coding standards](https://github.com/Azesp/templates/actions/runs/49077570969), [Validate library template](https://github.com/Azesp/templates/actions/runs/49077570965), [Solution compatibility](https://github.com/Azesp/templates/actions/runs/49077571233), [Validate library reusable workflows](https://github.com/Azesp/templates/actions/runs/49077571246) |
| [factory-library-test #3](https://github.com/Azesp/factory-library-test/pull/3) | [`b88ec634c4`](https://github.com/Azesp/factory-library-test/commit/b88ec634c44a25489a98414e18b1facb44b36a9e) | [Solution compatibility](https://github.com/Azesp/factory-library-test/actions/runs/49077871054), [Engineering quality](https://github.com/Azesp/factory-library-test/actions/runs/49077871006) |
| [azesp-governance #192](https://github.com/Azesp/azesp-governance/pull/192) | [`c2ebe13ec3`](https://github.com/Azesp/azesp-governance/commit/c2ebe13ec3ded5d63241e40579d2d85c705e392b) | [Validate reporting policy](https://github.com/Azesp/azesp-governance/actions/runs/49077538636), [Resume registry](https://github.com/Azesp/azesp-governance/actions/runs/49077538585), [Good Look roadmap validation](https://github.com/Azesp/azesp-governance/actions/runs/49077538582), [Repository factory](https://github.com/Azesp/azesp-governance/actions/runs/49077538611) |

## Active Sandbox delivery

Resume [issue #49](https://github.com/Azesp/factory-sandbox/issues/49) on [PR #50](https://github.com/Azesp/factory-sandbox/pull/50#issuecomment-7667637438). Codex retains the writer assignment. Verify the live head before changes. Keep #45 untouched and coordinate any future main advance with the #174 writer. Read docs/SOLUTION-DEPENDENCIES.md on the Sandbox branch. Keep the full graph, native testing and license checks. Do not start containers before provider suitability approval.

### Native MTP evidence

At [83a9373](https://github.com/Azesp/factory-sandbox/commit/83a937319fe1e780d5838e5eabc077975ae6ebae), [the runner probe](https://github.com/Azesp/factory-sandbox/actions/runs/49078810630/job/150968905214) verified discovery, successful offline round trips, specific pre-container failures, exit codes 0 and 2 and TRX reports for both database projects. [Dependency audit](https://github.com/Azesp/factory-sandbox/actions/runs/49078810760/job/150968906039) passed. [SBOM artifact 16661566845](https://github.com/Azesp/factory-sandbox/actions/runs/49078810760/artifacts/16661566845) confirms removal of xunit.abstractions 2.0.3. The fail-closed policy still rejects Microsoft.Data.SqlClient.SNI.runtime 6.0.2 (file terms, no SPDX ID) and Npgsql 9.0.4 (PostgreSQL outside approved set). The owner and licensing reviewer must decide permitted terms and the supported provider matrix with Kiro. Do not blanket allowlist or treat installer terms as product clearance.

CI has 16 passing and seven failing checks. Five unfiltered test jobs now reach the explicit suitability guard, including both dedicated platform workflows. License and aggregate checks also fail. No live rollback execution occurred. After approval, enable only the approved opt-ins on trusted runners, verify actual container rollback, rerun both formats and require independent review. Coordinate any main change with #174.

## Next actions

- R06 Data Access #11 and R07 CodeGen #11 remain open. #16 and #12 respectively accepted synthetic probes only. Keep Kiro's provider scope separate. Resolve Governance #88 exact contracts and provider licensing and suitability before connectivity. Resolve #80/#87 compiler, IDE and generator boundaries before product generation.
- R08 waits for R06/R07. R09 DbOps needs R06. R10 TestOps and R11 Forge require R07. Do not create empty projects or solutions to represent readiness.
- Verify Sandbox #50 security and test compatibility, including the full dependency graph and platform-specific checks. Coordinate any base advance with the #174 writer. Never merge #45. Track [review findings](https://github.com/Azesp/azesp-governance/pull/175#issuecomment-7666748708) separately.
- R01 remains open for full production use. Preserve approval, licensing, publication and security gates. No exclusive claim reliance or laptop-dependent retries.
