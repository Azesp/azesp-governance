import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("bootstrap", Path(__file__).with_name("local-bootstrap.py"))
bootstrap = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bootstrap)

class BootstrapTests(unittest.TestCase):
    def test_install_preserves_customization(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "steering.md"
            bootstrap.install(p, "original")
            bootstrap.install(p, "original")
            with self.assertRaises(RuntimeError):
                bootstrap.install(p, "replacement")
            self.assertEqual(p.read_text(), "original")

    def test_unapproved_clone_fails_before_writes(self):
        with tempfile.TemporaryDirectory() as d, patch.object(bootstrap.subprocess, "run") as run:
            with self.assertRaises(RuntimeError):
                bootstrap.clone_missing(Path(d), ["valid", "../escape"], {"valid": {}})
            run.assert_not_called()

    def test_existing_destination_preserved(self):
        with tempfile.TemporaryDirectory() as d, patch.object(bootstrap.subprocess, "run") as run:
            (Path(d) / "valid").mkdir()
            bootstrap.clone_missing(Path(d), ["valid"], {"valid": {}})
            run.assert_not_called()

    def test_clone_explicit_approved(self):
        with tempfile.TemporaryDirectory() as d, patch.object(bootstrap.subprocess, "run") as run:
            bootstrap.clone_missing(Path(d), ["valid"], {"valid": {}})
            run.assert_called_once_with(["git", "clone", "https://github.com/Azesp/valid.git", str(Path(d) / "valid")], check=True)

if __name__ == "__main__":
    unittest.main()
