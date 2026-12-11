#!/usr/bin/env python3
"""Select new catalogue names only; removal never causes a repository operation."""
import json
import sys
from pathlib import Path

def index(entries):
    result = {e["name"]: e for e in entries}
    if len(result) != len(entries):
        raise ValueError("Duplicate target")
    return result

def select(before, after):
    old, new = index(before), index(after)
    return [entry for name, entry in new.items() if name not in old]

def retry(target, after):
    if not target or target not in index(after):
        raise ValueError("Retry requires one explicitly approved target")
    return [index(after)[target]]

def load(path):
    return json.loads(Path(path).read_text())

if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--test"]:
        a, b = {"name": "a"}, {"name": "b"}
        assert select([a], [a,b]) == [b]
        assert select([a,b], [a]) == []
        assert select([a], [dict(a, description="changed")]) == []
        assert select([a], [a]) == []
        assert retry("a", [a,b]) == [a]
        for name in ("", "missing"):
            try:
                retry(name, [a])
            except ValueError:
                pass
            else:
                raise AssertionError("Unapproved retry accepted")
    elif len(args) == 3 and args[0] == "--retry":
        print(json.dumps(retry(args[1], load(args[2]))))
    elif len(args) == 2:
        print(json.dumps(select(load(args[0]), load(args[1]))))
    else:
        raise SystemExit("Invalid arguments")
