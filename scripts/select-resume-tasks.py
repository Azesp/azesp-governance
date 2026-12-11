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

if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        test()
    else:
        data = json.loads(Path(__file__).resolve().parents[1].joinpath("planning/active-resume-tasks.json").read_text())
        tasks = data["tasks"]
        print(json.dumps({"authorization": "candidate only; verify live issue, access, ownership, approvals and existing PRs before writes", "existingWork": [t for t in tasks if t["state"] in {"in-progress","pr-raised"}], "awaitingReview": [t for t in tasks if t["state"] == "review-ready"], "candidates": select(tasks)}, indent=2))
