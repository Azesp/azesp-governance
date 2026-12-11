"""Read-only offline audit against a supplied capability manifest."""
import argparse
import json
from pathlib import Path
import tempfile

def validate(root, manifest):
    errors = []
    if manifest["schemaVersion"] != 1:
        raise ValueError("Unsupported manifest version")
    for name in manifest["requiredFiles"]:
        p = root / name
        if not p.is_file() or not p.read_text().strip():
            errors.append("Missing or empty: " + name)
    for name, expected in manifest["workflows"].items():
        p = root / name
        if not p.is_file() or p.read_text() != expected:
            errors.append("Workflow drift: " + name)
    return errors

def self_test():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        manifest = {"schemaVersion": 1, "requiredFiles": ["SKILL.md"], "workflows": {"ci.yml": "expected"}}
        (root / "SKILL.md").write_text("skill")
        (root / "ci.yml").write_text("expected")
        assert not validate(root, manifest)
        (root / "ci.yml").write_text("changed")
        assert validate(root, manifest) == ["Workflow drift: ci.yml"]
        (root / "SKILL.md").unlink()
        assert len(validate(root, manifest)) == 2
    print("Drift fixtures passed")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", type=Path)
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    if args.test:
        self_test()
    else:
        if args.root is None or args.manifest is None:
            parser.error("root and --manifest required")
        errors = validate(args.root, json.loads(args.manifest.read_text()))
        if errors:
            raise SystemExit("\n".join(errors))
        print("Capability drift check passed")
