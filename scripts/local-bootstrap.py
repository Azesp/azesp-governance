"""Explicit opt-in local setup; never overwrite existing files."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess

def run(*args):
    return subprocess.check_output(args, text=True).strip()

def install(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if path.read_text(encoding="utf-8") != content:
            raise RuntimeError(f"Existing customization preserved: {path}")
        return
    with path.open("x", encoding="utf-8") as f:
        f.write(content)

def discover():
    raw = run("gh", "api", "--paginate", "--slurp", "orgs/Azesp/repos?per_page=100")
    return {r["name"]: r for page in json.loads(raw) for r in page
            if r["owner"]["login"].lower() == "azesp" and not r["archived"] and not r["disabled"]}

def clone_missing(workspace, approved, repos):
    for name in approved:
        if not re.fullmatch(r"[A-Za-z0-9_.-]+", name) or name in (".", "..") or name not in repos:
            raise RuntimeError(f"Unverified repository: {name}")
    for name in approved:
        dest = workspace / name
        if dest.exists() or dest.is_symlink():
            print(f"Preserved existing destination: {dest}")
            continue
        subprocess.run(["git", "clone", f"https://github.com/Azesp/{name}.git", str(dest)], check=True)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--workspace", type=Path, required=True)
    p.add_argument("--install-steering", action="store_true")
    p.add_argument("--clone-approved", nargs="*", default=[])
    a = p.parse_args()
    workspace = a.workspace.resolve(strict=True)
    if not workspace.is_dir():
        raise RuntimeError("Workspace must be an existing directory")
    root = Path(os.environ["AZESP_GOVERNANCE"]).resolve(strict=True)
    origin = run("git", "-C", str(root), "remote", "get-url", "origin")
    if origin not in ("https://github.com/Azesp/azesp-governance", "https://github.com/Azesp/azesp-governance.git", "git@github.com:Azesp/azesp-governance.git"):
        raise RuntimeError("Unexpected governance origin")
    run("git", "-C", str(root), "fetch", "--no-tags", "origin", "refs/heads/main")
    sha = run("git", "-C", str(root), "rev-parse", "FETCH_HEAD")
    print("Governance revision:", sha)
    repos = discover()
    print("Discovered:", ", ".join(sorted(repos)))
    if a.install_steering:
        content = run("git", "-C", str(root), "show", f"{sha}:.kiro/steering/bootstrap.md") + "\n"
        install(workspace / ".kiro" / "steering" / "bootstrap.md", content)
    clone_missing(workspace, a.clone_approved, repos)

if __name__ == "__main__":
    main()
