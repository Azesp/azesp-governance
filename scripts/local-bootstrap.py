"""Read one fetched governance snapshot and optionally initialize a trusted workspace."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess

spec = importlib.util.spec_from_file_location("sync", Path(__file__).with_name("sync-organization.py"))
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)

MANIFEST = "planning/managed-steering.json"
STEERING = ".kiro/steering/bootstrap.md"
REQUIRED = {"AGENTS.md", "planning/AGENT-REVIEW-PROTOCOL.md", "planning/LOCAL-RESUME.md", STEERING}


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate manifest entry")
        result[key] = value
    return result


def managed_files(raw):
    doc = json.loads(raw, object_pairs_hook=unique)
    paths = doc["files"]
    if (type(doc["schemaVersion"]) is not int or doc["schemaVersion"] != 1 or
            doc["source"] != "Azesp/azesp-governance" or doc["ref"] != "refs/heads/main" or
            doc["mode"] != "read-at-fetched-sha" or doc["preserveLocalCustomizations"] is not True or
            not isinstance(paths, list) or not REQUIRED.issubset(paths) or len(set(paths)) != len(paths)):
        raise ValueError("Unexpected steering manifest")
    for path in paths:
        if not re.fullmatch(r"(?:[A-Za-z0-9_-]+/|[.]kiro/)*[A-Za-z0-9_-]+[.]md", path):
            raise ValueError("Invalid steering path")
    return paths


def snapshot(root):
    def local(*args):
        return sync.git("-C", str(root), *args)

    origin = local("remote", "get-url", "origin")
    if origin not in ("https://github.com/Azesp/azesp-governance",
                      "https://github.com/Azesp/azesp-governance.git",
                      "git@github.com:Azesp/azesp-governance.git"):
        raise ValueError("Unexpected governance origin")
    local("fetch", "--no-tags", "--no-recurse-submodules", "--refmap=", "origin", "refs/heads/main")
    sha = local("rev-parse", "--verify", "FETCH_HEAD^{commit}")
    if not re.fullmatch("[0-9a-f]{40}", sha):
        raise ValueError("Invalid revision")
    print("Governance revision:", sha)
    manifest = local("show", sha + ":" + MANIFEST)
    files = {name: local("show", sha + ":" + name) for name in managed_files(manifest)}
    for name, text in [(MANIFEST, manifest), *files.items()]:
        if not text:
            raise ValueError("Empty steering file")
        print(f"--- {name} ---\n{text}")
    if local("rev-parse", "HEAD") != sha or local("--no-optional-locks", "status", "--porcelain"):
        raise SystemExit("Reconcile governance checkout before writes. Local files preserved.")
    return sha, files[STEERING] + "\n"


def steering_path(workspace, content, create=False):
    # Walk from the chosen root before creating any parents. A resolved final
    # path alone cannot detect links that redirect back inside the workspace.
    dest = workspace
    for part in STEERING.split("/")[:-1]:
        dest = dest / part
        if sync.is_link(dest) or (dest.exists() and not dest.is_dir()):
            raise ValueError("Unsafe steering parent")
        if create:
            dest.mkdir(exist_ok=True)
    path = dest / "bootstrap.md"
    if sync.is_link(path) or path.resolve() != path:
        raise ValueError("Unsafe steering destination")
    if path.exists() and (not path.is_file() or path.read_text(encoding="utf-8") != content):
        raise ValueError("Existing customization preserved")
    return path


def setup(root, workspace, sha, content, requested):
    if content is not None:
        steering_path(workspace, content)
    repos = sync.discover()
    print("Discovered:", ", ".join(sorted(r["name"] for r in repos if sync.eligible(r))))
    if requested:
        approved = json.loads(sync.git("-C", str(root), "show", sha + ":planning/approved-repositories.json"))
        sync.validate_selection(repos, requested, approved)
        by_name = {r["name"]: r for r in repos if sync.eligible(r)}
        for name in requested:
            dest = workspace / name
            if sync.is_link(dest) or dest.exists():
                raise SystemExit(f"Existing destination preserved: {name}. Use fetch-only refresh instead.")
        for name in requested:
            print(name, sync.refresh(workspace, by_name[name], True))
    if content is not None:
        path = steering_path(workspace, content, create=True)
        if not path.exists():
            with path.open("x", encoding="utf-8") as output:
                output.write(content)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--workspace", type=Path)
    parser.add_argument("--read-only", action="store_true")
    parser.add_argument("--install-steering", action="store_true")
    parser.add_argument("--clone-approved", nargs="+", default=[])
    args = parser.parse_args()
    root = Path(os.environ["AZESP_GOVERNANCE"]).resolve(strict=True)
    sha, content = snapshot(root)
    if args.read_only:
        if args.workspace or args.install_steering or args.clone_approved:
            parser.error("Read-only preflight takes no setup options")
        return
    if not args.workspace or not args.workspace.is_dir() or sync.is_link(args.workspace):
        parser.error("Select an existing, unlinked workspace")
    setup(root, args.workspace.resolve(strict=True), sha,
          content if args.install_steering else None, args.clone_approved)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, KeyError, subprocess.CalledProcessError) as error:
        raise SystemExit("Bootstrap blocked: " + type(error).__name__ +
                         ". Inspect existing destinations before retrying.") from None
