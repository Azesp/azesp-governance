"""Exercise the proposed R03 reference surface without building product packages."""
import argparse
import os
from pathlib import Path
import re
import subprocess
import tempfile

ADR = Path(__file__).resolve().parents[1] / "planning/architecture/R03-SHARED-CONTRACTS.md"


def semantic_examples():
    """Independent examples of the proposed grammar, not a runtime binder."""
    def path(*segments):
        if not segments or any(not isinstance(s, str) or not re.fullmatch("[a-z0-9_-]+", s)
                               for s in segments):
            raise ValueError("Invalid segment")
        return ".".join(segments)

    def names(properties):
        keys = set()
        for canonical, aliases in properties:
            for name in (canonical, *aliases):
                if not isinstance(name, str) or not re.fullmatch("[A-Za-z][A-Za-z0-9_-]*", name):
                    raise ValueError("Invalid binding name")
                if name.lower() in keys:
                    raise ValueError("Duplicate binding name")
                keys.add(name.lower())
        return keys

    def reject(fn, *args):
        try:
            fn(*args)
        except ValueError:
            return
        raise AssertionError("Unexpected acceptance")

    if path("goodlooks", "admin", "item_2", "unit-price") != "goodlooks.admin.item_2.unit-price":
        raise AssertionError("Composition changed")
    reject(path)
    for bad in (None, "", "Case", "a.b", "a b", "é", "name\n"):
        reject(path, "parent", bad)
    for aliases in (["host", "server-name"], ["server-name", "host"]):
        if names([("Endpoint", aliases)]) != {"endpoint", "host", "server-name"}:
            raise AssertionError("Lost alias")
    for bad in (None, "", "a.b", "1name", "name ", "é", "ENDPOINT", "HOST"):
        reject(names, [("Endpoint", ["host", bad])])
    reject(names, [("First", ["second"]), ("Second", [])])
    reject(names, [("First", ["shared"]), ("Second", ["SHARED"])])


def compile_examples(sdk, work):
    dotnet = sdk / "dotnet"
    compiler = sdk / "sdk/10.0.405/Roslyn/bincore/csc.dll"
    runtime = sdk / "packs/Microsoft.NETCore.App.Ref/10.0.16/ref/net10.0/System.Runtime.dll"
    env = dict(os.environ, DOTNET_ROOT=str(sdk), DOTNET_CLI_HOME=str(work),
               DOTNET_CLI_TELEMETRY_OPTOUT="1", DOTNET_CLI_UI_LANGUAGE="en-US")

    def compile_ref(name, source, references=(), diagnostic=None):
        file = work / (name + ".cs")
        file.write_text(source, encoding="utf-8")
        command = [dotnet, compiler, "-nologo", "-noconfig", "-nostdlib+", "-refonly",
                   "-target:library", "-deterministic+", "-warnaserror+", "-nullable:enable",
                   "-reference:" + str(runtime), "-out:" + name + ".dll"]
        command.extend("-reference:" + ref + ".dll" for ref in references)
        result = subprocess.run([*command, file], cwd=work, env=env, timeout=30,
                                text=True, capture_output=True)
        log = result.stdout + result.stderr
        if diagnostic:
            if result.returncode != 1 or set(re.findall(r"error (CS[0-9]+):", log)) != {diagnostic}:
                raise AssertionError(f"{name} expected {diagnostic}: {log}")
        elif result.returncode or not (work / (name + ".dll")).is_file():
            raise AssertionError(f"{name} failed: {log}")
        print(name, diagnostic or "reference compiled")

    text = ADR.read_text(encoding="utf-8")
    abstract, attributes = re.findall(r"^```csharp\n(.*?)^```$", text, re.M | re.S)
    a, m = "Azesp.Abstractions", "Azesp.Attributes"
    compile_ref(a, abstract)
    compile_ref(m, attributes)
    compile_ref("Field", """
        using Azesp.Abstractions;
        public interface IField : IIdentifier { }
        public static class Label { public const string Member = nameof(IIdentifier.Value); }
    """, [a])
    using = "using Azesp.Attributes; "
    compile_ref("Profile", using + """
        public sealed class Profile {
            [BindingAlias("host"), BindingAlias("server-name")]
            public required string Endpoint { get; init; }
            [Sensitive] public string? Token { get; init; }
        }
    """, [m])
    compile_ref("ActionInput", using + """
        public class ActionInput {
            [Sensitive, BindingAlias("header")] public string? Authorization { get; init; }
            public const string Member = nameof(BindingAliasAttribute.Name);
        }
    """, [m])
    compile_ref("WrongTarget", using + '[BindingAlias("get")] public class Action {}',
                [m], "CS0592")
    compile_ref("RepeatedMarker", using +
                "public class C { [Sensitive, Sensitive] public int X { get; set; } }",
                [m], "CS0579")
    compile_ref("NoMetadata", "public class C : Azesp.Attributes.SensitiveAttribute {}",
                [a], "CS0234")
    compile_ref("NoBehavior", "public interface I : Azesp.Abstractions.IIdentifier {}",
                [m], "CS0234")
    compile_ref("NoProvider", "public interface I : Azesp.Abstractions.IDataSource {}",
                [a, m], "CS0234")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("sdk", type=Path, help="Verified .NET SDK 10.0.405 installation root")
    args = parser.parse_args()
    semantic_examples()
    with tempfile.TemporaryDirectory() as directory:
        compile_examples(args.sdk.resolve(), Path(directory))
