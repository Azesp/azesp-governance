import json
import sys
from pathlib import Path

def reconcile(approved, visible):
    expected = {e if isinstance(e, str) else e["name"]: "private" if isinstance(e, str) else e["visibility"] for e in approved}
    seen = {}
    for repo in visible:
        name = repo["name"]
        if repo["full_name"].lower() != ("Azesp/" + name).lower() or name in seen:
            raise ValueError("Unexpected or duplicate repository identity")
        seen[name] = repo
    rows = []
    for name in sorted(expected.keys() | seen.keys()):
        repo = seen.get(name)
        if repo is None:
            state = "not-visible"
        elif repo.get("archived") or repo.get("disabled"):
            state = "inactive"
        elif name not in expected:
            state = "unregistered"
        elif repo.get("visibility") != expected[name]:
            state = "visibility-mismatch"
        else:
            state = "registered"
        rows.append({"repository": "Azesp/" + name, "state": state,
                     "codex_access": "unverified", "implementation_authorized": False})
    return rows

def test():
    def item(name, visibility="public", archived=False):
        return dict(name=name, full_name="Azesp/"+name, visibility=visibility, archived=archived)
    approved = [{"name": n, "visibility": "public"} for n in ["ok", "missing", "old", "wrong"]]
    rows = reconcile(approved, [item("ok"), item("new"), item("old", archived=True), item("wrong", "private")])
    assert {r["repository"].split("/")[1]: r["state"] for r in rows} == {"ok":"registered","missing":"not-visible","old":"inactive","wrong":"visibility-mismatch","new":"unregistered"}
    assert all(not r["implementation_authorized"] for r in rows)
    for bad in [[item("ok"),item("ok")], [dict(item("ok"),full_name="other/ok")]]:
        try:
            reconcile(approved,bad)
        except ValueError:
            continue
        raise AssertionError("Invalid inventory accepted")

if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        test()
    else:
        approved, visible = (json.loads(Path(p).read_text()) for p in sys.argv[1:])
        print(json.dumps(reconcile(approved, visible), indent=2))
