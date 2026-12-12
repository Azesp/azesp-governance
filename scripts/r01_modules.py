"""Read offline ncc stats for the fixed R01 action revisions. Never run action code."""
import argparse
import base64
import csv
import hashlib
import io
import json
import subprocess
import tarfile
from pathlib import Path

# Adopted, candidate, and build entry labels (root denotes dist/index.js).
ACTIONS = {
    "checkout": ("11d5960a326750d5838078e36cf38b85af677262",
                 "3d3c42e5aac5ba805825da76410c181273ba90b1", ["root"]),
    "setup-dotnet": ("67a3573c9a986a3f9c594539f4ab511d57bb3ce9",
                     "0f4a354dd5547a28c70b7853dbd95d5b67886e73", ["setup", "cache-save"]),
    "upload-artifact": ("ea165f8d65b6e75b540449e92b4886f43607fa02",
                        "cf430e030ddbb5b0abf93d22962f4752f3646cd9", ["upload", "merge"]),
    "download-artifact": ("d3f86a106a0bac45b974a628896c90dbdf5c8093",
                          "9000827ccba6bdab643e8b6fd33ac0654aef8333", ["root"]),
}


def comparison(original, rebuilt):
    if original == rebuilt:
        return "exact"
    lf = rebuilt.replace(b"\r\n", b"\n")
    if lf == original:
        return "CRLF"
    if lf + b"\n" == original:
        return "CRLF+final-LF"
    raise ValueError("Rebuilt bytes differ beyond known line endings")


def walk(container):
    if container.get("filteredModules") or not container["modules"]:
        raise ValueError("Incomplete module inventory")
    for module in container["modules"]:
        if module.get("filteredModules") or module.get("failed"):
            raise ValueError("Incomplete module")
        yield module["name"]
        if "modules" in module:
            yield from walk(module)


def emitted(stats, lock):
    if (stats["errorsCount"] or stats["warningsCount"] or stats["children"]
            or len(stats["chunks"]) != 1 or stats["chunks"][0]["files"] != ["index.js"]):
        raise ValueError("Unexpected build diagnostics or chunk layout")
    sources, externals = {}, set()
    for name in walk(stats["chunks"][0]):
        if name.startswith("external "):
            externals.add(json.loads(name.removeprefix("external ")))
        elif name.startswith("./node_modules/"):
            # The innermost node_modules path identifies the installed version.
            path = name[2:].split(" + ", 1)[0].split("/")
            if any(part in (".", "..") for part in path):
                raise ValueError(f"Invalid module path {name}")
            start = len(path) - path[::-1].index("node_modules")
            parts = path[start:]
            key = "/".join(parts[:2] if parts[0].startswith("@") else parts[:1])
            install = "/".join(path[:start] + [key])
            record = lock[install]
            spec = record.get("name", key) + "@" + record["version"]
            source = (record["resolved"], record["integrity"])
            if not all(isinstance(value, str) and value for value in source):
                raise ValueError(f"Missing archive source at {install}")
            if sources.setdefault(spec, source) != source:
                raise ValueError(f"Ambiguous lock records for {spec} at {install}")
        elif not name.startswith(("./src/", "./lib/", "webpack/")):
            raise ValueError(f"Unclassified module {name}")
    if not sources:
        raise ValueError("No npm packages found")
    if externals:
        check = ('const {isBuiltin} = require("node:module"); '
                 'const names = JSON.parse(require("node:fs").readFileSync(0, "utf8")); '
                 'console.log(JSON.stringify(names.filter(n => !isBuiltin(n))))')
        unknown = json.loads(subprocess.check_output(
            ["node", "-e", check], input=json.dumps(sorted(externals)), text=True))
        if unknown:
            raise ValueError(f"Non-built-in external imports: {unknown}")
    return sources, sorted(externals)


def inspect(root, label, commit, entries):
    build = root / ("build-" + label)

    def git(*args):
        return subprocess.check_output(
            ["git", "--no-replace-objects", "-C", str(root / label), *args]
        )

    def blob(path):
        return git("cat-file", "blob", f"{commit}:{path}")

    lock = blob("package-lock.json")
    if lock != (build / "package-lock.json").read_bytes():
        raise ValueError(f"Lockfile drift in {label}")
    packages = json.loads(lock)["packages"]
    for entry in entries:
        path = "dist/" + ("" if entry == "root" else entry + "/") + "index.js"
        original = blob(path)
        rebuilt = (build / "out" / entry / "index.js").read_bytes()
        match = comparison(original, rebuilt)
        stats = json.loads((build / (entry + ".json")).read_bytes())
        sources, externals = emitted(stats, packages)
        yield dict(action=label, commit=commit, entry=entry, comparison=match,
                   sha256=hashlib.sha256(original).hexdigest(),
                   ncc=packages["node_modules/@vercel/ncc"]["version"],
                   typescript=packages["node_modules/typescript"]["version"],
                   packages=sorted(sources), sources=sources, externals=externals)


