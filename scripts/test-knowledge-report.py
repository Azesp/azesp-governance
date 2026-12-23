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

        self.env.update(GITHUB_REPOSITORY="Azesp/example", EXPECTED_REPO="Azesp/example",
                        EXPECTED_RUN="1", EXPECTED_ATTEMPT="1", CHECKOUT_SHA="a"*40,
                        GITHUB_EVENT_NAME="pull_request", EXPECTED_EVENT="pull_request",
                        GITHUB_REF="refs/pull/227/merge", EXPECTED_REF="refs/pull/227/merge",
                        PR_HEAD="b"*40, PAYLOAD_HEAD="b"*40, RUNNER_OS="Linux",
                        RUNNER_ARCH="X64", VALIDATOR_SHA=adapter["PIN"])
        for i, phase in enumerate(("fixtures", "repository")):
            stamp = "2026-01-01T00:00:00+00:00"
            data = dict(phase=phase, start=2000000+i*4000000, end=5000000+i*4000000,
                        startedUtc=stamp, endedUtc=stamp, exitCode=0, runId="1", attempt="1", sha="a"*40)
            (self.root / (phase+".json")).write_text(json.dumps(data))

    def test_provenance(self):
        self.run_report(True)
        details = self.details
        self.assertEqual(details["prHeadSha"], "b"*40)
        self.assertEqual(details["ref"], "refs/pull/227/merge")
        self.assertEqual(details["validatorRevision"], adapter["PIN"])
        self.assertIn("Withheld", details["omissions"]["validatorOutput"])
        for phase in details["phases"].values():
            self.assertEqual((phase["exitCode"], phase["durationMs"]), (0, 3))

    def test_non_pr(self):
        self.env.update(GITHUB_EVENT_NAME="push", EXPECTED_EVENT="push", PR_HEAD="", PAYLOAD_HEAD="",
                        GITHUB_REF="refs/heads/main", EXPECTED_REF="refs/heads/main")
        self.run_report(True)
        self.assertIn("Not applicable", self.details["omissions"]["prHeadSha"])

    def test_identity_rejection(self):
        for key in ("GITHUB_REPOSITORY", "GITHUB_REF", "GITHUB_SHA", "PR_HEAD", "PAYLOAD_HEAD",
                    "GITHUB_RUN_ID", "GITHUB_RUN_ATTEMPT", "RUNNER_ARCH", "VALIDATOR_SHA"):
            for value in (None, "UNSAFE_CANARY!"):
                with self.subTest(key=key, value=value), patch.dict(self.env):
                    if value is None:
                        del self.env[key]
                    else:
                        self.env[key] = value
                    self.assertEqual(self.run_report()[0]["execution.identity"], "failed")
        for key, value in (("EXPECTED_RUN","2"), ("CHECKOUT_SHA","d"*40), ("PR_HEAD","e"*40)):
            with patch.dict(self.env, {key:value}):
                self.assertEqual(self.run_report()[0]["execution.identity"], "failed")

    def test_phase_rejection(self):
        path = self.root / "repository.json"
        original = json.loads(path.read_text())
        for key, value in (("exitCode",1), ("end",0), ("start",1), ("attempt","2"),
                           ("startedUtc","UNSAFE_CANARY"), ("phase","fixtures")):
            path.write_text(json.dumps(dict(original, **{key:value})))
            self.assertEqual(self.run_report()[0]["execution.repository"], "failed")
        path.unlink()
        self.assertEqual(self.run_report()[0]["execution.repository"], "failed")

    def test_record_real_failure(self):
        path = self.root / "repository.json"
        path.write_text(json.dumps(dict(json.loads(path.read_text()), exitCode=1)))
        self.env["REPOSITORY"] = "failure"
        self.run_report()
        self.assertEqual(self.details["phases"]["repository"]["exitCode"], 1)

    def run_report(self, success=False):
        out = Path(tempfile.mkdtemp(dir=self.root)) / "published"
        with patch("time.monotonic_ns", return_value=43000000), patch("platform.machine", return_value="x86_64"):
            self.assertIs(adapter["produce"](self.root, self.root, out, self.env), success)
        report = json.loads((out / "report.json").read_text())
        self.details = details = json.loads((out / "knowledge-details.json").read_text())
        self.assertNotIn("UNSAFE_CANARY", str([report, details]))
        rules = {r["id"]: r["outcome"] for r in details["rules"]}
        self.assertEqual(len(rules), 33)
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
