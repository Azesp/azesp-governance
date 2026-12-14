from contextlib import redirect_stdout
import importlib.util
from io import StringIO
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("bootstrap", Path(__file__).with_name("local-bootstrap.py"))
bootstrap = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bootstrap)
SHA = "a" * 40
ROOT = Path(__file__).resolve().parents[1]
REPO = dict(name="codegen", owner={"login": "Azesp"}, archived=False, disabled=False)


class BootstrapTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="bootstrap case ")
        self.addCleanup(tmp.cleanup)
        self.workspace = Path(tmp.name).resolve()
        self.path = self.workspace / bootstrap.STEERING
        self.manifest = json.loads((ROOT / bootstrap.MANIFEST).read_text())
        discovery = patch.object(bootstrap.sync, "discover", return_value=[REPO])
        discovery.start()
        self.addCleanup(discovery.stop)

    def install(self, content="original", requested=()):
        with redirect_stdout(StringIO()):
            bootstrap.setup(ROOT, self.workspace, SHA, content, requested)

    def test_install_preserves_customization(self):
        self.install()
        self.install()
        with self.assertRaises(ValueError):
            self.install("replacement")
        self.assertEqual(self.path.read_text(), "original")

    def test_linked_parent(self):
        outside = self.workspace / "other"
        outside.mkdir()
        link = self.workspace / ".kiro"
        if os.name == "nt":
            subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(outside)], check=True)
        else:
            link.symlink_to(outside, target_is_directory=True)
        with self.assertRaises(ValueError):
            self.install()
        self.assertEqual(list(outside.iterdir()), [])

    @unittest.skipIf(os.name == "nt", "Directory junction exercised on Windows")
    def test_dangling_destination(self):
        self.path.parent.mkdir(parents=True)
        target = self.workspace / "missing"
        self.path.symlink_to(target)
        with self.assertRaises(ValueError):
            self.install()
        self.assertFalse(target.exists())

    def test_unapproved_clone_fails_before_writes(self):
        with patch.object(bootstrap.sync, "git", return_value='[{"name":"codegen"}]'), \
                patch.object(bootstrap.sync, "refresh") as refresh:
            for names in (["codegen", "../escape"], ["unknown"], ["codegen", "codegen"]):
                with self.assertRaises(ValueError):
                    self.install(requested=names)
            refresh.assert_not_called()
            self.assertFalse(self.path.parent.exists())

    def test_failed_clone_preserved_on_retry(self):
        def git(*args):
            if "show" in args:
                return '[{"name":"codegen"}]'
            raise subprocess.CalledProcessError(1, "clone")
        with patch.object(bootstrap.sync, "git", side_effect=git):
            with self.assertRaises(subprocess.CalledProcessError):
                self.install(requested=["codegen"])
            self.assertTrue((self.workspace / "codegen").is_dir())
            with self.assertRaises(SystemExit):
                self.install(requested=["codegen"])
            self.assertFalse(self.path.exists())

    def snapshot(self, dirty="", head=SHA, missing=None):
        def git(*args):
            if "get-url" in args:
                return "https://github.com/Azesp/azesp-governance.git"
            if "rev-parse" in args:
                return head if args[-1] == "HEAD" else SHA
            if "status" in args:
                return dirty
            if "show" in args:
                self.assertTrue(args[-1].startswith(SHA + ":"))
                path = args[-1].split(":", 1)[1]
                if path == missing:
                    raise subprocess.CalledProcessError(1, "show")
                return json.dumps(self.manifest) if path == bootstrap.MANIFEST else path
            self.assertIn("fetch", args)
        output = StringIO()
        with patch.object(bootstrap.sync, "git", side_effect=git), redirect_stdout(output):
            self.assertEqual(bootstrap.snapshot(ROOT), (SHA, bootstrap.STEERING + "\n"))
        return output.getvalue()

    def test_changed_manifest_and_missing_input(self):
        self.manifest["files"].append("skills/README.md")
        self.assertIn("--- skills/README.md ---", self.snapshot())
        with self.assertRaises(subprocess.CalledProcessError):
            self.snapshot(missing=bootstrap.STEERING)

    def test_invalid_manifest(self):
        for change in (dict(ref="main"), dict(schemaVersion=True), dict(source="other"),
                       dict(preserveLocalCustomizations=False), dict(files=["AGENTS.md"]),
                       dict(files=self.manifest["files"] + ["../outside.md"])):
            with self.assertRaises(ValueError):
                bootstrap.managed_files(json.dumps(self.manifest | change))

    def test_stale_and_dirty_checkout(self):
        with self.assertRaises(SystemExit):
            self.snapshot(head="b" * 40)
        with self.assertRaises(SystemExit):
            self.snapshot(dirty="M AGENTS.md")

    def test_wrapper_refuses_wrong_origin(self):
        subprocess.run(["git", "init", "-q", str(self.workspace)], check=True)
        subprocess.run(["git", "-C", str(self.workspace), "remote", "add", "origin",
                        "https://example.invalid/wrong.git"], check=True)
        scripts = ROOT / "scripts"
        command = (["pwsh", "-NoProfile", "-File", str(scripts / "resume.ps1")]
                   if os.name == "nt" else ["bash", str(scripts / "resume.sh")])
        result = subprocess.run(command, env=dict(os.environ, AZESP_GOVERNANCE=str(self.workspace)),
                                capture_output=True, timeout=20)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(b"Bootstrap blocked", result.stderr)
        self.assertFalse((self.workspace / ".git/FETCH_HEAD").exists())


if __name__ == "__main__":
    unittest.main()
