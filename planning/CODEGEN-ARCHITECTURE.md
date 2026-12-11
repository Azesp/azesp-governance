# CodeGen architecture proposal
Status: proposed; owner approved repository boundary, detailed contracts pending approval. Refs #80, #60, #61.

## Boundaries
Azesp/codegen owns reusable compile-time generation. Attributes and Abstractions are lightweight consumer references; Generators and Analyzers are compiler-only assets, with Testing and CodeFixes optional. Forge owns external scaffolding. Product-specific PipelineAction attributes and execution contracts stay in TestOps; Data Access owns native connection builders, domain-specific repository attributes and generators; DbOps owns deployment semantics. No product references in CodeGen.

## First vertical slice
Opt-in binding, validation and metadata attributes (names provisional). Reuse DataAnnotations Required, Range and other supported constraints; explicitly diagnose unsupported constraints rather than silently ignore. Generate typed binding results with stable error codes and property names, never raw secret values. Support invariant scalar parsing, nullable values, required/init properties, explicit defaults, unknown/duplicate key rejection, deterministic key comparison and documented precedence. Missing optional values preserve supported defaults. Secret metadata must flow to consumer redaction; no claim of automatic end-to-end secrecy. Consumer-specific conditional constraints remain extensions. No runtime Roslyn dependency.

## Compiler architecture
Use incremental semantic attribute discovery, immutable equatable models, cancellation, fully qualified symbols, deterministic ordering and collision-resistant hint names. Handle all matching attribute instances where allowed; duplicate alias/version is a diagnostic, distinct versions supported. No mutable static generation state, filesystem writes or network access. Generate metadata from the same model as binding/validation; documentation exported by consumer or Forge, not arbitrary compiler file writes. Generic registration extension points must not depend on product contracts. Analyzer IDs and generated public contracts versioned.

## Legacy evidence
Read-only azasp/GoodLooks commit 4b4a94bf296140570738a54411afbe03380f804f: source/Core/GoodLooks.Core/Framework/PipelineActionAttribute.cs declares AllowMultiple=true and reusable constraints alongside action-specific metadata. source/Core/GoodLooks.Generators/PipelineActionGeneratorV1.cs selects FirstOrDefault matching attribute, uses static log scope and alias-only docs hint names. HTTP action declares five aliases on one class; potential omission of four aliases in this generator path, not runtime reproduced. CodeWriterV1.cs provides string emission helpers and missing/invalid/unknown/range diagnostics. Reimplement cleanly; no legacy source copying.

## Acceptance and compatibility
Two independent consumer fixtures (Data Access-style connection parameters and TestOps-style action metadata), generator driver compilation, deterministic output across reordered inputs, multiple attributes, duplicate collisions, unsupported types/constraints, null/default/required/unknown inputs, invariant culture, secret redaction, incremental edit and cancellation tests. Pack and consume actual local NuGet packages; verify analyzer assets and absence of Roslyn in runtime dependency graph. Before selecting exact Roslyn packages and target frameworks, follow version-suitability standard: SDK/compiler/IDE compatibility, lifecycle, official license, resolved graph, advisories and positive/negative tests. No version selected yet. No public release without approval.

## Delivery
First slice independent of Forge. DbOps and TestOps can design against contracts in parallel; do not block on optional generators. Product integration after package fixture acceptance and applicable foundation gates. Open decisions: exact attribute names, supported scalar types and defaults, extension contract, compiler compatibility matrix, package naming availability.
