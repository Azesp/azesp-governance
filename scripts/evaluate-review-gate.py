"""Offline gate core. Inputs must be collected by a trusted live GitHub adapter.
Never use PR-supplied snapshots or execute PR-controlled code in a privileged job.
"""
import json
import runpy
import sys
from pathlib import Path

def evaluate(snapshot, validate):
    def require(ok, reason):
        if not ok:
            raise ValueError(reason)
    require(snapshot["complete"] is True, "Incomplete live snapshot")
    require(snapshot["open"] is True and snapshot["draft"] is False, "PR not ready")
    require(snapshot["requiredCiPassed"] is True, "Required CI not passed")
    contributors = snapshot["contributors"]
    require(isinstance(contributors, list) and contributors, "Missing contributor attribution")
    records = snapshot["reviews"]
    require(isinstance(records, list) and len(records) == 1, "Missing or conflicting review")
    review = records[0]
    require(review["login"] == "azasp", "Unauthorized review principal")
    require(review["edited"] is False, "Edited review requires fresh submission")
    record = review["record"]
    require({x.strip().casefold() for x in contributors} ==
            {x.strip().casefold() for x in record["contributors"]}, "Contributor mismatch")
    validate(record, snapshot["headSha"], snapshot["baseSha"], snapshot["pr"],
             require_accepted=True)
    return True

if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            raise ValueError("Expected trusted snapshot file")
        validator = runpy.run_path(str(Path(__file__).with_name("validate-review-evidence.py")))["validate"]
        with open(sys.argv[1]) as stream:
            evaluate(json.load(stream), validator)
    except Exception as exc:
        print("Review gate rejected:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
    print("Offline evidence accepted; live enforcement not established.")
