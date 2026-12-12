"""Pilot preflight only. Policy and attestation must originate outside PR control."""
import json
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).parent
def load(name, function):
    return runpy.run_path(str(ROOT / name))[function]

def preflight(snapshot, policy, attestation):
    if snapshot.get("pr", "").split("#")[0] != "Azesp/factory-sandbox":
        raise ValueError("Outside pilot scope")
    if policy.get("repository") != "Azesp/factory-sandbox":
        raise ValueError("Wrong policy scope")
    if snapshot.get("observedNativeReviews"):
        raise ValueError("Native review reconciliation not implemented")
    contributors = load("review-contributor-policy.py", "contributors_for")(snapshot, attestation)
    passed = load("review-ci-policy.py", "required_checks_pass")(
        snapshot["observedChecks"], snapshot["headSha"], policy["requiredChecks"])
    if not passed:
        raise ValueError("Required checks not accepted")
    candidate = dict(snapshot, contributors=contributors, requiredCiPassed=True, complete=True)
    validate = load("validate-review-evidence.py", "validate")
    return load("evaluate-review-gate.py", "evaluate")(candidate, validate)

def provenance_preflight(snapshot, policy, attestation, evidence):
    """Additional offline gate; does not replace the existing live preflight."""
    if not preflight(snapshot, policy, attestation):
        raise ValueError("Review not accepted")
    if not load("review-workflow-provenance.py", "verify_required_workflows")(
            evidence, policy["requiredWorkflows"], snapshot["headSha"]):
        raise ValueError("Required workflow provenance not accepted")
    return True

def live_provenance_preflight(number, policy, attestation):
    """Read-only candidate; trusted inputs must be supplied by protected execution."""
    collect = load("collect-review-evidence.py", "collect")
    snapshot = collect(number)
    evidence = load("collect-review-evidence.py", "collect_provenance")(snapshot)
    if collect(number) != snapshot:
        raise ValueError("Review snapshot changed during provenance collection")
    return provenance_preflight(snapshot, policy, attestation, evidence)

def protected_preflight(number, revision):
    """Candidate only; revision must be supplied by trusted protected execution."""
    collect = load("collect-review-evidence.py", "collect")
    snapshot = collect(number)
    get = load("collect-review-evidence.py", "get")
    policy, attestation = load("review-protected-inputs.py", "load_inputs")(get, revision, snapshot)
    load("review-workflow-provenance.py", "verify_callers")(get, snapshot, policy)
    evidence = load("collect-review-evidence.py", "collect_provenance")(snapshot)
    if collect(number) != snapshot:
        raise ValueError("Review snapshot changed")
    return complete_provenance_preflight(snapshot, policy, attestation, evidence)

def complete_provenance_preflight(snapshot, policy, attestation, evidence):
    """Strict protected path: every observed check must match exactly one policy job."""
    if snapshot["pr"].split("#")[0] != "Azesp/factory-sandbox" or policy["repository"] != "Azesp/factory-sandbox":
        raise ValueError("Outside pilot scope")
    if snapshot.get("observedNativeReviews"):
        raise ValueError("Native review reconciliation not implemented")
    checks = snapshot["observedChecks"]
    observed = checks["check_runs"]
    policies = policy["requiredWorkflows"]
    ids = [e["check"]["id"] for e in evidence]
    if not observed or checks["total_count"] != len(observed) or len(set(ids)) != len(ids):
        raise ValueError("Incomplete check inventory")
    if len(policies) != len(evidence) or sorted(ids) != sorted(x["id"] for x in observed):
        raise ValueError("Policy inventory mismatch")
    by_id = {x["id"]: x for x in observed}
    if any(e["check"] != by_id[e["check"]["id"]] for e in evidence):
        raise ValueError("Evidence differs from snapshot")
    if not load("review-workflow-provenance.py", "verify_required_workflows")(evidence, policies, snapshot["headSha"]):
        raise ValueError("Required workflow provenance not accepted")
    contributors = load("review-contributor-policy.py", "contributors_for")(snapshot, attestation)
    candidate = dict(snapshot, contributors=contributors, requiredCiPassed=True, complete=True)
    if not load("evaluate-review-gate.py", "evaluate")(candidate, load("validate-review-evidence.py", "validate")):
        raise ValueError("Review not accepted")
    return True

if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit("Usage: run-review-gate.py PR_NUMBER TRUSTED_POLICY TRUSTED_ATTESTATION")
    try:
        with open(sys.argv[2]) as f:
            policy = json.load(f)
        with open(sys.argv[3]) as f:
            attestation = json.load(f)
        snapshot = load("collect-review-evidence.py", "collect")(sys.argv[1])
        preflight(snapshot, policy, attestation)
    except Exception as exc:
        print("Pilot preflight rejected:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
    print("Pilot preflight accepted; not a merge authorization or published status.")
