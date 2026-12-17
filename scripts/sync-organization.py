"""Discover repositories and fetch default branches without updating working trees."""
import argparse
import json
from pathlib import Path
import re
import shutil
import stat
import subprocess


def git(*args):
    return subprocess.check_output(["git", *args], encoding="utf-8", stderr=subprocess.PIPE).strip()


def is_link(path):
    try:
        info = path.lstat()
    except FileNotFoundError:
        return False
    return stat.S_ISLNK(info.st_mode) or bool(
        getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT)


def eligible(repo):
    return (repo["owner"]["login"].lower() == "azesp" and
            not repo["archived"] and not repo["disabled"])


def validate_name(name):
    if not re.fullmatch(r"[A-Za-z0-9_.-]+", name) or name in (".", "..") or name.endswith("."):
        raise ValueError("Invalid repository name")


def refresh(root, repo, clone=False):
    name = repo["name"]
    validate_name(name)
    if not eligible(repo):
        return "SKIPPED"
    dest = root / name
    url = "https://github.com/Azesp/" + name + ".git"
    if is_link(dest):
        raise ValueError("Linked destination")
    if not dest.exists():
        if clone:
            # Reserve the new directory exclusively. Never adopt an existing directory.
            dest.mkdir()
            git("clone", "--", url, str(dest))
            return "CLONED"
        return "MISSING"
    if not (dest / ".git").exists() or is_link(dest / ".git"):
        raise ValueError("Not a repository root")

    def local(*args):
        return git("-C", str(dest), *args)

    origin = local("remote", "get-url", "origin")
    if origin.lower() not in (url.lower(), url[:-4].lower(), ("git@github.com:Azesp/"+name+".git").lower()):
        raise ValueError("Unexpected origin")
    branch = repo["default_branch"]
    source = "refs/heads/" + branch
    remote = "refs/remotes/origin/" + branch
    local("check-ref-format", source)
    # Ignore configured fetch mappings, including narrow single-branch clones.
    local("fetch", "--no-tags", "--no-recurse-submodules", "--no-prune",
          "--refmap=", "origin", source + ":" + remote)
    fetched = local("rev-parse", "--verify", remote + "^{commit}")
    if local("--no-optional-locks", "status", "--porcelain"):
        return "DIRTY PRESERVED"
    if local("branch", "--show-current") != branch:
        return "ACTIVE BRANCH PRESERVED"
    if local("rev-parse", "HEAD") == fetched:
        return "CURRENT"
    return "RECONCILE " + fetched


def synchronize(root, repos, requested):
    approved = json.loads((Path(__file__).resolve().parents[1] /
                           "planning/approved-repositories.json").read_text(encoding="utf-8"))
    validate_selection(repos, requested, approved)
    failures = []
    for repo in sorted(repos, key=lambda r: r["name"]):
        try:
            state = refresh(root, repo, repo["name"] in requested)
            print(repo["name"], state)
            if state.startswith("RECONCILE"):
                failures.append(repo["name"])
        except (OSError, ValueError, subprocess.CalledProcessError) as error:
            failures.append(repo["name"])
            print("BLOCKED", repo["name"], type(error).__name__)
    if failures:
        raise SystemExit("Refresh incomplete: " + ", ".join(failures))


def validate_selection(repos, requested, approved):
    if len(set(requested)) != len(requested):
        raise ValueError("Repeated clone name")
    names = {row["name"] for row in approved}
    available = {row["name"] for row in repos if eligible(row)}
    for name in requested:
        validate_name(name)
        if name not in names or name not in available:
            raise ValueError("Unapproved or unavailable clone")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("workspace", type=Path)
    p.add_argument("--clone-missing", nargs="+", default=[], metavar="NAME")
    a = p.parse_args()
    root = a.workspace.resolve(strict=True)
    if not root.is_dir():
        p.error("Workspace must be a directory")
    synchronize(root, discover(), a.clone_missing)


def discover():
    gh = shutil.which("gh")
    if not gh:
        raise ValueError("GitHub CLI unavailable")
    # gh 2.46 supports per-page jq filtering but not --slurp. Finish every
    # page and validate all records before the first repository operation.
    raw = subprocess.check_output(
        [gh, "api", "--paginate", "orgs/Azesp/repos?per_page=100", "--jq", ".[] | @json"],
        encoding="utf-8", stderr=subprocess.PIPE)
    repos = []
    names = set()
    for line in raw.split("\n"):
        if not line.strip():
            continue
        row = json.loads(line)
        if (not isinstance(row, dict) or not isinstance(row.get("name"), str)
                or not isinstance(row.get("owner"), dict)
                or not isinstance(row["owner"].get("login"), str)
                or not isinstance(row.get("default_branch"), str)
                or type(row.get("archived")) is not bool or type(row.get("disabled")) is not bool):
            raise ValueError("Invalid repository metadata")
        validate_name(row["name"])
        name = row["name"].casefold()
        if name in names:
            raise ValueError("Duplicate repository")
        names.add(name)
        repos.append(row)
    return repos


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, KeyError, subprocess.CalledProcessError) as error:
        raise SystemExit("Discovery or preflight failed: " + type(error).__name__) from None
