"""Compile temporary synthetic R03 fixtures with the verified SDK, without restore."""
from pathlib import Path
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ADR = HERE.parents[1] / "planning/architecture/R03-SHARED-CONTRACTS.md"


def run(sdk, work):
    host = sdk / "dotnet"
    compiler = sdk / "sdk/10.0.405/Roslyn/bincore"
    framework = sdk / "packs/Microsoft.NETCore.App.Ref/10.0.16/ref/net10.0"
    env = dict(os.environ, DOTNET_ROOT=str(sdk), DOTNET_CLI_HOME=str(work),
               DOTNET_CLI_TELEMETRY_OPTOUT="1", DOTNET_CLI_UI_LANGUAGE="en-US",
               DOTNET_TieredCompilation="0")
    base = [host, compiler / "csc.dll", "-nologo", "-nullable:enable", "-warnaserror+",
            "-noconfig", "-nostdlib+", "-optimize+", "-deterministic+"]
    base += ["-reference:" + str(p) for p in sorted(framework.glob("*.dll"))]

    def execute(args):
        subprocess.run(args, cwd=work, env=env, check=True, timeout=45)

    abstract, attrs = re.findall(r"^```csharp\n(.*?)^```$", ADR.read_text(), re.M | re.S)
    (work / "Abstract.cs").write_text(abstract)
    (work / "Attributes.cs").write_text(attrs)
    execute(base + ["-target:library", "-out:Generator.dll",
                    "-reference:" + str(compiler / "Microsoft.CodeAnalysis.dll"),
                    "-reference:" + str(compiler / "Microsoft.CodeAnalysis.CSharp.dll"),
                    HERE / "ProbeGenerator.cs"])
    shutil.copy(compiler / "csc.runtimeconfig.json", work / "Pilot.runtimeconfig.json")
    models = (HERE / "Models.cs").read_text()
    pair = 'BindingAlias("server"), BindingAlias("host")'
    if models.count(pair) != 1:
        raise ValueError("Expected two aliases for the reordering fixture")
    (work / "negative").mkdir()
    for source in (models, models.replace(pair, ', '.join(reversed(pair.split(', '))))):
        (work / "Models.cs").write_text(source)
        analyze = base + ["-target:library", "-analyzer:Generator.dll", "Attributes.cs", "Models.cs"]
        rejected = subprocess.run(analyze + ["-out:Rejected.dll", "-generatedfilesout:negative",
                                  HERE / "Rejected.cs"], cwd=work, env=env, timeout=45,
                                  text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        expected = {
            "Hidden": "R0301", "CaseHidden": "R0301",
            "Unmarked": "R0302", "Restored": "R0302",
            "CanonicalCollision": "R0303", "AliasCollision": "R0303",
            "DuplicateAlias": "R0303", "SelfCollision": "R0303", "InvalidAlias": "R0304",
        }
        errors = re.findall(r"error (R03\d\d): Rejected (\w+)$", rejected.stdout, re.M)
        if (rejected.returncode != 1 or len(rejected.stdout.splitlines()) != len(expected)
                or sorted(errors) != sorted((code, name) for name, code in expected.items())
                or (work / "Rejected.dll").exists() or any((work / "negative").rglob("*.cs"))):
            raise RuntimeError("Unexpected negative compilation result\n" + rejected.stdout)

        # Only the valid model may generate metadata. Include rejected types in the
        # separate executable so reflection must independently reject them too.
        generated = work / "positive"
        generated.mkdir()
        execute(analyze + ["-out:Valid.dll", "-generatedfilesout:positive"])
        probe, = generated.rglob("Probe.g.cs")
        execute(base + ["-target:exe", "-out:Pilot.dll", probe, HERE / "Rejected.cs",
                        "Abstract.cs", "Attributes.cs", "Models.cs",
                        HERE / "ContractProbe.cs", HERE / "IdentifierProbe.cs"])
        execute([host, work / "Pilot.dll"])
        shutil.rmtree(generated)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temp:
        run(Path(sys.argv[1]).resolve(), Path(temp))
