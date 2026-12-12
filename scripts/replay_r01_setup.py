"""Replay the pinned setup build in a disposable Linux environment. Requires network."""
import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from r01_modules import ACTIONS, parse_integrity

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
    run("npm", "--version")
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
    for entry, source in (("setup", "setup-dotnet"), ("cache-save", "cache-save")):
        run("node_modules/.bin/ncc", "build", f"src/{source}.ts", "-C",
            "-o", f"out/{entry}", "--stats-out", f"{entry}.json", cwd=build)
    run(sys.executable, "-B", SCRIPTS / "verify_r01_setup.py", root, "--cache",
        root / "cache/_cacache", *(["--refresh"] if refresh else []))
    run("npm", "audit", "signatures", cwd=build)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="Also query GitHub advisory records")
    with tempfile.TemporaryDirectory(prefix="r01-setup-") as tmp:
        replay(Path(tmp), parser.parse_args().refresh)
