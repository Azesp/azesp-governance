# R03 shared .NET package boundaries

**Package boundaries accepted under [#141](https://github.com/Azesp/azesp-governance/issues/141).** Codex prepared this against governance main `343edf362896e955e7bf3624888a65ae54d6ac90` on 2026-12-12. [Owner assignment](https://github.com/Azesp/azesp-governance/issues/90#issuecomment-7651303152) permits contract preparation. ChatGPT owns R00 source reconciliation and independent architecture review. Under the [available-agent policy](https://github.com/Azesp/azesp-governance/issues/90#issuecomment-7651667286), authorized agents may analyze unstarted work. Check live writers and post a nonoverlapping claim before preparation writes. Preserve active claims and implementation gates. The [recovered R00 baseline](../assessments/R00-SOURCE-RECONCILIATION.md) is accepted under [#126](https://github.com/Azesp/azesp-governance/issues/126#issuecomment-7651769517). Historical originals are no longer a prerequisite. The artifact review, API approval and provisioning gates remain distinct. No product implementation, package reservation, repository creation or release follows from this document.

## Accepted scope

Keep the two shared assemblies independent. Relational contracts belong in Azesp.Data.Abstractions under Data Access. The exact relational signatures require separate review. The [owner decisions D02–D04](../GOODLOOKS-OWNER-DECISIONS.md) already separate the packages, require native IDataSource and keep the identifier pilot local. These proposals narrow the older [package outline](../GOODLOOKS-PACKAGE-CONTRACTS.md).

| Repository after acceptance | Package, assembly and root namespace | Proposed public surface | Permitted references |
| --- | --- | --- | --- |
| Azesp/abstractions (R04) | Azesp.Abstractions | No approved public symbol yet; IIdentifier deferred | .NET reference framework only |
| Azesp/attributes (R05) | Azesp.Attributes | BindingAliasAttribute, SensitiveAttribute | .NET reference framework only |

Target net10.0 for review. Each assembly must compile independently. No dependency on its sibling, a generator, DI, provider, implementation package or product. No shared project files across repositories. Use a versioned PackageReference only for a demonstrated consumer. Keep implementations and composition in that consumer. React shares wire semantics only.

## Consumer evidence and exclusions

At discovery the complete main trees of [Data Access](https://github.com/Azesp/data-access/tree/8c239c674722874fac005327bccc3e8bb2ad16a8), [TestOps](https://github.com/Azesp/testops/tree/fdc48baf0c4e3b04f9d3eedca30b42f9d14bd657), [CodeGen](https://github.com/Azesp/codegen/tree/fe7268021ff30335bd18724a3308869359426bf4), [DbOps](https://github.com/Azesp/dbops/tree/e51db9336df4f3698350f97a4fe780200c614e14) and [Forge](https://github.com/Azesp/forge/tree/e30959c25e5fdbcf2e06de526ef60eb34ed28683) contained no C# projects. The consumers below are design cases or historical evidence. No shipping Azesp consumer or legacy binary compatibility is claimed.

| Evidence | Candidate use | Boundary |
| --- | --- | --- |
| [Component keys](../GOODLOOKS-COMPONENT-CONTRACTS.md) and [semantic UI registry](../GOODLOOKS-UI-COMPONENT-DESIGN.md) | Server field identity and stable test selectors | Keep resource keys, entity identities, instance suffixes, permission checks and rendering local. A string remains the baseline. |
| [Legacy TestOps audit](../../audit/LEGACY-DISCOVERY.md) and [generator evidence](../CODEGEN-ARCHITECTURE.md) | Read every alias on a bound property. The legacy generator could lose aliases by selecting only the first occurrence. | TestOps retains class-level action names, versions, assertions, DI and dispatch. No action registry in either package. |
| [Connection profiles](../DATA-ACCESS-ARCHITECTURE.md) and [report exposure findings](../assessments/RESUME-PREPARATION.md) | Sensitive connection fields and HTTP input fields need safe diagnostics. | Credentials, provider configuration, transport fields and redaction engines stay with the producer. The attribute carries metadata only. |
| [Relational baseline](../GOODLOOKS-OWNER-DECISIONS.md#existing-data-access-baseline-reconciliation) | Existing query, reader, factory, parameter and transaction consumers require database-specific semantics. | Propose Azesp.Data.Abstractions in Azesp/data-access for IDataSource and its family. Keep the existing abstraction layer. Coordinate signatures and lifetimes in [#88](https://github.com/Azesp/azesp-governance/issues/88). Resolve placement jointly before acceptance. |

CodeGen consumes symbols at compile time. Keep generated repository metadata and provider extensions with Data Access, and migration IDs, checksums and recovery with DbOps. Neither compiler nor Forge is a runtime dependency. Reuse DataAnnotations where applicable. Exclude IText, INumber, generalized result wrappers, commerce DTOs and standalone Primitives pending demonstrated demand. No private source, data or legacy rights transfer.

## Reference surface

The verification script compiles the two blocks separately with reference-only output. Attribute bodies are placeholders for the compiler. No executable implementations are distributed.

### Azesp.Abstractions

The declaration below is a deferred test fixture only. Exclude it from the R04 public surface.

```csharp
#nullable enable
namespace Azesp.Abstractions;
public interface IIdentifier
{
    string Value();
}
```

Value returns a non-null canonical semantic path. It is synchronous, immutable for the lifetime of the identifier, culture independent, safe for concurrent reads and free of I/O. Validate at creation. A path has one or more dot-separated segments matching ASCII `[a-z0-9_-]+`. Composition appends exactly one segment. Reject null, empty, uppercase, whitespace, embedded dots in a segment and non-ASCII input without normalization. Reject duplicate siblings by ordinal comparison in the registry. Reject invalid arguments before registration, with no raw input in errors. Compare wire values ordinally. No object equality, serialization infrastructure, global counter or implicit conversion is prescribed.

Before promotion compare a plain canonical string, a local immutable value and a local composite against the same nested examples. Verify stable results across locale switches, separate row instance scope, duplicate rejection and no PII. Measure allocations and latency before requiring indirection. If the interface has no demonstrated advantage, retain the local value and defer publication.

### Azesp.Attributes

```csharp
#nullable enable
namespace Azesp.Attributes;
[System.AttributeUsage(System.AttributeTargets.Property, AllowMultiple = true, Inherited = false)]
public sealed class BindingAliasAttribute : System.Attribute
{
    public BindingAliasAttribute(string name) => throw new System.NotImplementedException();
    public string Name { get; }
}
[System.AttributeUsage(System.AttributeTargets.Property, AllowMultiple = false, Inherited = false)]
public sealed class SensitiveAttribute : System.Attribute { }
```

BindingAlias exposes the supplied name unchanged. Restrict names to ASCII `[A-Za-z][A-Za-z0-9_-]*`. Reject invalid names during metadata validation. A binder considers each declared public input property and all its declared aliases. Compare with ordinal ASCII case insensitivity within one model. Reserve canonical names first. Reject aliases colliding with any canonical name or alias, even on the same property. Inherited annotations do not flow to overrides. Reject ambiguous shadowing. Sort diagnostics by canonical member then code using ordinal order. Attribute declaration order never resolves a collision.

Reject unknown keys and multiple inputs targeting one property. Missing optional input preserves the declared default. Explicit null is valid only for nullable inputs that allow it. Required values must be present and satisfy the declared constraints. Use invariant scalar conversion and distinguish zero from missing. A sensitive declaration applies to every alias. Emit stable codes and safe member names only. Never include raw values, payloads or secrets in diagnostics, logs, generated examples or reports. Absence of a marker does not authorize disclosure.

## Review cases following #156

**Recommendation.** Retain the validated string as the baseline. Keep IIdentifier local to the pilot until a second real consumer demonstrates a benefit. Neither the proposal nor this fixture requires its publication. Keep the generic assembly free of provider interfaces. The proposed Azesp.Data.Abstractions placement requires joint disposition with [#88](https://github.com/Azesp/azesp-governance/issues/88).

### Effective properties

Consider non-indexed instance properties with a public setter or init accessor. A getter is optional. An unchanged inherited property uses its original declaration and all declared aliases. A true override occupies the same virtual slot. Its own declaration supplies the aliases, nullability, required state and sensitivity. Reject an override dropping a sensitive marker anywhere in that chain before binding, even if no alias is provided. Reject an unrelated same-name declaration, including case-only shadowing, independently of the supplied keys. Do not silently select the derived property. Attributes on fields, indexers and static properties are outside this input model.

### Presence and defaults

| Input | Expected result |
| --- | --- |
| Absent required property, including required nullable | Missing-input error even with an initializer |
| Explicit null on a required nullable property | Satisfies presence unless a separate constraint rejects null |
| Absent optional property | Preserve its initializer, or the language default if there is none |
| Explicit null on nullable property with a default | Preserve null |
| Explicit null on a non-nullable property or alias | Reject before conversion |
| Zero for a numeric property initialized to 30 | Preserve zero |
| Alias and canonical name supplied together | Duplicate-input error even for identical values |

The C# required modifier tests presence. A separate validation rule such as DataAnnotations Required can impose additional constraints. This fixture does not infer validation attributes or evaluate custom constraints.

### Isolated evidence

Run `python3 -B scripts/r03-pilot/run.py /path/to/verified-sdk-root` with the same compiler as the reference check. The [pilot](../../scripts/r03-pilot/run.py) uses the SDK's own Roslyn assemblies and .NET reference pack without NuGet restore. It builds and runs disposable synthetic code only. In each alias order the compiler must reject all nine [invalid fixtures](../../scripts/r03-pilot/Rejected.cs) with exact diagnostics and emit neither source nor assembly. R0301 covers exact and case-only shadowing. R0302 covers loss of sensitivity even if a later override restores it. R0303 covers canonical and alias collisions within and across properties. R0304 rejects malformed aliases.

A separate compilation generates metadata for the valid model. Reflection independently checks every rejection and compares the valid inventory against the same explicit expectations as the compiler. This includes a three-level override, write-only and private-getter inputs, and exclusion of static, indexed, read-only and private-setter properties. Reflection reads CustomAttributeData without invoking placeholder constructors. Only valid metadata reaches the fixture-specific input examples. Packed compatibility and product binding remain unverified.

Local Linux x64 SDK 10.0.405, 2026-12-12, tiered compilation disabled. Two runs each read the same four-segment path 100,000 times per representation after 1,000 warm-up reads. A precomputed string and a local immutable value returned it with 0 allocated bytes per read. A composite rebuilding its dotted string allocated 216 bytes per read. Observed times were 2.0–2.3 ns, 2.5–4.1 ns and 71.1–75.0 ns per read respectively. These are single-machine observations with delegate overhead. They exclude construction, registration, cache costs and real application traffic. No timing threshold controls CI. Reassess if future consumers need lazy composition. The pilot checks two locales, duplicate siblings and distinct row scope. Real product compatibility remains unverified.

## Compatibility and acceptance

Version the packages independently using SemVer. Compare against each prior supported package and its reference assembly. Treat removal, rename, signature, nullability, target, multiplicity, inheritance, alias comparison or redaction changes as breaking until proven compatible. Adding an abstract interface member breaks implementers. Use a new major for incompatible changes, document old-to-new mappings, verify side-by-side consumers in separate projects and give a retirement window before dropping the prior line. Add independent optional types in a minor only after collision and source compatibility checks. Reserve patches for compatible fixes. Version generator diagnostics, wire formats and physical routines separately. Roll back by retaining the previously accepted pair of package versions and regenerating with the corresponding supported compiler.

1. Run the [contract check](../../scripts/check-r03-contracts.py) with the SDK described below. It checks the declarations, positive consumers, forbidden references, target misuse and example semantics. It does not run a generator or any candidate assembly.
2. Apply the recorded #141 disposition. Keep the [identifier pilot](../GOODLOOKS-FOUNDATION-DESIGN.md) local and track the exact relational API separately in #88. Conditional isolated public provisioning requires scoped R01D, R02 and R03 acceptance for both R04 and R05. Recheck catalogue, name availability, writer ownership, public-safe contents and factory gates before creating either repository.
3. At R04/R05 verify packaged public API baselines, target and transitive graph, SBOM, licenses, advisories, deterministic builds and actual clean consumers. For R05 compare reflection and incremental compiler output for repeated aliases, overrides, invalid inputs and sensitive diagnostics. For R07 test the packed analyzer on supported hosts without runtime Roslyn dependencies. No adoption before independent review.

## Reproduction and tool limits

Use the verified Linux x64 [SDK 10.0.405](https://github.com/dotnet/sdk/releases/tag/v10.0.405) with reference pack 10.0.16. The [official release inventory](https://github.com/dotnet/core/blob/3e3ae8f925f839e60c74295b871de8b95b5b5baf/release-notes/10.0/releases.json) listed this as the latest .NET 10 security release on 2026-12-08, supported through 2028-11-14 for the active line. The [runner image inventory](https://github.com/actions/runner-images/blob/ab6736e9343b4ca60ed9b56f1b08e19b70508e2b/images/ubuntu/Ubuntu2404-Readme.md) listed 10.0.404 before that servicing update. Use the SHA-512 verified archive in the isolated check. The [SDK](https://github.com/dotnet/sdk/blob/v10.0.405/LICENSE.TXT) and [compiler](https://github.com/dotnet/roslyn/blob/main/License.txt) are MIT licensed. Retain bundled notices. No redistribution, NuGet restore, global SDK selection or product pin change. Recheck support and advisories before reuse. A verification failure blocks the proposed surface and leaves deployed versions unchanged.

## Recorded owner disposition (2026-12-12)
[Owner decision](https://github.com/Azesp/azesp-governance/issues/141#issuecomment-7653176396) approves the separate package boundaries, metadata-only Attributes, deferred IIdentifier and relational placement. The reference IIdentifier block remains a pilot, not an approved public API. Do not invent symbols to populate Abstractions. [Owner scope](https://github.com/Azesp/azesp-governance/issues/141#issuecomment-7654416573) accepts the reviewed boundaries and authorizes public factory provisioning of abstractions and attributes under explicit writer partitions. Exact Data Access signatures remain separate under [#88](https://github.com/Azesp/azesp-governance/issues/88#issuecomment-7654417310). [Scoped SDK acceptance](https://github.com/Azesp/azesp-governance/issues/90#issuecomment-7654255423) is not full R01 or general tooling acceptance. No publication or production adoption until full mandatory gates pass.
