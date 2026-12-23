"""Embed alongside the structured validator so callers never supply executable code."""
import json
import os
import time
from datetime import datetime, timezone


import platform
import re

PIN = "fec8303fa77b1083440b300e3a828627bc8f77b2"


def provenance(env, omissions):
    fields = {}
    def field(key, source, pattern, expected):
        value = env.get(source, "")
        if not re.fullmatch(pattern, value) or value != expected:
            omissions[key] = "Unavailable or inconsistent with workflow context"
            value = None
        fields[key] = value

    sha = r"(?!0{40}$)[0-9a-f]{40}"
    field("repository", "GITHUB_REPOSITORY", r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+", env.get("EXPECTED_REPO"))
    field("sha", "GITHUB_SHA", sha, env.get("CHECKOUT_SHA"))
    field("runId", "GITHUB_RUN_ID", r"[1-9][0-9]{0,19}", env.get("EXPECTED_RUN"))
    field("attempt", "GITHUB_RUN_ATTEMPT", r"[1-9][0-9]{0,9}", env.get("EXPECTED_ATTEMPT"))
    field("event", "GITHUB_EVENT_NAME", r"pull_request|push|workflow_dispatch|schedule|merge_group", env.get("EXPECTED_EVENT"))
    field("runnerOS", "RUNNER_OS", "Linux", "Linux")
    field("architecture", "RUNNER_ARCH", "X64|ARM64", {"x86_64": "X64", "aarch64": "ARM64"}.get(platform.machine()))
    field("validatorRevision", "VALIDATOR_SHA", sha, PIN)
    fields["python"] = platform.python_version()
    pr = fields["event"] == "pull_request"
    if pr:
        field("prHeadSha", "PR_HEAD", sha, env.get("PAYLOAD_HEAD"))
    elif fields["event"] and not env.get("PR_HEAD") and not env.get("PAYLOAD_HEAD"):
        omissions["prHeadSha"] = "Not applicable for " + fields["event"]
    else:
        fields["prHeadSha"] = None
        omissions["prHeadSha"] = "Contradictory or unavailable event identity"
    pattern = r"refs/pull/[1-9][0-9]*/merge" if pr else r"refs/(heads|tags)/[A-Za-z0-9_.+/-]+"
    field("ref", "GITHUB_REF", pattern, env.get("EXPECTED_REF"))
    return fields


def phase_evidence(temp, name, status, identity, lower, upper):
    try:
        row = json.loads((temp / (name + ".json")).read_text())
        if row["phase"] != name or any(row[k] != identity[k] for k in ("sha", "runId", "attempt")):
            return None
        start, end, code = row["start"], row["end"], row["exitCode"]
        if not all(type(x) is int for x in (start, end, code)) or not lower <= start <= end <= upper:
            return None
        if not -127 <= code <= 255 or status != ("success" if code == 0 else "failure"):
            return None
        stamps = [datetime.fromisoformat(row[k]) for k in ("startedUtc", "endedUtc")]
        if any(t.utcoffset() != timezone.utc.utcoffset(None) for t in stamps):
            return None
        arg = "--test" if name == "fixtures" else "."
        return dict(startedUtc=stamps[0].isoformat(), endedUtc=stamps[1].isoformat(),
                    durationMs=(end-start)//1_000_000, outcome=status, exitCode=code,
                    command=["python3", "-I", ".knowledge-validator/scripts/validate-project-knowledge.py", arg],
                    configuration="isolated-offline"), end
    except (OSError, KeyError, ValueError, TypeError, OverflowError):
        return None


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
    omissions = {"validatorOutput": "Withheld because diagnostics may contain untrusted repository content",
                 "restore": "Not applicable to standard-library offline validation"}
    identity = provenance(env, omissions)
    add("execution.identity", all(identity.values()), "Verify checkout, event, runner and workflow identity")
    if duration is None:
        omissions["durationMs"] = "Missing or invalid monotonic start"
    lower = ticks if duration is not None else None
    phases = {}
    checks = {}
    for phase in ("fixtures", "repository"):
        status = env.get(phase.upper())
        checks[phase] = status if status in ("success", "failure", "skipped", "cancelled") else "unavailable"
        evidence = phase_evidence(temp, phase, checks[phase], identity, lower, end)
        if evidence:
            phases[phase], lower = evidence
        else:
            phases[phase] = None
            omissions[phase] = "Phase metadata missing, stale or inconsistent with step result"
        add("execution." + phase, bool(evidence) and checks[phase] == "success",
            "Verify pinned " + phase + " outcome, timing and exit code")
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
                  runId=identity["runId"] or "unavailable", category="knowledge", status="passed" if ok else "failed",
                  durationMs=duration, summary=summary, findings=findings,
                  artifacts=[dict(type="json", path="knowledge-details.json")], qualityGate=dict(passed=ok))
    details = dict(checks=checks, rules=rules, startedUtc=start_utc, endedUtc=utc,
                   durationMs=duration, remediation=[f["message"] for f in findings],
                   phases=phases, omissions=omissions, **identity)
    out.mkdir()
    for name, data in (("knowledge-details", details), ("report", report)):
        (out / (name + ".json")).write_text(json.dumps(data, indent=2))
    return ok


if __name__ == "__main__":
    try:
        event = json.loads(pathlib.Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
        os.environ["PAYLOAD_HEAD"] = event.get("pull_request", {}).get("head", {}).get("sha", "")
    except (OSError, ValueError, KeyError, AttributeError, TypeError):
        os.environ["PAYLOAD_HEAD"] = "invalid"
    raise SystemExit(0 if produce(pathlib.Path.cwd(), pathlib.Path(os.environ["RUNNER_TEMP"]),
                                  pathlib.Path(os.environ["RUNNER_TEMP"]) / "knowledge-report", os.environ) else 1)
