"""Check the exact #216 fixture record. This is not a license grant."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

RECORD = Path(__file__).resolve().parents[1] / "planning/codegen-catalog-inputs.json"
# Bind the reviewed scope and file digests together. No wildcard approvals.
EXPECTED = "dca0fe3f63fb0a2fc06341a77956c3699f834a26da29f19ad86840582253b790"


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate evidence key")
        result[key] = value
    return result


def check(record, read=None):
    canonical = json.dumps(record, sort_keys=True, separators=(",", ":")).encode()
    if hashlib.sha256(canonical).hexdigest() != EXPECTED:
        raise ValueError("Catalog source or authorized scope changed")
    if read:
        for path, expected in record["files"].items():
            if hashlib.sha256(read(record["commit"], path)).hexdigest() != expected:
                raise ValueError("Source bytes changed: " + path)


def tests(record):
    def rejected(candidate, read=None):
        try:
            check(candidate, read)
        except ValueError:
            return
        raise AssertionError("Accepted changed evidence")

    for key in record:
        rejected({k: v for k, v in record.items() if k != key})
    for key in ("production", "publish", "redistribute", "packable"):
        rejected(record | {key: True})
    for key in ("owner", "repository", "commit", "consumer", "authorization", "purpose"):
        rejected(record | {key: "other"})
    rejected(record | {"providerWaiver": True})
    files = record["files"]
    for path in files:
        rejected(record | {"files": files | {path: "0" * 64}})
        rejected(record | {"files": {k: v for k, v in files.items() if k != path}})
    rejected(record | {"files": files | {"third-party.cs": "0" * 64}})
    rejected(record, lambda commit, path: b"changed")
    try:
        json.loads('{"publish":true,"publish":false}', object_pairs_hook=unique)
    except ValueError:
        return
    raise AssertionError("Accepted duplicate keys")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path)
    args = parser.parse_args()
    data = json.loads(RECORD.read_text(encoding="utf-8"), object_pairs_hook=unique)
    check(data)
    tests(data)
    print("Catalog fixture scope and negative checks passed")
    if args.source:
        def blob(commit, path):
            return subprocess.check_output(["git", "-C", str(args.source), "cat-file",
                                            "blob", commit + ":" + path])
        check(data, blob)
        print("Both pinned Git blobs matched")
