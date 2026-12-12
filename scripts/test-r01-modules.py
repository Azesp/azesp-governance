"""Offline fixtures for the R01 module inventory reader."""
import base64
import hashlib
import io
import tarfile
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from replay_r01_setup import attestation_coverage, compare_files, replay, validate_lock
from verify_r01_setup import compare, lookup

from r01_modules import comparison, emitted, verify_archive, verify_snapshot, verify_sources


def sri(data, kind="sha512"):
    return kind + "-" + base64.b64encode(hashlib.new(kind, data).digest()).decode()


class ModuleTests(unittest.TestCase):
    def setUp(self):
        self.chunk = {
            "files": ["index.js"],
            "modules": [
                {"name": "./src/main.ts + 2 modules", "modules": [
                    {"name": "./node_modules/@org/parent/index.js"},
                    {"name": "./node_modules/@org/parent/node_modules/alias/src/a.js"},
                ]},
                {"name": 'external "node:fs"'},
            ],
        }
        self.stats = dict(errorsCount=0, warningsCount=0, children=[], chunks=[self.chunk],
                          modules=[{"name": "./node_modules/unused/lib.js"}])
        self.lock = {"node_modules/@org/parent": {"version": "1.0.0"},
                     "node_modules/alias": {"version": "9.1.0"},
                     "node_modules/@org/parent/node_modules/alias":
                         {"name": "resolved", "version": "2.0.0"}}

        for path, record in self.lock.items():
            record.update(resolved="https://registry.npmjs.org/" + path + ".tgz",
                          integrity=sri(path.encode()))

    def test_emitted_only_nested_version_and_alias(self):
        sources, external = emitted(self.stats, self.lock)
        self.assertEqual(external, ["node:fs"])
        self.assertEqual(set(sources), {"@org/parent@1.0.0", "resolved@2.0.0"})
        nested = self.lock["node_modules/@org/parent/node_modules/alias"]
        self.assertEqual(sources["resolved@2.0.0"], (nested["resolved"], nested["integrity"]))

    def test_ambiguous_alias_fails_even_with_identical_version(self):
        nested = self.lock["node_modules/@org/parent/node_modules/alias"]
        self.chunk["modules"].append({"name": "./node_modules/alias/index.js"})
        self.lock["node_modules/alias"] = nested.copy()
        self.assertEqual(len(emitted(self.stats, self.lock)[0]), 2)
        for field in ("resolved", "integrity"):
            self.lock["node_modules/alias"] = nested | {field: "changed"}
            with self.assertRaisesRegex(ValueError, "Ambiguous lock"):
                emitted(self.stats, self.lock)

    def test_missing_pinned_source(self):
        for field in ("resolved", "integrity"):
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "Missing archive"):
                emitted(self.stats, self.lock | {"node_modules/@org/parent":
                        self.lock["node_modules/@org/parent"] | {field: ""}})

    def test_unknown_external(self):
        self.chunk["modules"].append({"name": 'external "third-party-package"'})
        with self.assertRaisesRegex(ValueError, "Non-built-in"):
            emitted(self.stats, self.lock)

    def test_incomplete_builds(self):
        for changes in (dict(errorsCount=1), dict(warningsCount=1), dict(children=[{}]),
                        dict(chunks=[]), dict(chunks=[self.chunk, self.chunk])):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                emitted(self.stats | changes, self.lock)

    def test_filtered_nested_modules(self):
        self.chunk["modules"][0]["filteredModules"] = 1
        with self.assertRaises(ValueError):
            emitted(self.stats, self.lock)

    def test_unknown_module_and_missing_lock_entry(self):
        with self.assertRaises(KeyError):
            emitted(self.stats, {})
        self.chunk["modules"].append({"name": "unrecognized"})
        with self.assertRaises(ValueError):
            emitted(self.stats, self.lock)

    def test_snapshot_requires_matching_membership_and_counts(self):
        result = dict(action="example", entry="root", commit="abc", comparison="exact",
                      sha256="def", ncc="1", typescript="2", packages=["a@1"],
                      sources={"a@1": ("fixture.tgz", sri(b"package"))})
        with TemporaryDirectory() as tmp:
            directory = Path(tmp)
            (directory / "R01-entry-points.tsv").write_text(
                "id\taction\tentry\tcommit\tcomparison\tsha256\tncc\ttypescript\tpackages"
                "\tcritical\thigh\tmedium\tlow\nE01\texample\troot\tabc\texact\tdef"
                "\t1\t2\t1\t0\t1\t0\t0\n")
            packages = directory / "R01-emitted-packages.tsv"
            data = ("package\tentries\tarchive\tintegrity\tcritical\thigh\tmedium\tlow\n"
                    f"a@1\tE01\tfixture.tgz\t{sri(b'package')}\t-\tGHSA-example\t-\t-\n")
            packages.write_text(data)
            verify_snapshot([result], directory)
            for old, new in (("E01", "E02"), ("a@1", "a@2"), ("GHSA-example", "-"),
                             ("fixture.tgz", "different.tgz"), (sri(b"package"), sri(b"changed"))):
                packages.write_text(data.replace(old, new))
                with self.assertRaises(ValueError):
                    verify_snapshot([result], directory)

    def test_archive_substitution_and_pinned_metadata(self):
        def populate(cache, extra):
            metadata = b'{"name":"a","version":"1","license":"MIT"}'
            stream = io.BytesIO()
            with tarfile.open(fileobj=stream, mode="w:gz") as archive:
                for name, data in [("package.json", metadata), ("index.js", extra)]:
                    member = tarfile.TarInfo("package/" + name)
                    member.size = len(data)
                    archive.addfile(member, io.BytesIO(data))
            data = stream.getvalue()
            key = hashlib.sha512(data).hexdigest()
            path = cache / "content-v2/sha512" / key[:2] / key[2:4] / key[4:]
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            return data, path

        with TemporaryDirectory() as tmp:
            cache = Path(tmp)
            data, path = populate(cache, b"original")
            other, _ = populate(cache, b"substitute")
            url = "https://registry.npmjs.org/a/-/a-1.tgz"
            row = dict(package="a@1", declared_license="MIT", archive=url, integrity=sri(data))
            source = (url, sri(data))
            build = dict(commit="abc", packages=["a@1"], sources={"a@1": source})
            verify_sources([build], [row], cache)
            for change in (dict(integrity=sri(other)), dict(archive=url + ".changed"),
                           dict(declared_license="unknown"), dict(package="b@1")):
                with self.subTest(change=change), self.assertRaises(ValueError):
                    verify_sources([build], [row | change], cache)
            conflicting = build | {"sources": {"a@1": (url, sri(other))}}
            with self.assertRaisesRegex(ValueError, "Ambiguous lock"):
                verify_sources([build, conflicting], [row], cache)
            with self.assertRaisesRegex(ValueError, "Conflicting"):
                verify_archive(cache, row, [source, (url, sri(other))])
            verify_archive(cache, row, [source, (url, sri(data, "sha1"))])
            with self.assertRaisesRegex(ValueError, "sha1"):
                verify_archive(cache, row, [source, (url, sri(other, "sha1"))])
            with self.assertRaisesRegex(ValueError, "differs from lock"):
                verify_archive(cache, row | dict(integrity=sri(data, "sha1")),
                               [source, (url, sri(data, "sha1"))])
            path.write_bytes(other)
            with self.assertRaisesRegex(ValueError, "Integrity mismatch"):
                verify_sources([build], [row], cache)

    def test_byte_comparisons(self):
        self.assertEqual(comparison(b"a\n", b"a\n"), "exact")
        self.assertEqual(comparison(b"a\n", b"a\r\n"), "CRLF")
        self.assertEqual(comparison(b"a\nb\n", b"a\r\nb"), "CRLF+final-LF")
        for bad in (b"a \n", b"a\n\n", b"b\n"):
            with self.assertRaises(ValueError):
                comparison(b"a\n", bad)