def parse_integrity(value):
    algorithm, encoded = value.split("-", 1)
    if algorithm not in {"sha1", "sha512"}:
        raise ValueError("Unexpected npm integrity type")
    digest = base64.b64decode(encoded, validate=True)
    if (len(digest) != hashlib.new(algorithm).digest_size
            or base64.b64encode(digest).decode() != encoded):
        raise ValueError("Invalid npm digest length")
    return algorithm, digest.hex()


def verify_archive(cache, row, sources):
    """Bind the inventory to Git lock records before reading any cached bytes."""
    spec = row["package"]
    digests = {}
    for url, integrity in sources:
        if url != row["archive"]:
            raise ValueError(f"Archive URL differs from lock for {spec}")
        algorithm, digest = parse_integrity(integrity)
        if digests.setdefault(algorithm, digest) != digest:
            raise ValueError(f"Conflicting locked digests for {spec}")
    if not digests:
        raise ValueError(f"No emitted lock record for {spec}")
    # Older actions pin once and wrappy by SHA-1. The shared TSV records
    # SHA-512 when available. Check the same bytes against every pinned hash.
    algorithm = "sha512" if "sha512" in digests else "sha1"
    digest = digests[algorithm]
    if parse_integrity(row["integrity"]) != (algorithm, digest):
        raise ValueError(f"Archive integrity differs from lock for {spec}")
    if cache is None:
        return
    path = cache / "content-v2" / algorithm / digest[:2] / digest[2:4] / digest[4:]
    data = path.read_bytes()
    for kind, expected in digests.items():
        if hashlib.new(kind, data).hexdigest() != expected:
            raise ValueError(f"Integrity mismatch for {spec} ({kind})")
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
        member = archive.getmember("package/package.json")
        if not member.isfile() or member.size > 1024 * 1024:
            raise ValueError("Unexpected package metadata")
        metadata = json.load(archive.extractfile(member))
    spec = metadata["name"] + "@" + metadata["version"]
    if spec != row["package"] or metadata.get("license", "unknown") != row["declared_license"]:
        raise ValueError(f"Package identity or license mismatch for {row['package']}")


def verify_sources(results, rows, cache):
    by_package = {}
    by_revision = {}
    for build in results:
        if sorted(build["sources"]) != build["packages"]:
            raise ValueError("Missing emitted lock records")
        for spec, source in build["sources"].items():
            if by_revision.setdefault((build["commit"], spec), source) != source:
                raise ValueError(f"Ambiguous lock records for {spec} across entries")
            by_package.setdefault(spec, set()).add(source)
    if len(rows) != len(by_package) or {r["package"] for r in rows} != set(by_package):
        raise ValueError("Package inventory differs")
    for row in rows:
        verify_archive(cache, row, by_package[row["package"]])


def verify_snapshot(results, directory, cache=None):
    """Check all rows against fresh stats, including aliases and nested modules."""
    with (directory / "R01-entry-points.tsv").open() as source:
        entries = list(csv.DictReader(source, delimiter="\t"))
    with (directory / "R01-emitted-packages.tsv").open() as source:
        packages = list(csv.DictReader(source, delimiter="\t"))
    if len(entries) != len(results) or len({e["id"] for e in entries}) != len(entries):
        raise ValueError("Missing or duplicate entry point")
    verify_sources(results, packages, cache)
    valid = {e["id"] for e in entries}
    for package in packages:
        if not set(package["entries"].split(",")) <= valid:
            raise ValueError("Unknown entry point")
    for entry, result in zip(entries, results):
        for key in ("action", "entry", "commit", "comparison", "sha256", "ncc", "typescript"):
            if entry[key] != result[key]:
                raise ValueError(f"{entry['id']} differs in {key}")
        rows = [p for p in packages if entry["id"] in p["entries"].split(",")]
        if (int(entry["packages"]) != len(rows)
                or sorted(p["package"] for p in rows) != result["packages"]):
            raise ValueError(f"{entry['id']} package membership differs")
        for level in ("critical", "high", "medium", "low"):
            ids = {item for p in rows for item in p[level].split(",") if item != "-"}
            if len(ids) != int(entry[level]):
                raise ValueError(f"{entry['id']} inconsistent {level} count")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--cache", type=Path, help="Optional npm _cacache for archive checks")
    args = parser.parse_args()
    results = []
    for action, (adopted, candidate, entries) in ACTIONS.items():
        results.extend(inspect(args.root, "adopted-" + action, adopted, entries))
        results.extend(inspect(args.root, action, candidate, entries))
    verify_snapshot(results, Path(__file__).resolve().parents[1] / "planning/assessments", args.cache)
    print(json.dumps(results, indent=2))
