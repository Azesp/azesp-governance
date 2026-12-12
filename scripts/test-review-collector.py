import runpy
from pathlib import Path
from copy import deepcopy
m = runpy.run_path(str(Path(__file__).with_name("collect-review-evidence.py")))
collect = m["collect"]
pr = dict(head=dict(sha="a"*40),base=dict(sha="b"*40),state="open",draft=False)
comment = dict(body=m["MARKER"]+'{"reviewer":"codex"}',user=dict(login="azasp"),created_at="x",updated_at="x",id=1)
def run(changed=False, edited=False, moved=False):
    c=deepcopy(comment)
    if edited: c["updated_at"]="y"
    latest=deepcopy(pr)
    if moved: latest["head"]["sha"]="c"*40
    responses=iter([pr,[c],[],[],{"check_runs":[]},[],[],{"check_runs":[]},[] if changed else [c],latest])
    collect.__globals__["get"]=lambda path: next(responses)
    return collect("1")
assert run()["complete"] is False
assert run(edited=True)["reviews"][0]["edited"] is True
for kwargs in (dict(changed=True),dict(moved=True)):
    try: run(**kwargs)
    except ValueError: pass
    else: raise AssertionError("Mutation accepted")
print("Collector fixtures passed")

provenance = m["collect_provenance"]
head = "a"*40
check = dict(id=34,app=dict(id=15368),details_url="https://github.com/Azesp/factory-sandbox/actions/runs/12/job/34")
snapshot = dict(headSha=head,observedChecks=dict(total_count=1,check_runs=[check]))
prefix = "/repos/Azesp/factory-sandbox"
def observe(s, changed=False):
    calls = {}
    def get(path):
        calls[path] = calls.get(path,0)+1
        if path == prefix+"/actions/runs/12":
            return dict(id=12,run_attempt=2 if changed and calls[path]>1 else 1)
        if path == prefix+"/actions/jobs/34":
            return dict(id=34,run_id=12)
        if path == prefix+"/commits/"+head+"/check-runs?per_page=100&filter=all":
            return deepcopy(s["observedChecks"])
        raise AssertionError("Unexpected API path")
    provenance.__globals__["get"] = get
    return provenance(s)
assert len(observe(snapshot)) == 1
for change in ("count","url","duplicate","mutation"):
    s=deepcopy(snapshot)
    if change=="count": s["observedChecks"]["total_count"]=2
    if change=="url": s["observedChecks"]["check_runs"][0]["details_url"]="https://example.com"
    if change=="duplicate":
        s["observedChecks"]["check_runs"].append(deepcopy(check))
        s["observedChecks"]["total_count"]=2
    try: observe(s,changed=change=="mutation")
    except ValueError: continue
    raise AssertionError("Invalid provenance collection accepted: "+change)
print("Live provenance collector fixtures passed")
