"""Structural review preflight; never authenticates identity or authorizes merge."""
import json
import re
import sys

CHECKS = ("requirements", "architecture", "correctness", "security", "dependencies",
          "licensing", "tests", "compatibility", "performance", "reproducibility",
          "ci", "documentation", "rollback", "governance")

def validate(record, head, base, expected_pr, require_accepted=False):
    def require(condition, reason):
        if not condition:
            raise ValueError(reason)
    def nonempty(value):
        return isinstance(value, str) and bool(value.strip())
    require(all(isinstance(x, str) and re.fullmatch(r"[0-9a-f]{40}", x)
                for x in (head, base)), "Invalid live SHA")
    require(record["headSha"] == head and record["baseSha"] == base, "Stale review")
    require(bool(re.fullmatch(r"Azesp/[A-Za-z0-9_.-]+#[1-9][0-9]*", record["pr"])), "Invalid PR")
    require(record["pr"] == expected_pr, "Wrong PR")
    for key in ("issue", "reviewer", "context", "runId", "authorityEvidence"):
        require(nonempty(record[key]), "Missing " + key)
    contributors = record["contributors"]
    require(isinstance(contributors, list) and contributors and all(map(nonempty, contributors)), "Missing contributors")
    require(record["reviewer"].strip().casefold() not in {x.strip().casefold() for x in contributors}, "Self review")
    disposition = record["disposition"]
    require(disposition in ("accepted", "changes-required", "blocked"), "Invalid or stale disposition")
    require(not require_accepted or disposition == "accepted", "Not accepted")
    require(set(record["checklist"]) == set(CHECKS), "Incomplete checklist")
    for item in record["checklist"].values():
        require(item["status"] in ("pass", "not-applicable", "fail", "unverified") and nonempty(item["evidence"]), "Unresolved check")
    require(isinstance(record["ciEvidence"], list) and record["ciEvidence"] and all(map(nonempty, record["ciEvidence"])), "Missing CI evidence")
    require(isinstance(record["findings"], list), "Missing findings")
    ids = set()
    for finding in record["findings"]:
        require(isinstance(finding, dict), "Invalid finding")
        require(type(finding.get("blocking")) is bool, "Invalid blocking flag")
        require(nonempty(finding.get("id")), "Missing finding ID")
        require(finding["id"] not in ids, "Duplicate finding")
        ids.add(finding["id"])
        require(finding.get("severity") in ("critical", "high", "medium", "low"), "Invalid severity")
        for key in ("id", "location", "impact", "correction", "verification"):
            require(nonempty(finding.get(key)), "Incomplete finding")
    unresolved = any(x['status'] in ('fail', 'unverified') for x in record['checklist'].values())
    blocking = any(x['blocking'] for x in record['findings'])
    require(disposition != 'accepted' or not (unresolved or blocking), 'Unresolved acceptance evidence')
    require(disposition == 'accepted' or blocking, 'Negative review requires actionable blocking finding')
    return True

def test():
    from copy import deepcopy
    head, base = "a"*40, "b"*40
    record = dict(pr="Azesp/example#1", issue="Azesp/example#2", headSha=head,
                  baseSha=base, reviewer="agent-b", contributors=["agent-a"],
                  context="fixture", runId="unavailable", authorityEvidence="fixture",
                  disposition="accepted", ciEvidence=["fixture"], findings=[],
                  checklist={k: dict(status="pass", evidence="fixture") for k in CHECKS})
    assert validate(record, head, base, record['pr'])
    negative = deepcopy(record)
    negative["disposition"] = "changes-required"
    negative["checklist"]["tests"]["status"] = "fail"
    negative["findings"] = [dict(id="F1", severity="high", location="test", impact="missed bug", correction="add case", verification="rerun", blocking=True)]
    assert validate(negative, head, base, record["pr"])
    try:
        validate(negative, head, base, record["pr"], require_accepted=True)
    except ValueError:
        pass
    else:
        raise AssertionError("Negative review treated as acceptance")
    for change in (dict(reviewer=" Agent-A "), dict(headSha=base), dict(baseSha=head),
                   dict(checklist={}), dict(ciEvidence=[]), dict(disposition="blocked"), dict(pr="Azesp/other#1"),
                   dict(findings=[dict(blocking=True)])):
        try:
            validate(deepcopy(record) | change, head, base, record['pr'])
        except ValueError:
            continue
        raise AssertionError("Invalid evidence accepted")

if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        test()
    elif len(sys.argv) == 5:
        with open(sys.argv[1]) as stream:
            validate(json.load(stream), sys.argv[2], sys.argv[3], sys.argv[4])
        print("Structural preflight passed; independently verify evidence and authority.")
    else:
        raise SystemExit("Usage: validate-review-evidence.py FILE LIVE_HEAD LIVE_BASE PR or --test")
