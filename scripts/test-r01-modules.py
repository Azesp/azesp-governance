"""Offline fixtures for the R01 module inventory reader."""
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from r01_modules import comparison, emitted, verify_snapshot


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

    def test_byte_comparisons(self):
        self.assertEqual(comparison(b"a\n", b"a\n"), "exact")
        self.assertEqual(comparison(b"a\n", b"a\r\n"), "CRLF")
        self.assertEqual(comparison(b"a\nb\n", b"a\r\nb"), "CRLF+final-LF")
        for bad in (b"a \n", b"a\n\n", b"b\n"):
            with self.assertRaises(ValueError):
                comparison(b"a\n", bad)


if __name__ == "__main__":
    unittest.main()
