#!/usr/bin/env python3
import json
import pathlib
import sys

def validate(manifest, approved):
    names = [entry["name"] for entry in manifest]
    if len(names) != len(set(names)):
        raise ValueError("Duplicate repository")
    allowed = {entry if isinstance(entry, str) else entry["name"]: "private" if isinstance(entry, str) else entry["visibility"] for entry in approved}
    profiles = json.loads(pathlib.Path(__file__).resolve().parents[1].joinpath("planning/factory-profiles.json").read_text())["profiles"]
    for entry in manifest:
        visibility = entry.get("visibility", "private")
        profile = entry.get("profile", "generic")
        if profile not in profiles or visibility not in profiles[profile]["visibility"]:
            raise ValueError("Unsupported profile or visibility: " + profile)
        if visibility not in ("private", "public") or allowed.get(entry["name"]) != visibility:
            raise ValueError("Repository or visibility not approved: " + entry["name"])

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        validate([{"name": "devops"}], ["devops"])
        validate([{"name": "dbops", "visibility": "public"}], [{"name": "dbops", "visibility": "public"}])
        for entries in [[{"name": "devops", "profile": "unknown"}], [{"name": "devops", "profile": "dotnet-library"}], [{"name": "unknown"}], [{"name": "devops"}, {"name": "devops"}], [{"name": "devops", "visibility": "public"}], [{"name": "devops", "visibility": "internal"}]]:
            try:
                validate(entries, ["devops"])
            except ValueError:
                continue
            raise AssertionError("Invalid manifest accepted")
    else:
        validate(json.loads(pathlib.Path("planning/provisioning.json").read_text()),
                 json.loads(pathlib.Path("planning/approved-repositories.json").read_text()))
