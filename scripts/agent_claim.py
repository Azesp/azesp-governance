"""Opt-in GitHub claim acquisition. Not task authorization."""
import json
import re
import subprocess

def api(path, method="GET", payload=None):
    args = ["gh", "api", path, "--method", method]
    if payload is not None:
        args += ["--input", "-"]
    return json.loads(subprocess.check_output(args, input=json.dumps(payload) if payload is not None else None, text=True, timeout=30))

def acquire(repo, issue, sha, request=api):
    if not re.fullmatch(r"Azesp/[A-Za-z0-9_.-]+", repo) or type(issue) is not int or issue <= 0 or not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("Invalid claim identity")
    ref = f"refs/heads/claims/{issue}"
    # Caller must supply a verified claim-record commit and live authorization.
    # Never retry an ambiguous creation or adopt an existing ref.
    created = request(f"repos/{repo}/git/refs", "POST", {"ref": ref, "sha": sha})
    if created["ref"] != ref or created["object"]["sha"] != sha:
        raise ValueError("Claim response mismatch")
    verified = request(f"repos/{repo}/git/ref/heads/claims/{issue}")
    if verified["ref"] != ref or verified["object"]["sha"] != sha:
        raise ValueError("Claim readback mismatch")
    return verified

def release(repo, issue, sha, approved=False, run=subprocess.run):
    """Conditional deletion using Git's expected-old-value lease.
    Caller must independently verify acceptance or abandonment and authority.
    """
    if approved is not True:
        raise ValueError("Independent release authorization required")
    if not re.fullmatch(r"Azesp/[A-Za-z0-9_.-]+", repo) or type(issue) is not int or issue <= 0 or not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("Invalid claim identity")
    ref = f"refs/heads/claims/{issue}"
    run(["git", "push", "--porcelain", f"--force-with-lease={ref}:{sha}",
         f"https://github.com/{repo}.git", f":{ref}"], check=True, timeout=30)

def test_release():
    from unittest.mock import Mock
    run = Mock()
    try:
        release("Azesp/fixture", 1, "a"*40, run=run)
    except ValueError:
        pass
    else:
        raise AssertionError("Unauthorized release")
    run.assert_not_called()
    release("Azesp/fixture", 1, "a"*40, approved=True, run=run)
    assert "--force-with-lease=refs/heads/claims/1:" + "a"*40 in run.call_args.args[0]
    run.side_effect = subprocess.CalledProcessError(1, "git")
    try:
        release("Azesp/fixture", 1, "a"*40, approved=True, run=run)
    except subprocess.CalledProcessError:
        pass
    else:
        raise AssertionError("Rejected lease treated as success")

def test():
    test_release()

    from concurrent.futures import ThreadPoolExecutor
    from threading import Lock
    lock = Lock()
    refs = {}
    def fake(path, method="GET", payload=None):
        with lock:
            if method == "POST":
                if refs:
                    raise ValueError("Already claimed")
                refs.update(ref=payload["ref"], object={"sha": payload["sha"]})
            return dict(refs)
    def attempt(sha):
        try:
            acquire("Azesp/fixture", 1, sha, fake)
            return True
        except ValueError:
            return False
    with ThreadPoolExecutor(max_workers=2) as pool:
        assert sum(pool.map(attempt, ["a"*40, "b"*40])) == 1
    for response in ({"ref":"wrong","object":{"sha":"a"*40}}, {"ref":"refs/heads/claims/1","object":{"sha":"b"*40}}):
        try:
            acquire("Azesp/fixture", 1, "a"*40, lambda *args: response)
        except ValueError:
            continue
        raise AssertionError("Mismatched claim accepted")
    calls = []
    def timeout(*args):
        calls.append(args)
        raise TimeoutError()
    try:
        acquire("Azesp/fixture", 1, "a"*40, timeout)
    except TimeoutError:
        assert len(calls) == 1
    else:
        raise AssertionError("Ambiguous claim accepted")

if __name__ == "__main__":
    test()
