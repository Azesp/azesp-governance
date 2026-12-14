# Local resume bootstrap

One-time setup: clone Azesp/azesp-governance to a trusted local directory and install .kiro/steering/bootstrap.md into the Kiro workspace (or user steering location supported by the installed Kiro version). Preserve existing user files. Set AZESP_GOVERNANCE to the absolute clone path. Authenticate git and gh separately. Never embed credentials.

Before every Resume/Continue, run scripts/resume.ps1 on Windows or scripts/resume.sh on Linux/WSL from that clone. The scripts fetch origin/main and display the immutable current AGENTS.md and review protocol without modifying the checkout. Read both before acting. Fetch the managed manifest at the same revision. Read centrally managed instructions directly from that revision rather than overwriting local steering. Local custom instructions cannot override central safety and scope rules.

Discover repositories with paginated gh api orgs/Azesp/repos; reconcile with approved inventory, live issues, PRs, branches, claims and permissions. Clone missing approved repositories only into an explicitly selected workspace after verifying destination is absent. Fetch existing repositories without resetting, stashing, merging or switching dirty branches. Reconcile local work and remote heads before any write. Run the current live selector from a clean checkout of the fetched revision, not stale local scripts. Stop affected writes if fetch, authentication, provenance or reconciliation fails; report exact blocker. Never treat discovery as authorization.

The bootstrap scripts are read-only with respect to working-tree files; git fetch updates remote refs. They do not automatically clone repositories or install steering. The agent performs those steps under existing authorization. Do not execute arbitrary remote scripts without inspecting them. Record fetched governance SHA and review evidence in handover.

## Organization-wide refresh

Inspect the scripts at the fetched revision and run from a clean governance
checkout with authenticated Git and gh, Python 3 and an existing workspace.

- Windows PowerShell: `./scripts/sync-organization.ps1 -Workspace C:\Azesp`
- Linux or WSL: `bash scripts/sync-organization.sh ~/Azesp`

Existing checkouts are fetch-only. The script fetches the explicit default
branch to its remote tracking ref. It never advances or switches local
branches. A clean status can hide ignored files that a fast-forward would
overwrite. A RECONCILE result includes the fetched commit and exits nonzero.
Inspect local work and use a separate clean checkout for that commit.
Preserve dirty and active branches. Stop writes to any unresolved checkout.
Never rely on stale tracking refs after a fetch failure.

For missing repositories, explicitly name approved clones with
`-CloneMissing codegen,templates` or `--clone-missing codegen templates`.
Names must be visible, active and listed in planning/approved-repositories.json.
An old bare clone flag fails. Inspect failed destinations manually before
retrying. Reconcile missing and inaccessible inventory separately.
Discovery grants no implementation authority.

## Setup safety and recovery

Run the reviewed wrappers with Python 3.10+ in a trusted workspace with
exclusive write access during setup. The shared read-only preflight prints
the fetched manifest and every required Markdown entry from one commit.
If the governance checkout is stale or dirty, reconcile it separately.
Never reset, stash or advance it automatically.

For one-time setup, inspect the workspace and use
`python -I -B scripts/local-bootstrap.py --workspace PATH --install-steering`.
Optional `--clone-approved NAME ...` requires explicit approved, active names
and absent destinations. The installer rejects linked steering parents,
junctions, dangling files and changed customizations. It validates the
selection before cloning and installs steering only after successful clones.
A multi-repository setup is not atomic. If a clone fails, inspect all existing
destinations and preserve them. Verify any completed clones through fetch-only
refresh. Retry with only still-missing names. Never delete a failed destination
without confirming ownership and its contents first.
