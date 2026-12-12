import runpy
from copy import deepcopy
from pathlib import Path

root = Path(__file__).parent
evaluate = runpy.run_path(str(root / "evaluate-review-gate.py"))["evaluate"]
module = runpy.run_path(str(root / "validate-review-evidence.py"))
validate = module["validate"]
head, base = "a"*40, "b"*40
record = dict(pr="Azesp/factory-sandbox#1", issue="Azesp/factory-sandbox#2",
              headSha=head, baseSha=base, reviewer="codex", contributors=["chatgpt"],
              context="fixture", runId="fixture", authorityEvidence="fixture",
              disposition="accepted", ciEvidence=["fixture"], findings=[],
              checklist={k: dict(status="pass", evidence="fixture") for k in module["CHECKS"]})
snapshot = dict(complete=True, open=True, draft=False, requiredCiPassed=True,
                contributors=["chatgpt"], reviews=[dict(login="azasp", edited=False, record=record)],
                headSha=head, baseSha=base, pr=record["pr"])
assert evaluate(snapshot, validate)
def reject(change):
    candidate = deepcopy(snapshot)
    change(candidate)
    try:
        evaluate(candidate, validate)
    except (ValueError, KeyError, TypeError, AttributeError):
        return
    raise AssertionError("Invalid snapshot accepted")
for key, value in [("complete",False),("open",False),("draft",True),
                   ("requiredCiPassed",False),("contributors",["kiro"]),
                   ("reviews",[]),("headSha",base),("baseSha",head),
                   ("pr","Azesp/other#1")]:
    reject(lambda s: s.update({key:value}))
reject(lambda s: s["reviews"].append(deepcopy(s["reviews"][0])))
reject(lambda s: s["reviews"][0].update(login="unknown"))
reject(lambda s: s["reviews"][0].update(edited=True))
reject(lambda s: s["reviews"][0]["record"].update(reviewer="chatgpt"))
reject(lambda s: s["reviews"][0]["record"].update(disposition="blocked"))
reject(lambda s: s["reviews"][0]["record"].update(checklist={}))
print("Offline gate regression fixtures passed")
