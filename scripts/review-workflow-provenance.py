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
