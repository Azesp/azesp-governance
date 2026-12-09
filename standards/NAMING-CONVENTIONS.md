# Azesp naming standard
Approved brand: Azesp (A to Z Enterprise Solution Provider). Organization and repository rename verified; registry endpoint naming aligned, publishing not yet configured. Trademark and namespace clearance pending. Hybrid naming: descriptive libraries, branded tools. Applies to greenfield only; legacy repositories remain read-only.
- Organization: Azesp; repositories lowercase kebab-case without redundant brand prefix. Existing azesp-governance is retained.
- Packages and namespaces: Azesp.<Capability>[.<Component>], PascalCase. Tool packages: Azesp.<Product>.Tool; core packages: Azesp.<Product>.Core.
- Products: Azesp Schema (azschema), Azesp Probe (azprobe), Azesp Forge (azforge), Azesp Query (azquery).
- Images: ghcr.io/azesp/<repository>:<version>; release tags vMAJOR.MINOR.PATCH; branches feature/<description>, fix/<description>, docs/<description>.
- Private source and artifacts by default. Cross-repository dependencies use versioned NuGet packages, not source references. Related projects within a repository may use project references.
- Applicable CLI tools ship as .NET tools and Docker images; standalone binaries where compatible. Test actual packaged artifacts before release.
- Do not embed source or secrets in restricted packages. Compiled assemblies can be decompiled; binary distribution is not absolute IP protection.
- Check package, command and trademark conflicts before public release. No public publication without approval.
