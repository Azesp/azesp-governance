import json
from pathlib import Path

def select(tasks):
    by_id = {t["id"]: t for t in tasks}
    if len(by_id) != len(tasks):
        raise ValueError("Duplicate task")
    def visit(key, stack):
        if key in stack or key not in by_id:
            raise ValueError("Invalid dependency graph")
        for dep in by_id[key]["dependsOn"]:
            visit(dep, stack | {key})
    for key in by_id:
        visit(key, set())
    for t in tasks:
        if t["state"] not in ("pending", "accepted", "blocked"):
            raise ValueError("Invalid state")
        if t["state"] == "accepted" and not t.get("acceptanceEvidence"):
            raise ValueError("Acceptance evidence required")
    selected = []
    used = set()
    for t in sorted(tasks, key=lambda t: (t["priority"], t["id"])):
        if t["state"] == "pending" and t["repository"] not in used and all(by_id[d]["state"] == "accepted" for d in t["dependsOn"]):
            selected.append(t)
            used.add(t["repository"])
    return selected

if __name__ == "__main__":
    data = json.loads(Path(__file__).resolve().parents[1].joinpath("planning/active-resume-tasks.json").read_text())
    print(json.dumps({"authorization": "candidate only; verify live issue, access, ownership, approvals and existing PRs before writes", "candidates": select(data["tasks"])}, indent=2))
