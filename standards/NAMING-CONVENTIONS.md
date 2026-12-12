# Azesp naming standard
Approved brand: Azesp (A to Z Enterprise Solution Provider). Organization and repository rename verified; registry endpoint naming aligned, publishing not yet configured. Trademark and namespace clearance pending. Hybrid naming: descriptive libraries, branded tools. Applies to greenfield only; legacy repositories remain read-only.
- Organization: Azesp; repositories lowercase kebab-case without redundant brand prefix. Existing azesp-governance is retained.
- Packages and namespaces: Azesp.<Capability>[.<Component>], PascalCase. Tool packages: Azesp.<Product>.Tool; core packages: Azesp.<Product>.Core.
- Products: Azesp Schema (azschema), Azesp Probe (azprobe), Azesp Forge (azforge), Azesp Query (azquery).
- Images: ghcr.io/azesp/<repository>:<version>; release tags vMAJOR.MINOR.PATCH; new agent branches codex/<local-issue-id>-<slug> or chatgpt/<local-issue-id>-<slug>; human feature/, fix/, docs/ and dependency dependabot/ branches remain supported. Reuse existing active branches.
- Public source repositories by default; artifact visibility is separately controlled. Cross-repository dependencies use versioned NuGet packages, not source references. Related projects within a repository may use project references.
- Applicable CLI tools ship as .NET tools and Docker images; standalone binaries where compatible. Test actual packaged artifacts before release.
- Do not embed source or secrets in restricted packages. Compiled assemblies can be decompiled; binary distribution is not absolute IP protection.
- Check package, command and trademark conflicts before public release. No public publication without approval.

## Owner visibility policy (2026-12-11)
New Azesp repositories are public by default, including CodeGen and Forge. Convert to private later only on explicit owner approval after validating cross-repository access and CI. This supersedes earlier private-default wording. Preserve existing visibility; never publish secrets or internal-only material. Explicit public visibility in factory manifests is mandatory for new repositories.

Kiro and OpenCode use `kiro/<local-issue-id>-<slug>` and `opencode/<local-issue-id>-<slug>` respectively. Apply the same live issue/comment discovery, independent continuation, existing branch reuse, writer coordination and validation rules. Agent prefixes do not authorize writes or merges; existing role-specific merge restrictions remain in force.

New human development branches use `feature/<local-issue-id>-<slug>`, `fix/<local-issue-id>-<slug>` or `hotfix/<local-issue-id>-<slug>`. Preserve existing active branches; do not rename them. Dependabot and other established automation prefixes are outside this format check. Legacy nonconforming branches require an explicit reviewed exception before enabling required enforcement.
