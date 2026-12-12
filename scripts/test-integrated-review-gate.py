import runpy
from pathlib import Path
from copy import deepcopy
root = Path(__file__).parent
preflight = runpy.run_path(str(root/"run-review-gate.py"))["preflight"]
checks = runpy.run_path(str(root/"validate-review-evidence.py"))["CHECKS"]
h,b = "a"*40,"b"*40
pr = "Azesp/factory-sandbox#1"
record = dict(pr=pr,issue="Azesp/factory-sandbox#2",headSha=h,baseSha=b,
 reviewer="codex",contributors=["chatgpt"],context="fixture",runId="fixture",
 authorityEvidence="fixture",disposition="accepted",ciEvidence=["fixture"],findings=[],
 checklist={k:dict(status="pass",evidence="fixture") for k in checks})
s = dict(pr=pr,headSha=h,baseSha=b,open=True,draft=False,complete=False,
 observedNativeReviews=[],observedCommits=[dict(sha=h)],
 observedChecks=dict(total_count=1,check_runs=[dict(name="fixture",app=dict(id=123),
 head_sha=h,status="completed",conclusion="success")]),
 reviews=[dict(login="azasp",edited=False,record=record)])
p = dict(repository="Azesp/factory-sandbox",requiredChecks=[dict(name="fixture",appId=123)])
a = dict(pr=pr,headSha=h,baseSha=b,attestedBy="azasp",contributors=["chatgpt"],commitShas=[h])
assert preflight(s,p,a)
def reject(change):
    x,y,z=deepcopy((s,p,a))
    change(x,y,z)
    try: preflight(x,y,z)
    except (ValueError,KeyError,TypeError,AttributeError): return
    raise AssertionError("Invalid preflight accepted")
reject(lambda x,y,z:x.update(reviews=[]))
reject(lambda x,y,z:x.update(observedNativeReviews=[{}]))
reject(lambda x,y,z:x["reviews"][0]["record"].update(reviewer="chatgpt"))
reject(lambda x,y,z:x["reviews"][0].update(edited=True))
reject(lambda x,y,z:x["observedChecks"]["check_runs"][0].update(conclusion="failure"))
reject(lambda x,y,z:y.update(requiredChecks=[]))
reject(lambda x,y,z:z.update(commitShas=[]))
reject(lambda x,y,z:z.update(baseSha=h))
reject(lambda x,y,z:x.update(pr="Azesp/other#1"))
print("Integrated preflight fixtures passed")