class ReplayTests(unittest.TestCase):
    @patch("replay_r01_setup.subprocess.check_output")
    @patch("replay_r01_setup.subprocess.run")
    def test_wrong_npm_stops_before_fetch_or_install(self, run, output):
        for version in ("11.19.0", "11.19.10", "11.19.1-rc.1", ""):
            with self.subTest(version=version), TemporaryDirectory() as root:
                run.reset_mock()
                output.return_value = version + "\n"
                with self.assertRaisesRegex(ValueError, "requires npm 11[.]19[.]1"):
                    replay(Path(root), False)
                self.assertEqual(output.call_args.args[0], ["npm", "--version"])
                self.assertEqual([call.args[0][0] for call in run.call_args_list], ["node"])

    def test_replay_rejects_unpinned_and_non_registry_downloads(self):
        record = {"resolved": "https://registry.npmjs.org/a/-/a-1.tgz",
                  "integrity": sri(b"package")}
        lock = {"packages": {"": {}, "node_modules/a": record}}
        validate_lock(lock)
        for change in ({"integrity": sri(b"package", "sha1")},
                       {"resolved": "https://registry.npmjs.org.example.invalid/a"},
                       {"integrity": "sha512-YQ=="}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                validate_lock({"packages": {"": {}, "node_modules/a": record | change}})

    def test_source_comparison_allows_only_documented_version_difference(self):
        with TemporaryDirectory() as tmp:
            src, pkg = Path(tmp) / "src", Path(tmp) / "pkg"
            for path in (src, pkg):
                path.mkdir()
                (path / "index.js").write_bytes(b"original")
            (src / "package.json").write_text('{"version": "1"}')
            (pkg / "package.json").write_text('{"version": "2"}')
            with patch("builtins.print") as notice:
                compare_files(pkg, src, 2, ("1", "2"))
                self.assertIn("REVIEW REQUIRED", notice.call_args.args[0])
            with self.assertRaises(ValueError):
                compare_files(pkg, src, 2)
            with self.assertRaises(ValueError):
                compare_files(pkg, src, 2, ("1", "3"))
            (pkg / "index.js").write_bytes(b"changed")
            with patch("builtins.print"), self.assertRaisesRegex(ValueError, "Source differs"):
                compare_files(pkg, src, 2, ("1", "2"))
            (pkg / "index.js").unlink()
            with self.assertRaises(ValueError):
                compare_files(pkg, src, 2, ("1", "2"))

    def test_attestations_are_scoped_to_emitted_versions(self):
        record = dict(name="a", version="1", attestations={"url": "fixture"},
                      attestationBundles=["fixture"])
        report = dict(invalid=[], missing=[], verified=[record, record, record | {"name": "dev"}])
        self.assertEqual(attestation_coverage(report, {"a@1", "a@2"}), (["a@1"], ["a@2"]))
        for change in ({"missing": ["x"]}, {"invalid": ["x"]},
                       {"verified": [record | {"attestationBundles": []}]}):
            with self.assertRaises(ValueError):
                attestation_coverage(report | change, {"a@1"})


class AdvisoryTests(unittest.TestCase):
    def test_advisory_identity_and_severity(self):
        rows = [dict(package="fixture@1", high="GHSA-one", medium="-", critical="-", low="-")]
        compare(rows, lambda kind, spec: {"GHSA-one": "high"} if kind == "npm" else {})
        for result in ({}, {"GHSA-other": "high"}, {"GHSA-one": "medium"}):
            with self.assertRaisesRegex(ValueError, "Review advisory changes"):
                compare(rows, lambda kind, spec: result if kind == "npm" else {})
        with self.assertRaisesRegex(ValueError, "setup-dotnet"):
            compare(rows, lambda kind, spec: {"GHSA-one": "high"})

    @patch("verify_r01_setup.urllib.request.urlopen")
    def test_pagination_and_withdrawals(self, request):
        import json
        withdrawn = {"withdrawn_at": "2026-01-01"}
        current = dict(withdrawn_at=None, severity="low", ghsa_id="GHSA-two",
                       vulnerabilities=[dict(package=dict(name="@org/pkg", ecosystem="npm"))])
        request.side_effect = [io.BytesIO(json.dumps(records).encode())
                               for records in ([withdrawn] * 100, [current])]
        self.assertEqual(lookup("npm", "@org/pkg@1.0.0"), {"GHSA-two": "low"})
        self.assertIn("page=2", request.call_args.args[0])
        self.assertIn("affects=%40org%2Fpkg%401.0.0", request.call_args.args[0])

    @patch("verify_r01_setup.urllib.request.urlopen")
    def test_api_errors_do_not_clear_findings(self, request):
        request.return_value = io.BytesIO(b'{"message":"rate limited"}')
        with self.assertRaisesRegex(ValueError, "Unexpected GitHub response"):
            lookup("npm", "fixture@1")


if __name__ == "__main__":
    unittest.main()
