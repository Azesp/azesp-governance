import json
import sys
from pathlib import Path

ACTIVE = {"in-progress", "pr-raised", "review-ready"}
STATES = ACTIVE | {"pending", "accepted", "blocked"}

def select(tasks):
    by_id = {t["id"]: t for t in tasks}
    if not tasks or len(by_id) != len(tasks):
        raise ValueError("Empty registry or duplicate task")
    def visit(key, stack):
        if key in stack or key not in by_id:
            raise ValueError("Invalid dependency graph")
        for dep in by_id[key]["dependsOn"]:
            visit(dep, stack | {key})
    for key in by_id:
        visit(key, set())
    occupied = set()
    for t in tasks:
        state = t["state"]
        if state not in STATES:
            raise ValueError("Invalid state")
        if state in ACTIVE:
            if not t.get("assignedAgent") or t["repository"] in occupied:
                raise ValueError("Missing assignment or competing active task")
            occupied.add(t["repository"])
        if state in {"pr-raised", "review-ready", "accepted"}:
            if not isinstance(t.get("pr"), int) or t["pr"] <= 0 or not t.get("headSha"):
                raise ValueError("PR and head required")
        if state in {"review-ready", "accepted"} and not t.get("ciRun"):
            raise ValueError("CI evidence required")
        if state == "accepted" and not t.get("acceptanceEvidence"):
            raise ValueError("Acceptance evidence required")
        if state == "blocked" and not t.get("blocker"):
            raise ValueError("Blocker required")
        if state in ACTIVE | {"accepted"} and any(by_id[d]["state"] != "accepted" for d in t["dependsOn"]):
            raise ValueError("Active task has unaccepted prerequisite")
    selected = []
    used = set(occupied)
    for t in sorted(tasks, key=lambda t: (t["priority"], t["id"])):
        if t["state"] == "pending" and t["repository"] not in used and all(by_id[d]["state"] == "accepted" for d in t["dependsOn"]):
            selected.append(t)
            used.add(t["repository"])
    return selected

def test():
    def task(key, repo, priority, deps=(), **fields):
        return dict(id=key, repository=repo, priority=priority, dependsOn=list(deps), state="pending") | fields
    a = task("a", "Azesp/devops", 1)
    b = task("b", "Azesp/azesp-governance", 2)
    c = task("c", "Azesp/factory-sandbox", 3, ["a"])
    d = task("d", "Azesp/devops", 4)
    assert [t["id"] for t in select([d,c,b,a])] == ["a","b"]
    active = a | dict(state="pr-raised", assignedAgent="Codex", pr=1, headSha="fixture")
    assert [t["id"] for t in select([active,b,c,d])] == ["b"]
    ready = active | dict(state="review-ready", ciRun="fixture")
    assert [t["id"] for t in select([ready,b,c,d])] == ["b"]
    accepted = ready | dict(state="accepted", acceptanceEvidence=["fixture"])
    assert [t["id"] for t in select([accepted,b,c,d])] == ["b","c","d"]
    for invalid in [[], [a,a], [a | dict(dependsOn=["missing"])], [a | dict(dependsOn=["a"])], [a | dict(state="accepted")], [a | dict(state="blocked")], [a | dict(state="review-ready")], [active,d | dict(state="in-progress",assignedAgent="other")], [a,c | dict(state="in-progress",assignedAgent="Codex")]]:
        try:
            select(invalid)
        except ValueError:
            continue
        raise AssertionError("Invalid registry accepted")

def preparation_reviews(registry, mapping):
    """Expose read-only follow-up separately. Never synthesize a dispatch task."""
    mapped = {row["id"]: row for row in mapping["tasks"]}
    seen = set()
    reviews = []
    for item in registry.get("readOnlyPreparation", []):
        if set(item) != {"id", "governanceIssue", "remaining"}:
            raise ValueError("Preparation cannot carry assignments or task state")
        key = item["id"]
        row = mapped.get(key)
        if key in seen or not row or row["mappingState"] != "mapped" or not row["issue"]:
            raise ValueError("Preparation requires a unique mapped roadmap task")
        number = item["governanceIssue"]
        if type(number) is not int or number <= 0 or not item["remaining"].strip():
            raise ValueError("Missing preparation issue or follow-up")
        seen.add(key)
        reviews.append({"id": key, "issue": f"Azesp/azesp-governance#{number}",
                        "localIssue": row["issue"], "remaining": item["remaining"]})
    return reviews


def test_preparation():
    row = dict(id="R10", mappingState="mapped", issue="Azesp/testops#11")
    item = dict(id="R10", governanceIssue=60, remaining="Inspect reporting evidence")
    mapping = {"tasks": [row]}
    registry = {"tasks": [dict(id="held", repository="Azesp/templates", priority=1,
                               state="blocked", dependsOn=[], blocker="Review required")],
                "readOnlyPreparation": [item]}
    assert preparation_reviews({"tasks": []}, mapping) == []
    assert preparation_reviews(registry, mapping) == [
        dict(id="R10", issue="Azesp/azesp-governance#60",
             localIssue="Azesp/testops#11", remaining=item["remaining"])]
    assert select(registry["tasks"]) == []
    for invalid in ([item, item], [item | dict(id="unknown")], [item | dict(remaining=" ")],
                    [item | dict(assignedAgent="Codex")], [item | dict(state="accepted")],
                    [item | dict(governanceIssue=0)]):
        try:
            preparation_reviews({"readOnlyPreparation": invalid}, mapping)
        except ValueError:
            continue
        raise AssertionError("Invalid preparation review accepted")
    try:
        preparation_reviews(registry, {"tasks": [row | dict(mappingState="deferred", issue=None)]})
    except ValueError:
        return
    raise AssertionError("Deferred repository accepted for preparation")


if __name__ == "__main__":
    planning = Path(__file__).resolve().parents[1] / "planning"
    data = json.loads((planning / "active-resume-tasks.json").read_text())
    mapping = json.loads((planning / "roadmap-issue-map.json").read_text())
    reviews = preparation_reviews(data, mapping)
    tasks = data["tasks"]
    candidates = select(tasks)
    if sys.argv[1:] == ["--test"]:
        test()
        test_preparation()
    else:
        print(json.dumps({
            "authorization": "candidate only; verify live issue, access, ownership, approvals and existing PRs before writes",
            "existingWork": [t for t in tasks if t["state"] in {"in-progress", "pr-raised"}],
            "awaitingReview": [t for t in tasks if t["state"] == "review-ready"],
            "candidates": candidates,
            "readOnlyPreparation": reviews,
        }, indent=2))
