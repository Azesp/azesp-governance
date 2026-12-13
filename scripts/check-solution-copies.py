"""Compare sibling checkouts with the canonical factory validator and archive verifier."""
from pathlib import Path
from textwrap import dedent
import sys


def embedded(path, marker):
    source = path.read_text().split(marker, 1)[1].split("          PYTHON\n", 1)[0]
    return dedent(source)


def compare(actual, expected, path):
    if actual != expected:
        raise SystemExit(f"Solution policy drift in {path}")


assets = Path(__file__).parent / "library-solutions"
canonical = (assets / "validate-solutions.py").read_text()
archive = 'source.tar.gz" <<\'PYTHON\'\n'
verification = embedded(assets / "solutions.yml", archive)
workspace = Path(sys.argv[1])
for name in ("abstractions", "attributes", "codegen", "data-access", "templates",
             "templates/dotnet/library", "factory-sandbox", "factory-library-test"):
    root = workspace / name
    compare((root / "validate-solutions.py").read_text(), canonical, root)
    workflow, = [p for p in (root / ".github/workflows").glob("*.yml") if archive in p.read_text()]
    compare(embedded(workflow, archive), verification, workflow)
for name in ("dotnet-build.yml", "dotnet-build-test.yml"):
    path = workspace / "devops/.github/workflows" / name
    compare(embedded(path, "--test-omission <<'PYTHON'\n"), canonical, path)
print("All validator and archive copies match the governance factory sources")
