"""Validate planning coverage without granting implementation authority."""
import copy
import json
import re
import sys
from pathlib import Path

def validate(dag, mapping):
    tasks = dag["tasks"]
    rows = mapping["tasks"]
    expected = {t["id"]: t for t in tasks}
    actual = {t["id"]: t for t in rows}
    if not expected or len(expected) != len(tasks) or len(actual) != len(rows) or expected.keys() != actual.keys():
        raise ValueError("Missing, duplicate or unknown roadmap task")
    if mapping["authorization"] != "planning only":
        raise ValueError("Mapping cannot authorize implementation")
    for key, row in actual.items():
        target = expected[key]["repository"]
        repo = "Azesp/" + ("azesp-governance" if target == "governance" else target)
        if row["repository"] != repo or row["priority"] not in {"p0","p1","p2","p3"}:
            raise ValueError("Invalid owning repository or priority")
        issue = row["issue"]
        if row["mappingState"] == "mapped":
            if not isinstance(issue, str) or not re.fullmatch(re.escape(repo) + r"#[1-9][0-9]*", issue):
                raise ValueError("Mapped issue must belong to owning repository")
        elif row["mappingState"] != "deferred-until-provisioning-verified" or issue is not None:
            raise ValueError("Invalid deferred mapping")
    return {"mapped": sum(r["issue"] is not None for r in rows), "deferred": sum(r["issue"] is None for r in rows)}

def test(dag, mapping):
    validate(dag, mapping)
    for mutate in [
        lambda m: m["tasks"].pop(),
        lambda m: m["tasks"].append(copy.deepcopy(m["tasks"][0])),
        lambda m: m["tasks"][0].update(repository="other/repo"),
        lambda m: m["tasks"][0].update(issue="Azesp/devops#1"),
        lambda m: m["tasks"][0].update(priority="urgent"),
        lambda m: m["tasks"][0].update(mappingState="deferred-until-provisioning-verified"),
        lambda m: m.update(authorization="approved"),
    ]:
        bad = copy.deepcopy(mapping)
        mutate(bad)
        try:
            validate(dag, bad)
        except ValueError:
            continue
        raise AssertionError("Invalid mapping accepted")

if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1] / "planning"
    dag = json.loads((root / "goodlooks-execution-dag.json").read_text())
    mapping = json.loads((root / "roadmap-issue-map.json").read_text())
    if sys.argv[1:] == ["--test"]:
        test(dag, mapping)
    print(json.dumps(validate(dag, mapping)))
