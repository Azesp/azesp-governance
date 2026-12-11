"""Candidate section contract; adopt only after repository migration."""
import argparse
import pathlib
import re

REQUIRED = ("Purpose", "End goal", "Capabilities", "Boundaries", "Discovery", "Continuation")

def validate(text):
    headings = set()
    fence = None
    for line in text.splitlines():
        marker = re.match(r"^\s*(`{3,}|~{3,})", line)
        if marker:
            token = marker.group(1)
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = None
            continue
        if fence is None:
            match = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
            if match:
                headings.add(match.group(1).casefold())
    return [name for name in REQUIRED if name.casefold() not in headings]

def self_test():
    good = "\n".join("# " + name for name in REQUIRED)
    assert not validate(good)
    for name in REQUIRED:
        assert name in validate(good.replace("# " + name, ""))
    assert "Purpose" in validate(good.replace("# Purpose", "```\n# Purpose\n```"))

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", type=pathlib.Path)
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    if args.test:
        self_test()
    elif args.root is None:
        parser.error("root required")
    else:
        missing = validate((args.root / "SKILL.md").read_text(encoding="utf-8"))
        if missing:
            raise SystemExit("Missing SKILL sections: " + ", ".join(missing))
