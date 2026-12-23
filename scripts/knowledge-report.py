"""Embed alongside the structured validator so callers never supply executable code."""
import json
import os
import time
from datetime import datetime, timezone


def produce(root, temp, out, env):
    end = time.monotonic_ns()
    utc = datetime.now(timezone.utc).isoformat()
    start_utc = duration = None
    try:
        start = json.loads((temp / "knowledge-start").read_text())
        ticks = start["ticks"]
        stamp = datetime.fromisoformat(start["utc"])
        if type(ticks) is int and 0 < ticks <= end and stamp.utcoffset() == timezone.utc.utcoffset(None):
            duration = (end - ticks) // 1_000_000
            start_utc = stamp.isoformat()
    except (OSError, ValueError, TypeError, KeyError, OverflowError):
        pass

    rules = []
    def add(code, result, remedy):
        state = "passed" if result is True else "failed" if result is False else "unavailable"
        rules.append(dict(id=code, outcome=state, remediation=None if result is True else remedy))

    add("execution.timing", duration is not None, "Restore monotonic start and UTC metadata")
    checks = {}
    for phase in ("fixtures", "repository"):
        status = env.get(phase.upper())
        checks[phase] = status if status in ("success", "failure", "skipped", "cancelled") else "unavailable"
        add("execution." + phase, checks[phase] == "success", "Run the pinned " + phase + " check")
    try:
        log = (temp / "knowledge-validation").read_bytes()
        usable = bool(log.strip()) and (checks["repository"] != "success" or
                                        log.strip() == b"Project knowledge structure passed")
    except OSError:
        usable = False
    add("execution.log", usable, "Restore the pinned validation log and check its exit status")
    expected = {"agents.discovery": "Link SKILL.md from AGENTS.md"}
    for doc in REQUIRED + DIRECTORY_INDEXES:
        expected["document." + doc] = "Restore nonempty " + doc
        expected["links." + doc] = "Repair local links in " + doc
    for section in SECTIONS:
        expected["skill." + section] = "Restore SKILL.md heading " + section
    results = {}
    try:
        errors = validate(root, results)
        complete = set(results) == set(expected) and all(type(v) is bool for v in results.values())
        consistent = complete and (not errors) == all(results.values()) == (checks["repository"] == "success")
    except Exception:
        # Repository paths and exception messages are untrusted.
        consistent = False
    add("execution.reconcile", consistent, "Reconcile structured rules with pinned validation")
    for code, remedy in expected.items():
        add(code, results.get(code), remedy)
    findings = [dict(code=r["id"], severity="high", message=r["remediation"])
                for r in rules if r["outcome"] != "passed"]
    ok = not findings
    summary = dict(total=len(rules), passed=len(rules)-len(findings), failed=len(findings), skipped=0, warnings=0)
    report = dict(schemaVersion="1.0", tool=dict(name="project-knowledge", version="1"),
                  runId=env["GITHUB_RUN_ID"], category="knowledge", status="passed" if ok else "failed",
                  durationMs=duration, summary=summary, findings=findings,
                  artifacts=[dict(type="json", path="knowledge-details.json")], qualityGate=dict(passed=ok))
    details = dict(checks=checks, rules=rules, startedUtc=start_utc, endedUtc=utc,
                   durationMs=duration, remediation=[f["message"] for f in findings],
                   sha=env["GITHUB_SHA"], attempt=env["GITHUB_RUN_ATTEMPT"])
    out.mkdir()
    for name, data in (("knowledge-details", details), ("report", report)):
        (out / (name + ".json")).write_text(json.dumps(data, indent=2))
    return ok


if __name__ == "__main__":
    raise SystemExit(0 if produce(pathlib.Path.cwd(), pathlib.Path(os.environ["RUNNER_TEMP"]),
                                  pathlib.Path(os.environ["RUNNER_TEMP"]) / "knowledge-report", os.environ) else 1)
