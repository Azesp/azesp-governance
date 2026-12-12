"""Offline fixtures for the R01 module inventory reader."""
import base64
import hashlib
import io
import tarfile
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from verify_r01_setup import compare, lookup

from r01_modules import comparison, emitted, verify_archive, verify_snapshot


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

    def test_emitted_only_nested_version_and_alias(self):
        self.assertEqual(emitted(self.stats, self.lock),
                         (["@org/parent@1.0.0", "resolved@2.0.0"], ["node:fs"]))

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
                      sha256="def", ncc="1", typescript="2", packages=["a@1"])
        with TemporaryDirectory() as tmp:
            directory = Path(tmp)
            (directory / "R01-entry-points.tsv").write_text(
                "id\taction\tentry\tcommit\tcomparison\tsha256\tncc\ttypescript\tpackages"
                "\tcritical\thigh\tmedium\tlow\nE01\texample\troot\tabc\texact\tdef"
                "\t1\t2\t1\t0\t1\t0\t0\n")
            packages = directory / "R01-emitted-packages.tsv"
            data = ("package\tentries\tcritical\thigh\tmedium\tlow\n"
                    "a@1\tE01\t-\tGHSA-example\t-\t-\n")
            packages.write_text(data)
            verify_snapshot([result], directory)
            for old, new in (("E01", "E02"), ("a@1", "a@2"), ("GHSA-example", "-")):
                packages.write_text(data.replace(old, new))
                with self.assertRaises(ValueError):
                    verify_snapshot([result], directory)

    def test_cached_archive(self):
        metadata = b'{"name":"a","version":"1","license":"MIT"}'
        stream = io.BytesIO()
        with tarfile.open(fileobj=stream, mode="w:gz") as archive:
            member = tarfile.TarInfo("package/package.json")
            member.size = len(metadata)
            archive.addfile(member, io.BytesIO(metadata))
        data = stream.getvalue()
        digest = hashlib.sha512(data)
        key = digest.hexdigest()
        row = dict(package="a@1", declared_license="MIT",
                   integrity="sha512-" + base64.b64encode(digest.digest()).decode())
        with TemporaryDirectory() as tmp:
            cache = Path(tmp)
            path = cache / "content-v2/sha512" / key[:2] / key[2:4] / key[4:]
            path.parent.mkdir(parents=True)
            path.write_bytes(data)
            verify_archive(cache, row)
            for change in (dict(package="b@1"), dict(declared_license="unknown")):
                with self.assertRaises(ValueError):
                    verify_archive(cache, row | change)
            path.write_bytes(data + b"changed")
            with self.assertRaises(ValueError):
                verify_archive(cache, row)

    def test_byte_comparisons(self):
        self.assertEqual(comparison(b"a\n", b"a\n"), "exact")
        self.assertEqual(comparison(b"a\n", b"a\r\n"), "CRLF")
        self.assertEqual(comparison(b"a\nb\n", b"a\r\nb"), "CRLF+final-LF")
        for bad in (b"a \n", b"a\n\n", b"b\n"):
            with self.assertRaises(ValueError):
                comparison(b"a\n", bad)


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
