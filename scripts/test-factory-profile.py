"""Isolated profile rendering and negative drift acceptance."""
import hashlib
import io
import json
import tarfile
import textwrap
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as d:
    work = Path(d)
    shutil.copytree(root / "scripts", work / "scripts")
    shutil.copytree(root / "planning", work / "planning")
    name = "profile-fixture"
    for file in ("approved-repositories.json", "provisioning.json"):
        path = work / "planning" / file
        entries = json.loads(path.read_text())
        entry = {"name": name, "visibility": "public"}
        if file == "provisioning.json":
            entry.update(description="Library fixture", profile="dotnet-library")
        entries.append(entry)
        path.write_text(json.dumps(entries))
    seed = work / "seed"
    seed.mkdir()
    def run(script, *args, **kwargs):
        return subprocess.run(["python3", str(work / "scripts" / script), *map(str,args)], cwd=work, **kwargs)
    run("validate-catalogue.py", check=True)
    run("render-public-knowledge.py", name, seed, check=True)
    run("validate-project-knowledge.py", seed, check=True)
    manifest = work / "contract.json"
    with manifest.open("w") as stream:
        run("profile-manifest.py", name, stdout=stream, check=True)
    run("validate-capability-drift.py", seed, "--manifest", manifest, check=True)
    assert json.loads((seed / ".azesp-profile.json").read_text()) == {"profile":"dotnet-library","version":1}
    assert (seed / "tests/Azesp.ProfileFixture.Tests/Azesp.ProfileFixture.Tests.csproj").is_file()
    quality = seed / ".github/workflows/quality.yml"
    assert "expected-categories: build test code-quality coverage dependency-security sbom knowledge" in quality.read_text()
    assert quality.read_text().count("solution: Azesp.ProfileFixture.sln") == 5
    paired = (seed / ".github/workflows/solutions.yml").read_text()
    assert "solution: Azesp.ProfileFixture.slnx" in paired
    assert "dotnet restore" not in paired and "needs: inventory" in paired
    assert "head.repo.full_name" in paired and '!= "$GITHUB_REPOSITORY"' in paired
    subprocess.run([sys.executable, "-I", "validate-solutions.py", "Azesp.ProfileFixture.sln",
                    "--test-omission"], cwd=seed, check=True)
    assert (seed / "validate-solutions.py").read_bytes() == (root / "scripts/library-solutions/validate-solutions.py").read_bytes()
    # Run the generated verifier itself against a valid tar and altered archives.
    source = textwrap.dedent(paired.split("<<'PYTHON'\n", 1)[1].split("          PYTHON\n", 1)[0])
    tree = work / "tree.json"
    archive = work / "fixture.tar.gz"
    tree.write_text(json.dumps({"truncated": False, "tree": [
        {"path": "app", "type": "blob", "mode": "100755",
         "sha": hashlib.sha1(b"blob 1\0a").hexdigest()}]}))
    for case in ("valid", "extra", "mode", "link", "missing", "content"):
        destination = work / case
        destination.mkdir()
        with tarfile.open(archive, "w:gz") as bundle:
            directory = tarfile.TarInfo("revision")
            directory.type = tarfile.DIRTYPE
            bundle.addfile(directory)
            entry = tarfile.TarInfo("revision/app")
            entry.mode = 0o644 if case == "mode" else 0o755
            entry.size = 1
            if case != "missing":
                bundle.addfile(entry, io.BytesIO(b"b" if case == "content" else b"a"))
            if case in ("extra", "link"):
                extra = tarfile.TarInfo("revision/extra")
                if case == "link":
                    extra.type = tarfile.SYMTYPE
                    extra.linkname = "app"
                bundle.addfile(extra)
        result = subprocess.run([sys.executable, "-I", "-c", source, tree, archive],
                                cwd=destination, capture_output=True, text=True)
        if case == "valid":
            assert result.returncode == 0, result.stderr
            assert (destination / "app").stat().st_mode & 0o111
        else:
            assert result.returncode != 0 and "ValueError" in result.stderr, case
    print("Generated archive positive and five rejection fixtures passed")
    for extension in (".sln", ".slnx"):
        solution = seed / ("Azesp.ProfileFixture" + extension)
        original = solution.read_text()
        solution.write_text(original.replace(".Tests.csproj", ".Missing.csproj"))
        assert run("validate-capability-drift.py", seed, "--manifest", manifest).returncode != 0
        solution.write_text(original)
    quality.unlink()
    assert run("validate-capability-drift.py", seed, "--manifest", manifest).returncode != 0
print("Library profile positive and negative fixtures passed")
