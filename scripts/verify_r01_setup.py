"""Compare setup-dotnet ncc output with E05/E06 and optionally refresh GitHub advisories."""
import argparse
import csv
import json
import urllib.parse
import urllib.request
from pathlib import Path

from r01_modules import ACTIONS, inspect, verify_sources

LEVELS = ("critical", "high", "medium", "low")
DIRECTORY = Path(__file__).resolve().parents[1] / "planning/assessments"


def lookup(ecosystem, spec):
    """Query one exact package/version at a time. Stop on HTTP or schema errors."""
    result = {}
    page = 1
    while True:
        query = urllib.parse.urlencode(dict(ecosystem=ecosystem, affects=spec,
                                            per_page=100, page=page))
        url = "https://api.github.com/advisories?" + query
        with urllib.request.urlopen(url, timeout=30) as response:
            records = json.load(response)
        if not isinstance(records, list):
            raise ValueError(f"Unexpected GitHub response for {spec}")
        for record in records:
            if record["withdrawn_at"] is not None:
                continue
            if record["severity"] not in LEVELS or not any(
                v["package"]["name"] == spec.rsplit("@", 1)[0]
                and v["package"]["ecosystem"] == ecosystem
                for v in record["vulnerabilities"]
            ):
                raise ValueError(f"Unclassified advisory for {spec}")
            result[record["ghsa_id"]] = record["severity"]
        if len(records) < 100:
            return result
        page += 1


def compare(rows, fetch):
    changes = []
    for row in rows:
        expected = {item: level for level in LEVELS for item in row[level].split(",")
                    if item != "-"}
        actual = fetch("npm", row["package"])
        if actual != expected:
            changes.append((row["package"], expected, actual))
    action = fetch("actions", "actions/setup-dotnet@6.1.0")
    if action:
        changes.append(("setup-dotnet", {}, action))
    if changes:
        raise ValueError(f"Review advisory changes: {changes}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="Parent of setup-dotnet and build-setup-dotnet")
    parser.add_argument("--cache", type=Path, required=True, help="npm _cacache directory")
    parser.add_argument("--refresh", action="store_true", help="Query public GitHub advisories")
    args = parser.parse_args()
    _, commit, entries = ACTIONS["setup-dotnet"]
    with (DIRECTORY / "R01-entry-points.tsv").open() as source:
        targets = {r["entry"]: r for r in csv.DictReader(source, delimiter="\t")
                   if r["id"] in ("E05", "E06")}
    with (DIRECTORY / "R01-emitted-packages.tsv").open() as source:
        rows = [r for r in csv.DictReader(source, delimiter="\t")
                if {"E05", "E06"}.intersection(r["entries"].split(","))]
    if len(rows) != 59 or len({r["package"] for r in rows}) != 59:
        raise ValueError("Unexpected R01 setup package inventory")
    builds = list(inspect(args.root, "setup-dotnet", commit, entries))
    for build in builds:
        target = targets[build["entry"]]
        expected = sorted(r["package"] for r in rows if target["id"] in r["entries"].split(","))
        if (build["comparison"] != "exact" or build["packages"] != expected
                or any(build[key] != target[key] for key in ("commit", "sha256", "ncc", "typescript"))):
            raise ValueError(f"Unexpected build evidence for {target['id']}")
        print(target["id"], build["sha256"], len(expected), "packages")
    verify_sources(builds, rows, args.cache)
    print(len(rows), "archive checks passed")
    if args.refresh:
        compare(rows, lookup)
        print("GitHub advisory IDs and severities match the snapshot")


if __name__ == "__main__":
    main()
