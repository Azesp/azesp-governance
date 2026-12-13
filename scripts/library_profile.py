"""Apply the paired solution standard to the pinned public library seed."""
import subprocess
import sys
from pathlib import Path


def apply_solutions(root, repository):
    product = "Azesp." + "".join(word.capitalize() for word in repository.split("-"))
    workflows = root / ".github/workflows"
    quality = workflows / "quality.yml"
    original = "solution: tests/Azesp.Sample.Tests/Azesp.Sample.Tests.csproj"
    body = quality.read_text()
    if body.count(original) != 5:
        raise ValueError("Unexpected pinned quality entry points")
    quality.write_text(body.replace(original, "solution: Azesp.Sample.sln"))
    assets = Path(__file__).with_name("library-solutions")
    for asset in assets.iterdir():
        if asset.is_file():
            dest = workflows if asset.suffix == ".yml" else root
            with (dest / asset.name).open("x") as output:
                output.write(asset.read_text())
    # Rename leaves before their parents, including references in generated CI.
    for path in sorted(root.rglob("*"), key=lambda p: len(p.parts), reverse=True):
        if path.is_file():
            text = path.read_text()
            if "Azesp.Sample" in text:
                path.write_text(text.replace("Azesp.Sample", product))
        if "Azesp.Sample" in path.name:
            path.rename(path.with_name(path.name.replace("Azesp.Sample", product)))
    subprocess.run([sys.executable, str(assets / "validate-solutions.py"),
                    str(root / (product + ".sln"))], check=True)
