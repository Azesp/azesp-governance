"""Offline, disposable Linux x64 SDK evidence. Never publish or install packages."""
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile

SDK = "10.0.405"
ARCHIVE = "04194d97c08e371b9a91fa0617ad23dc6b228d3f7c776201c01af1433d569f95f3f30c88c6617c3bbc70f54eb8b4c4333a8b02bdb3ec80fb684dce54e2a37da5"
NOTICES = {
    "LICENSE.txt": "cfc21f5e8bd655ae997eec916138b707b1d290b83272c02a95c9f821b8c87310",
    "ThirdPartyNotices.txt": "a23b002c46aefb09cc66525318ccb6db0023f1cee96c35918a13bdb0242b6896",
}


def verify(path, expected, algorithm):
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, algorithm).hexdigest() != expected:
            raise ValueError(f"Digest mismatch for {path.name}")


def probe(archive, work):
    # Extract the exact bytes verified, independent of any existing installation.
    import shutil
    copy = work / "sdk.tar.gz"
    shutil.copyfile(archive, copy)
    verify(copy, ARCHIVE, "sha512")
    sdk = work / "sdk"
    sdk.mkdir()
    subprocess.run(["tar", "-xzf", copy, "-C", sdk], check=True, env={"PATH": os.defpath})
    for name, digest in NOTICES.items():
        verify(sdk / name, digest, "sha256")
    env = dict(HOME=str(work), PATH=os.defpath, DOTNET_ROOT=str(sdk),
               DOTNET_CLI_TELEMETRY_OPTOUT="1", DOTNET_NOLOGO="1",
               DOTNET_CLI_WORKLOAD_UPDATE_NOTIFY_DISABLE="1", NUGET_PACKAGES=str(work / "cache"))
    project = work / "probe"
    project.mkdir()
    (project / "empty").mkdir()

    def run(*args):
        return subprocess.check_output([sdk / "dotnet", *args], cwd=project, env=env,
                                       text=True, timeout=90).strip()

    if run("--version") != SDK:
        raise ValueError("Unexpected SDK")
    (project / "NuGet.Config").write_text(
        '<configuration><packageSources><clear/><add key="local" value="empty"/></packageSources></configuration>')
    (project / "Probe.csproj").write_text(
        '<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><TargetFramework>net10.0</TargetFramework>'
        '<UseSharedCompilation>false</UseSharedCompilation></PropertyGroup></Project>')
    (project / "Probe.cs").write_text("public sealed class Probe { public int Value => 42; }")
    run("restore", "--configfile", "NuGet.Config")
    run("pack", "--no-restore", "-c", "Release", "-o", "out")
    with zipfile.ZipFile(project / "out/Probe.1.0.0.nupkg") as package:
        if [n for n in package.namelist() if n.endswith(".dll")] != ["lib/net10.0/Probe.dll"]:
            raise ValueError("Unexpected assembly set")
        if ET.fromstring(package.read("Probe.nuspec")).findall(".//{*}dependency"):
            raise ValueError("Unexpected package dependency")
    print(f"Verified SDK {SDK}, both notices and dependency-free local pack")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        bad = root / "bad"
        bad.write_bytes(b"invalid archive")
        try:
            verify(bad, ARCHIVE, "sha512")
        except ValueError:
            pass
        else:
            raise AssertionError("Corrupt archive accepted")
        probe(Path(sys.argv[1]), root)
