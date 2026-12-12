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
