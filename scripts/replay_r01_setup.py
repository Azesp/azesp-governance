"""Replay the pinned setup build in a disposable Linux environment. Requires network."""
import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from r01_modules import ACTIONS, inspect, parse_integrity

REQUIRED_NPM = "11.19.1"
PIN = ACTIONS["setup-dotnet"][1]
SCRIPTS = Path(__file__).resolve().parent


def validate_lock(lock):
    packages = lock["packages"]
    if len(packages) < 2 or "" not in packages:
        raise ValueError("Missing npm install records")
    for path, record in packages.items():
        if not path:
            continue
        if (not record["resolved"].startswith("https://registry.npmjs.org/")
                or parse_integrity(record["integrity"])[0] != "sha512"):
            raise ValueError(f"Unexpected dependency source at {path}")


def compare_files(package, upstream, expected_count, version_pair=None):
    """Require every published file to match, reporting the known version drift."""
    files = [p for p in package.rglob("*") if p.is_file()]
    if len(files) != expected_count:
        raise ValueError(f"Unexpected file count in {package.name}")
    for path in files:
        relative = path.relative_to(package)
        source = upstream / relative
        if path.is_symlink() or source.is_symlink() or not source.is_file():
            raise ValueError(f"Missing or linked source: {relative}")
        original, published = source.read_bytes(), path.read_bytes()
        if version_pair and relative == Path("package.json"):
            old, new = version_pair
            marker = f'"version": "{old}"'.encode()
            if original.count(marker) != 1 or original.replace(
                    marker, f'"version": "{new}"'.encode()) != published:
                raise ValueError("Package version discrepancy changed. Reassess provenance.")
            print(f"REVIEW REQUIRED: {package.name} source {old}, npm {new}", flush=True)
        elif original != published:
            raise ValueError(f"Source differs for {package.name}/{relative}")


def check_sources(root, build, run):
    for package, project, revision, folder, count, versions in (
        ("@nodable/entities", "nodable/val-parsers",
         "d2070d76a8ba07e6c7fa142caeb51ffd756e47eb", "Entity", 9, ("2.2.0", "3.0.0")),
        ("xml-naming", "NaturalIntelligence/xml-naming",
         "c0afc395948730bed124859d7fc7cccabe0aac8a", ".", 4, None),
    ):
        repo = root / project.split("/")[1]
        run("git", "init", "-q", repo)
        run("git", "fetch", "--depth=1", f"https://github.com/{project}.git", revision, cwd=repo)
        run("git", "checkout", "--detach", revision, cwd=repo)
        if "Permission is hereby granted" not in (repo / "LICENSE").read_text():
            raise ValueError(f"Unexpected license at {project}@{revision}")
        compare_files(build / "node_modules" / package, repo / folder, count, versions)
        print(f"Compared {count} files for {package} against {revision}", flush=True)


def attestation_coverage(report, emitted):
    if report["invalid"] or report["missing"] or not isinstance(report["verified"], list):
        raise ValueError("Missing or invalid npm signature evidence")
    verified = set()
    for record in report["verified"]:
        if not record["attestations"] or not record["attestationBundles"]:
            raise ValueError("Incomplete attestation evidence")
        verified.add(record["name"] + "@" + record["version"])
    return sorted(verified & emitted), sorted(emitted - verified)


def replay(root, refresh):
    # No inherited npm configuration, Git credentials or Actions command files.
    env = dict(PATH=os.environ["PATH"], HOME=str(root), GIT_TERMINAL_PROMPT="0",
               GIT_CONFIG_NOSYSTEM="1", npm_config_cache=str(root / "cache"),
               npm_config_registry="https://registry.npmjs.org/", npm_config_ignore_scripts="true")
    build = root / "build-setup-dotnet"
    repo = root / "setup-dotnet"

    def run(*cmd, cwd=root):
        subprocess.run(cmd, cwd=cwd, env=env, check=True)

    run("node", "-e", "console.log(process.version); if(process.versions.node.split('.')[0] !== '24') process.exit(1)")
    npm = subprocess.check_output(["npm", "--version"], cwd=root, env=env, text=True).strip()
    if npm != REQUIRED_NPM:
        raise ValueError(f"Replay requires npm {REQUIRED_NPM}, found {npm!r}")
    print("Verified npm", npm, flush=True)
    run("git", "init", "-q", repo)
    run("git", "fetch", "--depth=1", "https://github.com/actions/setup-dotnet.git",
        "refs/tags/v6.1.0", cwd=repo)
    head = subprocess.check_output(["git", "rev-parse", "FETCH_HEAD^{commit}"],
                                   cwd=repo, env=env, text=True).strip()
    if head != PIN:
        raise ValueError(f"Unexpected v6.1.0 target {head}")
    print("Verified upstream commit", head, flush=True)
    build.mkdir()
    run("git", "archive", "--output", root / "source.tar", PIN, cwd=repo)
    run("tar", "-xf", root / "source.tar", cwd=build)
    validate_lock(json.loads((build / "package-lock.json").read_bytes()))
    run("npm", "ci", "--ignore-scripts", "--no-audit", "--no-fund", cwd=build)
    check_sources(root, build, run)
    for entry, source in (("setup", "setup-dotnet"), ("cache-save", "cache-save")):
        run("node_modules/.bin/ncc", "build", f"src/{source}.ts", "-C",
            "-o", f"out/{entry}", "--stats-out", f"{entry}.json", cwd=build)
    run(sys.executable, "-B", SCRIPTS / "verify_r01_setup.py", root, "--cache",
        root / "cache/_cacache", *(["--refresh"] if refresh else []))
    report = json.loads(subprocess.check_output(
        ["npm", "audit", "signatures", "--json", "--include-attestations"],
        cwd=build, env=env))
    builds = inspect(root, "setup-dotnet", PIN, ACTIONS["setup-dotnet"][2])
    emitted = {spec for result in builds for spec in result["packages"]}
    covered, absent = attestation_coverage(report, emitted)
    print("npm verified attestation records across the build:", len(report["verified"]))
    print("Emitted versions with npm attestation records:", len(covered), covered)
    print("Emitted versions without npm attestation records:", len(absent), absent)
    print("Evidence only. Publisher version discrepancy requires independent review.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="Also query GitHub advisory records")
    with tempfile.TemporaryDirectory(prefix="r01-setup-") as tmp:
        replay(Path(tmp), parser.parse_args().refresh)
