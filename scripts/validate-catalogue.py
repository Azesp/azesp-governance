#!/usr/bin/env python3
import json
import pathlib
import sys

def validate(manifest, approved):
    names = [entry["name"] for entry in manifest]
    if len(names) != len(set(names)):
        raise ValueError("Duplicate repository")
    unknown = set(names) - set(approved)
    if unknown:
        raise ValueError("Repository not approved: " + ", ".join(sorted(unknown)))

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        validate([{"name": "devops"}], ["devops"])
        for entries in [[{"name": "unknown"}], [{"name": "devops"}, {"name": "devops"}]]:
            try:
                validate(entries, ["devops"])
            except ValueError:
                continue
            raise AssertionError("Invalid manifest accepted")
    else:
        validate(json.loads(pathlib.Path("planning/provisioning.json").read_text()),
                 json.loads(pathlib.Path("planning/approved-repositories.json").read_text()))
