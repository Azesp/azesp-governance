"""Offline provenance candidate. Inputs must be independently collected and trusted."""
import re

def trusted_references(run, policy):
    """Exact allowlist; never derive expected references from the observed run."""
    try:
        def normalize(entries):
            if not isinstance(entries, list):
                raise ValueError("Missing references")
            result = set()
            for entry in entries:
                path, sha = entry["path"], entry["sha"]
                if not re.fullmatch(r"[0-9a-f]{40}", sha):
                    raise ValueError("Unpinned revision")
                if not re.fullmatch(r"Azesp/[A-Za-z0-9_.-]+/\.github/workflows/[A-Za-z0-9_.-]+\.ya?ml@" + sha, path):
                    raise ValueError("Invalid reference")
                if (path, sha) in result:
                    raise ValueError("Duplicate reference")
                result.add((path, sha))
            return result
        return normalize(run["referenced_workflows"]) == normalize(policy["referencedWorkflows"])
    except (KeyError, TypeError, ValueError):
        return False

def verify(check, run, job, policy, head):
    try:
        return (
            policy["repository"] == "Azesp/factory-sandbox"
            and run["repository"]["full_name"] == policy["repository"]
            and run["head_repository"]["full_name"] == policy["repository"]
            and run["workflow_id"] == policy["workflowId"]
            and run["path"] == policy["path"]
            and run["event"] == policy["event"]
            and run["head_sha"] == head == check["head_sha"]
            and run["status"] == "completed" and run["conclusion"] == "success"
            and type(run["run_attempt"]) is int and run["run_attempt"] > 0
            and job["run_attempt"] == run["run_attempt"]
            and job["head_sha"] == head
            and job["run_id"] == run["id"]
            and job["id"] == check["id"]
            and job["name"] == check["name"] == policy["jobName"]
            and check["app"]["id"] == policy["appId"]
            and job["status"] == check["status"] == "completed"
            and job["conclusion"] == check["conclusion"] == "success"
            and check["details_url"] == job["html_url"]
            and job["html_url"] == f'https://github.com/{policy["repository"]}/actions/runs/{run["id"]}/job/{job["id"]}'
        )
    except (KeyError, TypeError):
        return False

def verify_required_workflows(evidence, policies, head):
    """Offline candidate: require exactly one verified job per trusted policy."""
    try:
        if not isinstance(policies, list) or not policies or not isinstance(evidence, list):
            return False
        seen = set()
        for policy in policies:
            key = (policy["workflowId"], policy["path"], policy["event"], policy["jobName"])
            if key in seen:
                return False
            seen.add(key)
            matches = [e for e in evidence if
                       e["run"]["workflow_id"] == policy["workflowId"]
                       and e["run"]["event"] == policy["event"]
                       and e["job"]["name"] == policy["jobName"]]
            if len(matches) != 1:
                return False
            e = matches[0]
            if not verify(e["check"], e["run"], e["job"], policy, head):
                return False
            if not trusted_references(e["run"], policy):
                return False
        return True
    except (KeyError, TypeError, ValueError):
        return False

def verify_callers(get, snapshot, policy):
    """Require independently pinned caller blobs at both exact PR revisions."""
    for item in policy["requiredWorkflows"]:
        path = item["path"]
        blob = item["callerBlob"]
        if not re.fullmatch(r"\.github/workflows/[A-Za-z0-9_.-]+\.ya?ml", path) or not re.fullmatch(r"[0-9a-f]{40}", blob):
            raise ValueError("Invalid caller policy")
        for key in ("headSha", "baseSha"):
            revision = snapshot[key]
            if not re.fullmatch(r"[0-9a-f]{40}", revision):
                raise ValueError("Invalid revision")
            data = get("/repos/Azesp/factory-sandbox/contents/" + path + "?ref=" + revision)
            if data["type"] != "file" or data["sha"] != blob:
                raise ValueError("Caller workflow changed")

if __name__ == "__main__":
    from copy import deepcopy
    repo = "Azesp/factory-sandbox"
    head = "a"*40
    url = f"https://github.com/{repo}/actions/runs/12/job/34"
    policy = dict(repository=repo, workflowId=56, path=".github/workflows/test.yml", event="pull_request", jobName="test", appId=15368)
    run = dict(repository=dict(full_name=repo), head_repository=dict(full_name=repo), workflow_id=56, path=policy["path"], event="pull_request", head_sha=head, status="completed", conclusion="success", run_attempt=1, id=12)
    job = dict(head_sha=head, id=34, run_id=12, run_attempt=1, name="test", status="completed", conclusion="success", html_url=url)
    check = dict(id=34, head_sha=head, name="test", app=dict(id=15368), status="completed", conclusion="success", details_url=url)
    assert verify(check, run, job, policy, head)
    for key, value in [("workflow_id", 57), ("path", "other"), ("head_sha", "b"*40), ("run_attempt", 2), ("event", "push"), ("conclusion", "failure")]:
        bad = deepcopy(run)
        bad[key] = value
        assert not verify(check, bad, job, policy, head)
    assert not verify(check, run, dict(job, id=35), policy, head)
    assert not verify(check, {}, job, policy, head)

    ref = dict(path="Azesp/devops/.github/workflows/test.yml@" + head, sha=head)
    assert trusted_references(dict(referenced_workflows=[ref]), dict(referencedWorkflows=[ref]))
    assert not trusted_references(dict(referenced_workflows=[ref]), dict(referencedWorkflows=[]))
    assert not trusted_references(dict(referenced_workflows=[ref,ref]), dict(referencedWorkflows=[ref]))
    assert not trusted_references({}, dict(referencedWorkflows=[]))
    assert not trusted_references(dict(referenced_workflows=[dict(ref, sha="main")]), dict(referencedWorkflows=[ref]))
    print("Offline workflow provenance and reference fixtures passed")

    run["referenced_workflows"] = [ref]
    policy["referencedWorkflows"] = [ref]
    evidence = dict(run=run, job=job, check=check)
    assert verify_required_workflows([evidence], [policy], head)
    assert not verify_required_workflows([evidence,evidence], [policy], head)
    assert not verify_required_workflows([evidence], [policy,policy], head)
    assert not verify_required_workflows([], [policy], head)
    assert not verify_required_workflows([evidence], [dict(policy, referencedWorkflows=[])], head)
    other = deepcopy(evidence)
    other["run"]["workflow_id"] = 57
    assert verify_required_workflows([evidence,other], [policy], head)
    print("Required workflow policy fixtures passed")

    push = deepcopy(evidence)
    push["run"]["event"] = "push"
    push["run"]["id"] = 13
    push["job"]["run_id"] = 13
    push["job"]["id"] = push["check"]["id"] = 35
    push["job"]["html_url"] = push["check"]["details_url"] = f"https://github.com/{repo}/actions/runs/13/job/35"
    assert verify_required_workflows([evidence,push], [policy], head)
    assert verify_required_workflows([evidence,push], [policy,dict(policy,event="push")], head)

    caller = dict(policy, callerBlob=head)
    snap = dict(headSha=head,baseSha="b"*40)
    verify_callers(lambda path: dict(type="file",sha=head), snap, dict(requiredWorkflows=[caller]))
    try: verify_callers(lambda path: dict(type="file",sha="c"*40), snap, dict(requiredWorkflows=[caller]))
    except ValueError: pass
    else: raise AssertionError("Changed caller accepted")
