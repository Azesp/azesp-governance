"""Refresh accessible Azesp repositories; never reset or switch branches."""
import argparse
import json
from pathlib import Path
import re
import subprocess

def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()

def refresh(root, repo, clone=False):
    name = repo["name"]
    if not re.fullmatch(r"[A-Za-z0-9_.-]+", name) or name in (".", ".."):
        raise ValueError("Invalid repository name")
    if repo["owner"]["login"].lower() != "azesp" or repo["archived"] or repo["disabled"]:
        return "SKIPPED"
    dest = root / name
    url = "https://github.com/Azesp/" + name + ".git"
    if dest.is_symlink():
        raise ValueError("Symlink destination")
    if not dest.exists():
        if clone:
            git("clone", url, str(dest))
            return "CLONED"
        return "MISSING"
    if not (dest / ".git").exists():
        raise ValueError("Not a repository root")
    def local(*args):
        return git("-C", str(dest), *args)
    origin = local("remote", "get-url", "origin")
    if origin.lower() not in (url.lower(), url[:-4].lower(), ("git@github.com:Azesp/"+name+".git").lower()):
        raise ValueError("Unexpected origin")
    local("fetch", "--no-tags", "origin")
    if local("status", "--porcelain"):
        return "DIRTY PRESERVED"
    branch = local("branch", "--show-current")
    if branch != repo["default_branch"]:
        return "ACTIVE BRANCH PRESERVED"
    remote = "refs/remotes/origin/" + branch
    if local("rev-parse", "HEAD") == local("rev-parse", remote):
        return "CURRENT"
    local("merge-base", "--is-ancestor", "HEAD", remote)
    local("merge", "--ff-only", remote)
    return "REFRESHED"

def main():
    p = argparse.ArgumentParser()
    p.add_argument("workspace", type=Path)
    p.add_argument("--clone-missing", action="store_true")
    a = p.parse_args()
    root = a.workspace.resolve(strict=True)
    if not root.is_dir():
        p.error("Workspace must be a directory")
    pages = json.loads(subprocess.check_output(["gh","api","--paginate","--slurp","orgs/Azesp/repos?per_page=100"], text=True))
    failures = []
    for repo in sorted((r for page in pages for r in page), key=lambda r:r["name"]):
        try:
            print(repo["name"], refresh(root, repo, a.clone_missing))
        except (OSError, ValueError, subprocess.CalledProcessError) as e:
            failures.append(repo["name"])
            print("BLOCKED", repo["name"], str(e))
    if failures:
        raise SystemExit("Refresh incomplete: " + ", ".join(failures))

if __name__ == "__main__":
    main()
