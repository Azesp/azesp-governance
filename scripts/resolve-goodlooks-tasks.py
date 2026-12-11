#!/usr/bin/env python3
"""Fail-closed roadmap validation and deterministic scheduling."""
import argparse
import json
from pathlib import Path

def validate(graph):
    if graph.get("schemaVersion") != 1:
        raise ValueError("unsupported schema")
    tasks = graph["tasks"]
    by_id = {t["id"]: t for t in tasks}
    if len(by_id) != len(tasks):
        raise ValueError("duplicate task")
    for t in tasks:
        for k in ("repository", "title", "steps", "acceptance"):
            if not isinstance(t.get(k), str) or not t[k].strip():
                raise ValueError(f"{t['id']}: missing {k}")
        if t["state"] not in ("unverified", "ready", "active", "blocked", "accepted"):
            raise ValueError("invalid state")
        if len(set(t["dependsOn"])) != len(t["dependsOn"]) or any(d not in by_id for d in t["dependsOn"]):
            raise ValueError("invalid dependency")
        if t["state"] in ("ready", "active", "accepted"):
            if not t.get("issue") or not t.get("owner") or not t.get("approvalEvidence"):
                raise ValueError("missing assignment or approval evidence")
        if t["state"] == "accepted" and not t.get("evidence"):
            raise ValueError("missing acceptance evidence")
    done = set()
    while len(done) < len(tasks):
        ready = {t["id"] for t in tasks if t["id"] not in done and set(t["dependsOn"]) <= done}
        if not ready:
            raise ValueError("dependency cycle")
        done |= ready
    active = [t["repository"] for t in tasks if t["state"] == "active"]
    if len(active) != len(set(active)):
        raise ValueError("competing writers")
    accepted = {t["id"] for t in tasks if t["state"] == "accepted"}
    for t in tasks:
        if t["state"] in ("active", "accepted") and not set(t["dependsOn"]) <= accepted:
            raise ValueError("unaccepted prerequisite")
    return tasks

def select(graph, limit):
    tasks = validate(graph)
    if graph.get("status") != "approved":
        return []
    accepted = {t["id"] for t in tasks if t["state"] == "accepted"}
    busy = {t["repository"] for t in tasks if t["state"] == "active"}
    result = []
    for t in sorted(tasks, key=lambda x: x["id"]):
        if t["state"] == "ready" and set(t["dependsOn"]) <= accepted and t["repository"] not in busy:
            result.append(t["id"])
            busy.add(t["repository"])
            if len(result) == limit:
                break
    return result

def self_test():
    import copy
    def task(i, repo, deps=(), state="ready"):
        return dict(id=i, repository=repo, dependsOn=list(deps), title=i, steps="test", acceptance="test", state=state, issue="fixture", owner="fixture", approvalEvidence="fixture", evidence=["fixture"])
    g = dict(schemaVersion=1, status="approved", tasks=[task("A","a"),task("B","b"),task("C","a"),task("D","d",["A"])])
    assert select(g,1)==["A"]
    assert select(g,4)==["A","B"]
    g["tasks"][0]["state"]="accepted"
    assert select(g,4)==["B","C","D"]
    g["status"]="proposal"
    assert select(g,4)==[]
    for mutation in ("cycle","missing","duplicate","writers","approval"):
        x=copy.deepcopy(g)
        if mutation=="cycle": x["tasks"][0]["dependsOn"]=["D"]
        if mutation=="missing": x["tasks"][0]["dependsOn"]=["X"]
        if mutation=="duplicate": x["tasks"].append(x["tasks"][0])
        if mutation=="writers": x["tasks"][0]["state"]=x["tasks"][2]["state"]="active"
        if mutation=="approval": x["tasks"][1]["approvalEvidence"]=None
        try: validate(x)
        except ValueError: pass
        else: raise AssertionError(mutation)

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--graph",type=Path,default=Path(__file__).resolve().parents[1]/"planning/goodlooks-execution-dag.json")
    p.add_argument("--agents",type=int,default=1)
    p.add_argument("--test",action="store_true")
    a=p.parse_args()
    if a.agents<1: p.error("agents must be positive")
    if a.test: self_test()
    g=json.loads(a.graph.read_text())
    validate(g)
    print(json.dumps({"eligible":select(g,a.agents),"note":"Planning candidates only; verify live issue, approval, CI and ownership before writes."}))
