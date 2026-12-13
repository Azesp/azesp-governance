"""Offline schema checks and optional exact-revision consumer comparison."""
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "planning/providers"
sys.path.insert(0, str(SOURCE))
from schema import deadline, fresh, require, unique, validate

FILES = ("registry.json", "schema.py")


def compare(original, vendored, manifest, revision):
    require(re.fullmatch("[0-9a-f]{40}", revision), "revision")
    require(manifest == {"revision": revision, **{
        name: hashlib.sha256(original[name]).hexdigest() for name in FILES}}, "source or digest")
    for name in FILES:
        require(original[name] == vendored[name], name)


def sibling(directory, revision):
    require(re.fullmatch("[0-9a-f]{40}", revision), "revision")
    original = {name: subprocess.check_output(
        ["git", "show", f"{revision}:planning/providers/{name}"], cwd=ROOT) for name in FILES}
    compare(original, {name: (directory / name).read_bytes() for name in FILES},
            json.loads((directory / "source.json").read_bytes(), object_pairs_hook=unique), revision)


def reject(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError("Unexpected acceptance")


def tests(data):
    end = deadline(data)
    for offset, expected in ((-1, True), (0, False), (1, False)):
        require(fresh(data, end + timedelta(microseconds=offset)) is expected, "boundary")
    reject(fresh, data, end.replace(tzinfo=None))
    for stamp in ("2026-02-30T01:01:01Z", "2027-1-12T00:00:00Z", "2027-01-12", None,
                  "2027-01-12T00:00:00+00:00"):
        reject(validate, data | {"revalidateBy": stamp})
    reject(validate, data | {"schemaVersion": True})
    reject(validate, data | {"scope": data["scope"] | {"execution": True}})
    reject(validate, data | {"scope": data["scope"] | {"redistribution": 0}})
    first, second = data["providers"]
    for patch in ({"version": "*"}, {"decision": "approved"},
                  {"image": first["image"] | {"status": "allowed"}}):
        reject(validate, data | {"providers": [first | patch, second]})
    reject(unique, [("a", 1), ("a", 2)])
    files = {name: (SOURCE / name).read_bytes() for name in FILES}
    def pin(content, revision):
        return dict(revision=revision, **{k: hashlib.sha256(v).hexdigest() for k, v in content.items()})
    old = pin(files, "a" * 40)
    compare(files, files, old, "a" * 40)
    reject(compare, files, files, old, "b" * 40)
    for name in FILES:
        reject(compare, files, files | {name: files[name] + b" "}, old, "a" * 40)
    renewed = data | {"revalidateBy": (end + timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%SZ")}
    validate(renewed)
    require(fresh(renewed, end) and not fresh(data, end), "renewal")
    new = files | {"registry.json": json.dumps(renewed).encode()}
    reject(compare, new, new, old, "a" * 40)
    compare(new, new, pin(new, "b" * 40), "b" * 40)


if __name__ == "__main__":
    data = json.loads((SOURCE / "registry.json").read_bytes(), object_pairs_hook=unique)
    validate(data)
    tests(data)
    if len(sys.argv) != 1:
        directory, revision = sys.argv[1:]
        sibling(Path(directory), revision)
        print("Exact consumer snapshot matches", revision)
    if not fresh(data, datetime.now(timezone.utc)):
        print("::warning::Provider evidence expired. Runtime use denied until reviewed renewal.")
    print("Structurally valid. No license or execution grants.")
