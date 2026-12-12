"""Reproduce R01-S04 from local Git objects without executing action code."""
import argparse
import re
import subprocess
from pathlib import Path

# (release commit, manifest count, other count, Blue Oak count)
RELEASES = {
    "checkout": ("3d3c42e5aac5ba805825da76410c181273ba90b1", 24, 2, 0),
    "setup-dotnet": ("0f4a354dd5547a28c70b7853dbd95d5b67886e73", 62, 4, 1),
    "upload-artifact": ("cf430e030ddbb5b0abf93d22962f4752f3646cd9", 6, 0, 1),
    "download-artifact": ("9000827ccba6bdab643e8b6fd33ac0654aef8333", 138, 18, 4),
}
BLOB = "e5fe23803e0378f1f365aa0d6326cd288f5b660c"
LINES = {
    79928: "external_child_process_namespaceObject.spawn(",
    82658: "JSON.parse(rawBody)",
    82755: "new ArtifactServiceClientJSON(client)",
    89800: "await parseXML(text, opts.xml)",
    93579: "new XMLParser(",
    96278: "parseXML: parseXML",
    123224: "return JSONParse(text)",
    126592: "new lib_HttpClient(",
    126654: "unzip.Extract(",
    126693: "streamExtract(location,",
    126736: "streamExtract(signedUrl,",
    126937: "github.request(",
    126979: "artifactClient.ListArtifacts(",
    127121: "github.request(",
    127151: "github.request(",
    127187: "artifactClient.ListArtifacts(",
    127373: "new DefaultArtifactClient()",
    129545: "lib_artifact.getArtifact(",
    129571: "lib_artifact.listArtifacts(",
    129587: "lib_artifact.listArtifacts(",
    129614: "lib_artifact.downloadArtifact(",
    129663: "run().catch(",
}


def verify_lines(source):
    lines = source.split("\n")
    for number, fragment in LINES.items():
        if number > len(lines) or fragment not in lines[number - 1]:
            raise ValueError(f"Unexpected download bundle at line {number}")


def inventory(root, action):
    commit, total, other, blue = RELEASES[action]

    def git(*args):
        return subprocess.check_output(
            ["git", "--no-replace-objects", "-C", str(root / action), *args],
            text=True, encoding="utf-8"
        )

    paths = git("ls-tree", "-r", "--name-only", commit, ".licenses").splitlines()
    manifests = [path for path in paths if path.endswith(".dep.yml")]
    counts = {"other": 0, "blueoak-1.0.0": 0}
    for path in manifests:
        # Only the simple top-level fields in these immutable manifests.
        data = git("cat-file", "blob", f"{commit}:{path}")
        fields = dict(re.findall(r"^(name|version|license): (.+)$", data, re.M))
        label = fields["license"].lower()
        if label in counts:
            counts[label] += 1
            print(fields["name"], fields["version"], label,
                  f"https://github.com/actions/{action}/blob/{commit}/{path}")
    if (len(manifests), counts["other"], counts["blueoak-1.0.0"]) != (total, other, blue):
        raise ValueError(f"Inventory mismatch for {action}")
    if action == "download-artifact":
        target = f"{commit}:dist/index.js"
        if git("rev-parse", target).strip() != BLOB:
            raise ValueError("Unexpected entry point blob")
        verify_lines(git("cat-file", "blob", target))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="Parent directory of four action clones")
    root = parser.parse_args().root
    for name in RELEASES:
        inventory(root, name)
