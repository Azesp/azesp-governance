import importlib.util
from pathlib import Path
import tempfile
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
            for values, expected in [(["https://github.com/Azesp/sample.git",""," M file"],"DIRTY PRESERVED"),(["https://github.com/Azesp/sample.git","","","feature"],"ACTIVE BRANCH PRESERVED")]:
                with patch.object(sync,"git",side_effect=values) as g:
                    self.assertEqual(sync.refresh(Path(d),repo),expected)
                    self.assertFalse(any("merge" in c.args for c in g.call_args_list))
    def test_invalid_name(self):
        with self.assertRaises(ValueError):
            sync.refresh(Path("."),dict(repo,name="../escape"),True)

if __name__ == "__main__":
    unittest.main()
