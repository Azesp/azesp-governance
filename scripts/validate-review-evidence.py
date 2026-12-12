"""Structural review preflight; never authenticates identity or authorizes merge."""
import json
import re
import sys

CHECKS = ("requirements", "architecture", "correctness", "security", "dependencies",
          "licensing", "tests", "compatibility", "performance", "reproducibility",
          "ci", "documentation", "rollback", "governance")

def validate(record, head, base):
    def require(condition, reason):
        if not condition:
            raise ValueError(reason)
    def nonempty(value):
        return isinstance(value, str) and bool(value.strip())
    require(all(isinstance(x, str) and re.fullmatch(r"[0-9a-f]{40}", x)
                for x in (head, base)), "Invalid live SHA")
    require(record["headSha"] == head and record["baseSha"] == base, "Stale review")
    require(bool(re.fullmatch(r"Azesp/[A-Za-z0-9_.-]+#[1-9][0-9]*", record["pr"])), "Invalid PR")
    for key in ("issue", "reviewer", "context", "runId", "authorityEvidence"):
        require(nonempty(record[key]), "Missing " + key)
    contributors = record["contributors"]
    require(isinstance(contributors, list) and contributors and all(map(nonempty, contributors)), "Missing contributors")
    require(record["reviewer"].strip().casefold() not in {x.strip().casefold() for x in contributors}, "Self review")
    require(record["disposition"] == "accepted", "Not accepted")
    require(set(record["checklist"]) == set(CHECKS), "Incomplete checklist")
    for item in record["checklist"].values():
        require(item["status"] in ("pass", "not-applicable") and nonempty(item["evidence"]), "Unresolved check")
    require(isinstance(record["ciEvidence"], list) and record["ciEvidence"] and all(map(nonempty, record["ciEvidence"])), "Missing CI evidence")
    require(isinstance(record["findings"], list), "Missing findings")
    for finding in record["findings"]:
        require(finding["blocking"] is False, "Blocking finding")
        require(finding["severity"] in ("critical", "high", "medium", "low"), "Invalid severity")
        for key in ("id", "location", "impact", "correction", "verification"):
            require(nonempty(finding[key]), "Incomplete finding")
    return True

def test():
    from copy import deepcopy
    head, base = "a"*40, "b"*40
    record = dict(pr="Azesp/example#1", issue="Azesp/example#2", headSha=head,
                  baseSha=base, reviewer="agent-b", contributors=["agent-a"],
                  context="fixture", runId="unavailable", authorityEvidence="fixture",
                  disposition="accepted", ciEvidence=["fixture"], findings=[],
                  checklist={k: dict(status="pass", evidence="fixture") for k in CHECKS})
    assert validate(record, head, base)
    for change in (dict(reviewer=" Agent-A "), dict(headSha=base), dict(baseSha=head),
                   dict(checklist={}), dict(ciEvidence=[]), dict(disposition="blocked"),
                   dict(findings=[dict(blocking=True)])):
        try:
            validate(deepcopy(record) | change, head, base)
        except ValueError:
            continue
        raise AssertionError("Invalid evidence accepted")

if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        test()
    elif len(sys.argv) == 4:
        with open(sys.argv[1]) as stream:
            validate(json.load(stream), sys.argv[2], sys.argv[3])
        print("Structural preflight passed; independently verify evidence and authority.")
    else:
        raise SystemExit("Usage: validate-review-evidence.py FILE LIVE_HEAD LIVE_BASE or --test")
