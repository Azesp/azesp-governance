"""Derive exact baseline contract from the same pinned renderer."""
import json
import sys
import tempfile
from pathlib import Path
from importlib import import_module

def contract(name):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        import_module("render-public-knowledge").render(root, name)
        files = sorted(p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file())
        exact = {p: (root / p).read_text() for p in files if p.startswith(".github/workflows/") or p.endswith((".sln", ".slnx", "validate-solutions.py")) or p == ".azesp-profile.json"}
        return {"schemaVersion": 1, "requiredFiles": files, "workflows": exact}

if __name__ == "__main__":
    print(json.dumps(contract(sys.argv[1])))
