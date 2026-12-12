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

provenance = runpy.run_path(str(root/"run-review-gate.py"))["provenance_preflight"]
repo = "Azesp/factory-sandbox"
url = f"https://github.com/{repo}/actions/runs/12/job/34"
w = dict(repository=repo,workflowId=56,path=".github/workflows/test.yml",event="pull_request",jobName="fixture",appId=123,referencedWorkflows=[])
p["requiredWorkflows"] = [w]
run = dict(repository=dict(full_name=repo),head_repository=dict(full_name=repo),workflow_id=56,path=w["path"],event="pull_request",head_sha=h,status="completed",conclusion="success",run_attempt=1,id=12,referenced_workflows=[])
job = dict(head_sha=h,id=34,run_id=12,run_attempt=1,name="fixture",status="completed",conclusion="success",html_url=url)
check = dict(id=34,head_sha=h,name="fixture",app=dict(id=123),status="completed",conclusion="success",details_url=url)
e = [dict(run=run,job=job,check=check)]
assert provenance(s,p,a,e)
for bad in ([],e+e,[dict(e[0],job=dict(job,head_sha=b))]):
    try: provenance(s,p,a,bad)
    except ValueError: continue
    raise AssertionError("Invalid provenance accepted")
print("Additive provenance preflight fixtures passed")

complete = runpy.run_path(str(root/"run-review-gate.py"))["complete_provenance_preflight"]
s["observedChecks"] = dict(total_count=1,check_runs=[check])
assert complete(s,p,a,e)
def reject_complete(change):
    x,y,z,v = deepcopy((s,p,a,e))
    change(x,y,z,v)
    try: complete(x,y,z,v)
    except ValueError: return
    raise AssertionError("Invalid complete provenance accepted")
reject_complete(lambda x,y,z,v:v.clear())
reject_complete(lambda x,y,z,v:v.append(v[0]))
reject_complete(lambda x,y,z,v:x["observedChecks"].update(total_count=2))
reject_complete(lambda x,y,z,v:v[0]["check"].update(details_url="other"))
reject_complete(lambda x,y,z,v:y.update(requiredWorkflows=[]))
reject_complete(lambda x,y,z,v:x.update(reviews=[]))
reject_complete(lambda x,y,z,v:x["reviews"][0].update(edited=True))
reject_complete(lambda x,y,z,v:z.update(baseSha=h))
print("Complete provenance fixtures passed")
