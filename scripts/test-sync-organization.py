import importlib.util
import json
from pathlib import Path
import tempfile
import subprocess
import os
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("sync", Path(__file__).with_name("sync-organization.py"))
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)
repo = {"name":"sample","owner":{"login":"Azesp"},"archived":False,"disabled":False,"default_branch":"main"}

class Tests(unittest.TestCase):
    def test_missing_opt_in(self):
        with tempfile.TemporaryDirectory() as d, patch.object(sync,"git") as g:
            self.assertEqual(sync.refresh(Path(d),repo),"MISSING")
            g.assert_not_called()
            self.assertEqual(sync.refresh(Path(d),repo,True),"CLONED")
            g.assert_called_once()
    def test_nonrepo_preserved(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d)/"sample").mkdir()
            with self.assertRaises(ValueError):
                sync.refresh(Path(d),repo)
    def test_dirty_and_active(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d)/"sample"/".git").mkdir(parents=True)
            for values, expected in [(["https://github.com/Azesp/sample.git","","","abc"," M file"],"DIRTY PRESERVED"),(["https://github.com/Azesp/sample.git","","","abc","","feature"],"ACTIVE BRANCH PRESERVED")]:
                with patch.object(sync,"git",side_effect=values) as g:
                    self.assertEqual(sync.refresh(Path(d),repo),expected)
                    self.assertFalse(any("merge" in c.args for c in g.call_args_list))
    def test_invalid_name(self):
        with self.assertRaises(ValueError):
            sync.refresh(Path("."),dict(repo,name="../escape"),True)

    def test_clone_scope_preflight(self):
        with tempfile.TemporaryDirectory() as d, patch.object(sync, "git") as g:
            rows = [dict(repo, name="codegen"), repo]
            with self.assertRaises(ValueError):
                sync.synchronize(Path(d), rows, ["codegen", "sample"])
            g.assert_not_called()
            sync.synchronize(Path(d), rows, ["codegen"])
            g.assert_called_once()
            self.assertFalse((Path(d) / "sample").exists())

    def test_paginated_discovery(self):
        rows = [repo, dict(repo, name="other", description="two\nlines")]
        payload = "\n".join(json.dumps(row) for row in rows) + "\n"
        with patch.object(sync.shutil, "which", return_value="gh"), \
                patch.object(sync.subprocess, "check_output", return_value=payload) as gh:
            self.assertEqual(sync.discover(), rows)
            command = gh.call_args.args[0]
            self.assertIn("--paginate", command)
            self.assertIn("--jq", command)
            self.assertNotIn("--slurp", command)
            for suffix in ("[", "{}", "null", json.dumps(repo), json.dumps(dict(repo, name="../unsafe"))):
                gh.return_value = payload + suffix
                with self.assertRaises(ValueError):
                    sync.discover()
            gh.side_effect = subprocess.CalledProcessError(1, "gh")
            with self.assertRaises(subprocess.CalledProcessError):
                sync.discover()

    def test_wrapper(self):
        base = Path(__file__).resolve().parent
        wrapper = (["pwsh", "-NoProfile", "-File", str(base / "sync-organization.ps1"), "-Workspace"]
                   if os.name == "nt" else ["bash", str(base / "sync-organization.sh")])
        with tempfile.TemporaryDirectory(prefix="sync test ") as d:
            # A disposable executable shim supplies only an empty discovery response.
            gh = Path(d) / ("gh.cmd" if os.name == "nt" else "gh")
            gh.write_text("@exit /b 0\n" if os.name == "nt" else "#!/bin/sh\nexit 0\n")
            gh.chmod(0o700)
            env = dict(os.environ, PATH=d + os.pathsep + os.environ["PATH"])
            good = subprocess.run(wrapper + [d], env=env, capture_output=True, timeout=30)
            self.assertEqual(good.returncode, 0, good.stderr)
            bad = subprocess.run(wrapper + [str(Path(d) / "missing")], env=env,
                                 capture_output=True, timeout=30)
            self.assertNotEqual(bad.returncode, 0)


class RealGit(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="sync repo ")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.local = self.root / "sample"
        self.upstream = self.root / "upstream"
        self.original = sync.git
        self.original("init", "-q", "-b", "main", str(self.upstream))
        (self.upstream / ".gitignore").write_text("local.txt\nprivate/\n")
        self.commit("base")
        self.original("clone", "-q", str(self.upstream), str(self.local))
        self.before = self.cmd(self.local, "rev-parse", "HEAD")

    def cmd(self, path, *args):
        return self.original("-C", str(path), *args)

    def commit(self, message):
        self.cmd(self.upstream, "add", "-f", ".")
        self.cmd(self.upstream, "-c", "user.email=test@example.invalid", "-c",
                 "user.name=Fixture", "commit", "-qm", message)

    def refresh(self):
        def fixture(*args):
            # Only provenance is substituted. Fetch and all tree operations use real Git.
            if args[2:] == ("remote", "get-url", "origin"):
                return "https://github.com/Azesp/sample.git"
            return self.original(*args)
        with patch.object(sync, "git", side_effect=fixture):
            return sync.refresh(self.root, repo)

    def test_ignored_collisions_and_narrow_refspec(self):
        self.assertEqual(self.refresh(), "CURRENT")
        self.cmd(self.local, "config", "remote.origin.fetch", "+refs/heads/other:refs/remotes/origin/other")
        for path in (self.local, self.upstream):
            (path / "private").mkdir()
            for name in ("local.txt", "private/local.txt"):
                (path / name).write_bytes(path.name.encode())
        self.commit("tracking previously ignored paths")
        incoming = self.cmd(self.upstream, "rev-parse", "HEAD")
        self.assertNotEqual(incoming, self.before)
        self.assertEqual(self.refresh(), "RECONCILE " + incoming)
        self.assertEqual(self.cmd(self.local, "rev-parse", "HEAD"), self.before)
        for name in ("local.txt", "private/local.txt"):
            self.assertEqual((self.local / name).read_bytes(), b"sample")

    def test_directory_replaced_by_file_and_active_branch(self):
        folder = self.local / "private"
        folder.mkdir()
        (folder / "local").write_bytes(b"keep")
        (self.upstream / "private").write_bytes(b"tracked file")
        self.commit("incoming file")
        self.assertTrue(self.refresh().startswith("RECONCILE "))
        self.cmd(self.local, "switch", "-qc", "feature")
        self.assertEqual(self.refresh(), "ACTIVE BRANCH PRESERVED")
        self.assertEqual(self.cmd(self.local, "branch", "--show-current"), "feature")
        self.assertEqual(self.cmd(self.local, "rev-parse", "HEAD"), self.before)
        self.assertEqual((folder / "local").read_bytes(), b"keep")

    def test_dirty_and_failed_fetch(self):
        dirty = self.local / ".gitignore"
        dirty.write_bytes(b"preserve")
        self.assertEqual(self.refresh(), "DIRTY PRESERVED")
        self.cmd(self.local, "remote", "set-url", "origin", str(self.root / "missing"))
        with self.assertRaises(subprocess.CalledProcessError):
            self.refresh()
        self.assertEqual(dirty.read_bytes(), b"preserve")
        self.assertEqual(self.cmd(self.local, "rev-parse", "HEAD"), self.before)


if __name__ == "__main__":
    unittest.main()
