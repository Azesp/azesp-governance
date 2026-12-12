"""Evaluate explicitly trusted required check policy; never infer policy from PR data."""
def required_checks_pass(checks, head, policy):
    if not isinstance(policy, list) or not policy:
        return False
    if not isinstance(checks, dict) or not isinstance(checks.get("check_runs"), list):
        return False
    runs = checks["check_runs"]
    if checks.get("total_count") != len(runs):
        return False
    seen = set()
    for item in policy:
        name, app_id = item["name"], item["appId"]
        if not isinstance(name, str) or not name.strip() or type(app_id) is not int or app_id <= 0:
            return False
        key = (name, app_id)
        if key in seen:
            return False
        seen.add(key)
        matches = [r for r in runs if r.get("name") == name and
                   (r.get("app") or {}).get("id") == app_id]
        if len(matches) != 1:
            return False
        run = matches[0]
        if (run.get("head_sha"), run.get("status"), run.get("conclusion")) != (head, "completed", "success"):
            return False
    return True

if __name__ == "__main__":
    from copy import deepcopy
    head = "a"*40
    policy = [dict(name="fixture", appId=123)]
    run = dict(name="fixture", app=dict(id=123), head_sha=head, status="completed", conclusion="success")
    checks = dict(total_count=1, check_runs=[run])
    assert required_checks_pass(checks, head, policy)
    assert not required_checks_pass(checks, head, [])
    for change in (dict(head_sha="b"*40), dict(app=dict(id=456)), dict(conclusion="failure"),
                   dict(status="in_progress"), dict(conclusion="skipped")):
        bad = deepcopy(checks)
        bad["check_runs"][0].update(change)
        assert not required_checks_pass(bad, head, policy)
    assert not required_checks_pass(dict(total_count=2, check_runs=[run]), head, policy)
    assert not required_checks_pass(dict(total_count=2, check_runs=[run,run]), head, policy)
    print("Required check policy fixtures passed")
