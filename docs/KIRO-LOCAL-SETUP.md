# Kiro local setup

1. Choose a dedicated directory (for example D:\Azesp). Clone https://github.com/Azesp/azesp-governance.git inside it and open the governance checkout in Kiro.
2. Authenticate GitHub CLI using the intended Kiro identity. Verify organization access with gh auth status and gh repo list Azesp. Do not paste credentials into chat or steering files.
3. In Kiro's installed version, configure workspace trust and available tool permissions for routine file operations within the dedicated Azesp root and routine Git/GitHub, build and test operations. Prefer narrowly scoped command permissions; do not enable unrestricted global shell auto-approval. Approve HTTPS github.com and api.github.com for routine GitHub access if the version exposes URL permissions. Other package endpoints require ordinary dependency suitability checks.
4. Ensure the skill and steering are discovered. If the IDE only discovers configuration at the opened workspace root, open the governance checkout or copy the reviewed configuration to the dedicated workspace root. Do not overwrite existing configuration blindly.
5. Enter Resume Azesp. Verify that routine operations proceed without repeated prompts and that outside-root writes, destructive commands, secret access and unauthorized GitHub writes remain denied or require confirmation.

Exact permission UI and skill discovery depend on the installed Kiro version. These repository files cannot grant OS permissions, change IDE trust settings or authenticate GitHub. Do not bypass a tool denial. If scoped auto-approval is unavailable, retain the IDE confirmation rather than disabling all safeguards.

## Every startup and resume

Follow the skill's mandatory synchronization procedure: fetch governance first, read the latest remote-tracking instructions, clone missing referenced Azesp repositories as siblings, fetch relevant clones and fast-forward only clean nondivergent default branches. Search local source; verify live GitHub state and exact PR revisions separately. Smoke-test with a missing clone, stale clean checkout and dirty feature branch; confirm no local changes are lost.
