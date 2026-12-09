# Azasp naming standard
Approved brand: Azasp. Hybrid naming: descriptive libraries, branded tools. Applies to greenfield only; legacy repositories remain read-only.
- Organization: AzaspOrg; repositories lowercase kebab-case without redundant brand prefix. Existing azasp-governance is retained.
- Packages and namespaces: Azasp.<Capability>[.<Component>], PascalCase. Tool packages: Azasp.<Product>.Tool; core packages: Azasp.<Product>.Core.
- Products: Azasp Schema (azschema), Azasp Probe (azprobe), Azasp Forge (azforge), Azasp Query (azquery).
- Images: ghcr.io/azasporg/<repository>:<version>; release tags vMAJOR.MINOR.PATCH; branches feature/<description>, fix/<description>, docs/<description>.
- Private source and artifacts by default. Cross-repository dependencies use versioned NuGet packages, not source references. Related projects within a repository may use project references.
- Applicable CLI tools ship as .NET tools and Docker images; standalone binaries where compatible. Test actual packaged artifacts before release.
- Do not embed source or secrets in restricted packages. Compiled assemblies can be decompiled; binary distribution is not absolute IP protection.
- Check package, command and trademark conflicts before public release. No public publication without approval.
