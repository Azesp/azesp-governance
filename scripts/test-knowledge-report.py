"""Run the actual embedded producer against disposable repositories."""
import json
import tempfile
import textwrap
import unittest
from pathlib import Path
from unittest.mock import patch

workflow = Path(__file__).resolve().parents[1] / ".github/workflows/project-knowledge.yml"
source = workflow.read_text().split("python3 -I - <<'PY'\n")[1].split("          PY\n")[0]
adapter = {"__name__": "fixture"}
exec(textwrap.dedent(source), adapter)


class Evidence(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        for name in adapter["REQUIRED"] + adapter["DIRECTORY_INDEXES"]:
            path = self.root / name
            path.parent.mkdir(exist_ok=True)
            path.write_text("Fixture")
        (self.root / "AGENTS.md").write_text("[Skill](SKILL.md)")
        (self.root / "SKILL.md").write_text("\n".join("# " + s for s in adapter["SECTIONS"]))
        self.start = self.root / "knowledge-start"
        self.start.write_text(json.dumps(dict(ticks=1000000, utc="2026-01-01T00:00:00+00:00")))
        self.log = self.root / "knowledge-validation"
        self.log.write_text("Project knowledge structure passed\n")
        self.env = dict(GITHUB_RUN_ID="1", GITHUB_RUN_ATTEMPT="1", GITHUB_SHA="a"*40,
                        FIXTURES="success", REPOSITORY="success")

    def run_report(self, success=False):
        out = self.root / "published"
        with patch("time.monotonic_ns", return_value=43000000):
            self.assertIs(adapter["produce"](self.root, self.root, out, self.env), success)
        report = json.loads((out / "report.json").read_text())
        details = json.loads((out / "knowledge-details.json").read_text())
        self.assertNotIn("UNSAFE_CANARY", str([report, details]))
        rules = {r["id"]: r["outcome"] for r in details["rules"]}
        self.assertEqual(len(rules), 32)
        self.assertEqual(report["summary"]["total"], len(rules))
        self.assertEqual(report["summary"]["passed"], list(rules.values()).count("passed"))
        self.assertEqual(report["summary"]["failed"], len(report["findings"]))
        self.assertEqual(report["qualityGate"]["passed"], success)
        return rules, report["durationMs"]

    def test_success(self):
        self.assertEqual(self.run_report(True)[1], 42)

    def test_clock_jumps(self):
        import datetime
        for year in (2020, 2030):
            with patch.dict(adapter, datetime=type("Clock", (), {"now": lambda zone: datetime.datetime(year,1,1,tzinfo=zone),
                                                                 "fromisoformat": datetime.datetime.fromisoformat})):
                self.assertEqual(self.run_report(True)[1], 42)
                (self.root / "published").rename(self.root / str(year))

    def test_missing_start(self):
        self.start.unlink()
        self.assertIsNone(self.run_report()[1])

    def test_bad_start(self):
        self.start.write_text("UNSAFE_CANARY")
        self.assertIsNone(self.run_report()[1])

    def test_missing_log(self):
        self.log.unlink()
        self.assertEqual(self.run_report()[0]["execution.log"], "failed")

    def test_skipped(self):
        self.env["FIXTURES"] = "skipped"
        self.assertEqual(self.run_report()[0]["execution.fixtures"], "failed")

    def test_failed_validator(self):
        self.env["REPOSITORY"] = "failure"
        self.log.write_text("Authorization: UNSAFE_CANARY")
        self.assertEqual(self.run_report()[0]["execution.repository"], "failed")

    def test_missing_result(self):
        with patch.dict(adapter, validate=lambda root, results: []):
            self.assertEqual(self.run_report()[0]["document.README.md"], "unavailable")

    def test_distinct_rules(self):
        (self.root / "README.md").unlink()
        (self.root / "docs/README.md").write_text("[x](UNSAFE_CANARY)")
        self.env["REPOSITORY"] = "failure"
        self.log.write_text("Broken local link UNSAFE_CANARY")
        rules, _ = self.run_report()
        self.assertEqual(rules["document.README.md"], "failed")
        self.assertEqual(rules["links.README.md"], "unavailable")
        self.assertEqual(rules["links.docs/README.md"], "failed")


if __name__ == "__main__":
    unittest.main()
