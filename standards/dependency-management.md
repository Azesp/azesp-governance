# Dependency freshness and reproducibility

- At initial adoption, verify the latest stable release from authoritative package metadata and select the latest compatible stable version. Record compatibility, security and license evidence; document exceptions with owner and review date.
- Pin exact package versions, centralize NuGet versions in Directory.Packages.props, and pin CI actions and container images to reviewed immutable revisions.
- Configure weekly dependency update pull requests where supported. Require restore, build, tests, security, license and applicable quality gates before merge. Never bypass unknown license metadata or automatically merge unvalidated updates.
- Review deprecated and unsupported dependencies and track remediation with linked issues.
- Apply to new repositories, templates, reusable workflows and existing repositories through reviewed migration PRs.

## First-party source in isolated test fixtures

[Owner decision #216](https://github.com/Azesp/azesp-governance/issues/216)
permits Azesp-owned source to be compiled in a non-packable, isolated local
or CI test fixture. Verify ownership and provenance first. A public repository,
a matching hash, or a successful build alone does not establish permission.
If ownership, applicable rights or scope is uncertain, stop the affected use.
Third-party, vendored and generated material with separate rights needs its
own applicable permission and dependency review.

Record the source repository, full immutable Git commit, exact paths and
SHA-256 of each input, the consuming project and purpose, ownership evidence,
and the applicable authorization link in the issue or PR. Verify the exact
bytes before compilation. Fail on missing, extra or changed inputs. Confirm
the effective project is non-packable and keep source and compiled outputs
out of published artifacts. Repeat verification and independent review when
a source, revision, consumer, or intended use changes.

This permission excludes redistribution, publication and production adoption.
It does not waive security, licensing, testing, provider suitability or
independent review. Retain the usual controls for every external dependency.

### Initial application

[CodeGen #17 owner record](https://github.com/Azesp/codegen/pull/17#issuecomment-7686856164)
covers only the [two listed Data Access files](../planning/codegen-catalog-inputs.json)
for the Good Looks catalog test. The [reviewed consumer](https://github.com/Azesp/codegen/tree/c51f3cf0eb726ef488a876bc4705a933ee2f8b8e/tests/Azesp.CodeGen.Smoke)
is a non-packable executable. Its compiler script verifies both digests in a
temporary directory before building. From a reviewed governance checkout run
`python3 -I -B scripts/check-catalog-inputs.py --source ../data-access` to
compare the record to Git blobs without building or trusting working files.
The offline tests check evidence consistency. Reviewers must still verify
the actual rights and effective build settings.
