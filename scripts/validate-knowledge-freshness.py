"""Candidate change-based freshness check; no timestamp-based expiry."""
import argparse
import subprocess

KNOWLEDGE = {"STATUS.md", "HANDOVER.md", "ARCHITECTURE.md", "DECISIONS.md", "ROADMAP.md", "SKILL.md", "AGENTS.md", "README.md"}

def validate(paths):
    material = any(p.startswith(("src/", "source/", "scripts/", ".github/workflows/", "tests/", "templates/")) for p in paths)
    updated = bool({"STATUS.md", "HANDOVER.md"} & set(paths))
    return not material or updated

def self_test():
    assert validate(["README.md"])
    assert not validate(["src/Example.cs"])
    assert not validate(["scripts/deploy.sh", "README.md"])
    assert validate(["src/Example.cs", "HANDOVER.md"])
    assert validate([".github/workflows/ci.yml", "STATUS.md"])

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--test", action="store_true")
    parser.add_argument("--base")
    parser.add_argument("--head")
    args = parser.parse_args()
    if args.test:
        self_test()
    elif not args.base or not args.head:
        parser.error("base and head required")
    else:
        for ref in (args.base, args.head):
            if ref.startswith("-"):
                parser.error("invalid revision")
        paths = subprocess.check_output(["git", "diff", "--name-only", "-z", args.base, args.head, "--"], text=True).split("\0")
        if not validate(paths):
            raise SystemExit("Material change requires STATUS.md or HANDOVER.md update")
