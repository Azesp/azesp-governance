import hashlib
import json
import subprocess
import sys
import re
from pathlib import Path

ACTIVE = {"in-progress", "pr-raised", "review-ready"}
STATES = ACTIVE | {"pending", "accepted", "blocked"}

def select(tasks):
    by_id = {t["id"]: t for t in tasks}
    if not tasks or len(by_id) != len(tasks):
        raise ValueError("Empty registry or duplicate task")
    def visit(key, stack):
        if key in stack or key not in by_id:
            raise ValueError("Invalid dependency graph")
        for dep in by_id[key]["dependsOn"]:
            visit(dep, stack | {key})
    for key in by_id:
        visit(key, set())
    occupied = set()
    for t in tasks:
        state = t["state"]
        if state not in STATES:
            raise ValueError("Invalid state")
        if state in ACTIVE:
            if not t.get("assignedAgent") or t["repository"] in occupied:
                raise ValueError("Missing assignment or competing active task")
            occupied.add(t["repository"])
        if state in {"pr-raised", "review-ready", "accepted"}:
            if not isinstance(t.get("pr"), int) or t["pr"] <= 0 or not t.get("headSha"):
                raise ValueError("PR and head required")
        if state in {"review-ready", "accepted"} and not t.get("ciRun"):
            raise ValueError("CI evidence required")
        if state == "accepted" and not t.get("acceptanceEvidence"):
            raise ValueError("Acceptance evidence required")
        if state == "blocked" and not t.get("blocker"):
            raise ValueError("Blocker required")
        if state in ACTIVE | {"accepted"} and any(by_id[d]["state"] != "accepted" for d in t["dependsOn"]):
            raise ValueError("Active task has unaccepted prerequisite")
    selected = []
    used = set(occupied)
    for t in sorted(tasks, key=lambda t: (t["priority"], t["id"])):
        if t["state"] == "pending" and t["repository"] not in used and all(by_id[d]["state"] == "accepted" for d in t["dependsOn"]):
            selected.append(t)
            used.add(t["repository"])
    return selected

def test():
    def task(key, repo, priority, deps=(), **fields):
        return dict(id=key, repository=repo, priority=priority, dependsOn=list(deps), state="pending") | fields
    a = task("a", "Azesp/devops", 1)
    b = task("b", "Azesp/azesp-governance", 2)
    c = task("c", "Azesp/factory-sandbox", 3, ["a"])
    d = task("d", "Azesp/devops", 4)
    assert [t["id"] for t in select([d,c,b,a])] == ["a","b"]
    active = a | dict(state="pr-raised", assignedAgent="Codex", pr=1, headSha="fixture")
    assert [t["id"] for t in select([active,b,c,d])] == ["b"]
    ready = active | dict(state="review-ready", ciRun="fixture")
    assert [t["id"] for t in select([ready,b,c,d])] == ["b"]
    accepted = ready | dict(state="accepted", acceptanceEvidence=["fixture"])
    assert [t["id"] for t in select([accepted,b,c,d])] == ["b","c","d"]
    for invalid in [[], [a,a], [a | dict(dependsOn=["missing"])], [a | dict(dependsOn=["a"])], [a | dict(state="accepted")], [a | dict(state="blocked")], [a | dict(state="review-ready")], [active,d | dict(state="in-progress",assignedAgent="other")], [a,c | dict(state="in-progress",assignedAgent="Codex")]]:
        try:
            select(invalid)
        except ValueError:
            continue
        raise AssertionError("Invalid registry accepted")

def preparation_reviews(registry, mapping):
    """Expose read-only follow-up separately. Never synthesize a dispatch task."""
    mapped = {row["id"]: row for row in mapping["tasks"]}
    seen = set()
    reviews = []
    for item in registry.get("readOnlyPreparation", []):
        if set(item) != {"id", "governanceIssue", "remaining"}:
            raise ValueError("Preparation cannot carry assignments or task state")
        key = item["id"]
        row = mapped.get(key)
        if key in seen or not row or row["mappingState"] != "mapped" or not row["issue"]:
            raise ValueError("Preparation requires a unique mapped roadmap task")
        number = item["governanceIssue"]
        if type(number) is not int or number <= 0 or not item["remaining"].strip():
            raise ValueError("Missing preparation issue or follow-up")
        seen.add(key)
        reviews.append({"id": key, "issue": f"Azesp/azesp-governance#{number}",
                        "localIssue": row["issue"], "remaining": item["remaining"]})
    return reviews


def roadmap_dispatch(dag, mapping, snapshot):
    """Full roadmap inventory; never infer acceptance from issue closure."""
    rows = {row["id"]: row for row in mapping["tasks"]}
    accepted = {t["id"] for t in dag["tasks"]
                if t["state"] == "accepted" and t.get("evidence")}
    result = []
    for task in dag["tasks"]:
        row = rows[task["id"]]
        issue = row.get("issue")
        missing = [dep for dep in task["dependsOn"] if dep not in accepted]
        reasons = []
        if row["mappingState"] != "mapped" or not issue:
            reasons.append("Repository or issue not provisioned")
        elif snapshot["issues"][issue]["state"] != "open":
            reasons.append("Issue not open")
        if missing:
            reasons.append("Unaccepted prerequisites: " + ", ".join(missing))
        if task["state"] != "pending":
            reasons.append("No verified pending implementation state")
        if task.get("approvalRequired"):
            reasons.append("Verify explicit implementation approval")
        result.append(dict(id=task["id"], issue=issue, reasons=reasons,
                           readiness="needs-review" if reasons else "candidate",
                           writeAuthorized=False))
    return result

def test_roadmap_dispatch():
    dag = {"tasks":[dict(id="a", state="unverified", dependsOn=[], approvalRequired=True),
                    dict(id="b", state="pending", dependsOn=["a"])]}
    mapping = {"tasks":[dict(id="a", mappingState="mapped", issue="Azesp/x#1"),
                        dict(id="b", mappingState="mapped", issue="Azesp/x#2")]}
    snapshot = {"issues":{"Azesp/x#1":{"state":"closed"}, "Azesp/x#2":{"state":"open"}}}
    rows = roadmap_dispatch(dag, mapping, snapshot)
    assert all(row["readiness"] == "needs-review" and not row["writeAuthorized"] for row in rows)
    dag["tasks"][0].update(state="accepted", evidence=["fixture"])
    assert roadmap_dispatch(dag, mapping, snapshot)[1]["readiness"] == "candidate"


def test_continuation():
    """Reconcile a fresh snapshot after each simulated PR, never authorize writes."""
    repos = ["Azesp/devops", "Azesp/testops", "Azesp/forge"]
    tasks = [dict(id=str(i), repository=r, issue=r+"#11", priority=i,
                  dependsOn=[], state="pending") for i, r in enumerate(repos)]
    snapshot = dict(repositories={r: dict(branches={}, archived=False, disabled=False) for r in repos},
                    issues={t["issue"]: dict(state="open", assignees=[]) for t in tasks},
                    pullRequests={})
    for i, task in enumerate(tasks):
        available, conflicts = reconcile(select(tasks), snapshot)
        assert [t["id"] for t in available] == [str(j) for j in range(i, 3)]
        assert len(conflicts) == i
        repo = task["repository"]
        snapshot["pullRequests"][repo+"#12"] = dict(deferred=False, relatedIssues=[task["issue"]])
        snapshot["repositories"][repo]["branches"]["codex/11-fixture"] = "fixture"
    assert not reconcile(select(tasks), snapshot)[0]
    # A closed PR alone cannot accept a prerequisite or remove a branch claim.
    snapshot["pullRequests"].pop(repos[0]+"#12")
    assert not reconcile(select(tasks), snapshot)[0]
    snapshot["repositories"][repos[0]]["branches"].clear()
    snapshot["issues"][tasks[0]["issue"]]["state"] = "closed"
    assert not reconcile(select(tasks), snapshot)[0]
    dependent = dict(tasks[1], dependsOn=["0"])
    assert dependent not in select([tasks[0], dependent, tasks[2]])

def test_checked_in_roadmap():
    planning = Path(__file__).resolve().parents[1] / "planning"
    dag = json.loads((planning / "goodlooks-execution-dag.json").read_text())
    mapping = json.loads((planning / "roadmap-issue-map.json").read_text())
    assert len({t["id"] for t in dag["tasks"]}) == len(dag["tasks"])
    assert {t["id"] for t in dag["tasks"]} == {t["id"] for t in mapping["tasks"]}
    snapshot = dict(issues={t["issue"]: dict(state="open") for t in mapping["tasks"] if t["issue"]})
    rows = roadmap_dispatch(dag, mapping, snapshot)
    assert len(rows) == len(dag["tasks"])
    assert all(not row["writeAuthorized"] for row in rows)
    for row in rows:
        if not row["issue"]:
            assert row["readiness"] == "needs-review"

def review_candidates(snapshot):
    """Inventory only: actual independence and authority require reconciliation."""
    result = []
    for key, pr in sorted(snapshot["pullRequests"].items()):
        repo = snapshot["repositories"][key.split("#")[0]]
        if pr.get("disposable") or pr["deferred"] or repo["archived"] or repo["disabled"]:
            continue
        result.append(dict(pr=key, headSha=pr["headSha"], branch=pr["branch"],
                           headRepository=pr["headRepository"],
                           readiness="verify-review-authority",
                           writeAuthorized=False, mergeAuthorized=False))
    return result


def test_review_candidates():
    repo = "Azesp/example"
    pr = dict(headSha="a"*40, branch="agent/1-example", headRepository=repo, deferred=False)
    snapshot = dict(repositories={repo: dict(archived=False, disabled=False)},
                    pullRequests={repo+"#1": pr, repo+"#2": dict(pr, deferred=True)})
    rows = review_candidates(snapshot)
    assert len(rows) == 1 and rows[0]["pr"] == repo+"#1"
    assert not rows[0]["writeAuthorized"] and not rows[0]["mergeAuthorized"]
    snapshot["pullRequests"][repo+"#1"]["disposable"] = True
    assert review_candidates(snapshot) == []
    snapshot["pullRequests"][repo+"#1"]["disposable"] = False
    snapshot["repositories"][repo]["archived"] = True
    assert review_candidates(snapshot) == []


def analysis_candidates(reviews, snapshot):
    """Read-only discovery, not a claim or permission to edit."""
    return [dict(item, readiness="analysis-ready", writeAuthorized=False)
            for item in reviews
            if snapshot["issues"][item["localIssue"]]["state"] == "open"
            and not snapshot["repositories"][item["localIssue"].split("#")[0]]["archived"]
            and not snapshot["repositories"][item["localIssue"].split("#")[0]]["disabled"]]


def test_analysis_candidates():
    item = dict(localIssue="Azesp/testops#11")
    snapshot = dict(issues={item["localIssue"]: dict(state="open")},
                    repositories={"Azesp/testops": dict(archived=False, disabled=False)})
    assert analysis_candidates([item], snapshot) == [dict(item, readiness="analysis-ready", writeAuthorized=False)]
    snapshot["issues"][item["localIssue"]]["state"] = "closed"
    assert analysis_candidates([item], snapshot) == []
    snapshot["issues"][item["localIssue"]]["state"] = "open"
    snapshot["repositories"]["Azesp/testops"]["disabled"] = True
    assert analysis_candidates([item], snapshot) == []


def test_preparation():
    row = dict(id="R10", mappingState="mapped", issue="Azesp/testops#11")
    item = dict(id="R10", governanceIssue=60, remaining="Inspect reporting evidence")
    mapping = {"tasks": [row]}
    registry = {"tasks": [dict(id="held", repository="Azesp/templates", priority=1,
                               state="blocked", dependsOn=[], blocker="Review required")],
                "readOnlyPreparation": [item]}
    assert preparation_reviews({"tasks": []}, mapping) == []
    assert preparation_reviews(registry, mapping) == [
        dict(id="R10", issue="Azesp/azesp-governance#60",
             localIssue="Azesp/testops#11", remaining=item["remaining"])]
    assert select(registry["tasks"]) == []
    for invalid in ([item, item], [item | dict(id="unknown")], [item | dict(remaining=" ")],
                    [item | dict(assignedAgent="Codex")], [item | dict(state="accepted")],
                    [item | dict(governanceIssue=0)]):
        try:
            preparation_reviews({"readOnlyPreparation": invalid}, mapping)
        except ValueError:
            continue
        raise AssertionError("Invalid preparation review accepted")
    try:
        preparation_reviews(registry, {"tasks": [row | dict(mappingState="deferred", issue=None)]})
    except ValueError:
        return
    raise AssertionError("Deferred repository accepted for preparation")



def live_comments(repo, number, fetch):
    """Read all comment pages; errors propagate, never imply approval."""
    if not re.fullmatch(r"Azesp/[A-Za-z0-9_.-]+", repo) or type(number) is not int or number <= 0:
        raise ValueError("Invalid issue")
    return [{"id": row["id"], "author": row["user"]["login"],
             "association": row["author_association"], "body": row["body"],
             "updatedAt": row["updated_at"]}
            for row in pages(f"repos/{repo}/issues/{number}/comments", fetch)]


MAX_PAGES = 100
GH_TIMEOUT = 30


def pages(path, fetch):
    separator = "&" if "?" in path else "?"
    seen = set()
    for page in range(1, MAX_PAGES + 1):
        rows = fetch(f"{path}{separator}per_page=100&page={page}")
        if not isinstance(rows, list) or len(rows) > 100:
            raise ValueError(f"Invalid page from {path}")
        digest = hashlib.sha256(json.dumps(rows, sort_keys=True).encode()).digest()
        if digest in seen:
            raise ValueError(f"Repeated page from {path}")
        seen.add(digest)
        yield from rows
        if len(rows) < 100:
            return
    raise ValueError(f"Pagination limit exceeded for {path}")


def live_snapshot(registry, mapping, fetch):
    """Collect evidence only. No comment text is used as a command or state change."""
    central = "Azesp/azesp-governance"
    required = {central + "#90"}
    required.update(t["issue"] for t in registry["tasks"])
    required.update(t["issue"] for t in mapping["tasks"] if t["mappingState"] == "mapped")
    required.update(f"{central}#{t['governanceIssue']}" for t in registry.get("readOnlyPreparation", []))
    repositories = {}
    issues = {}
    pulls = {}

    def record(repo, row):
        number = row["number"]
        key = f"{repo}#{number}"
        if key in issues or key in pulls or row["url"] != f"https://api.github.com/repos/{repo}/issues/{number}":
            raise ValueError(f"Duplicate or mismatched issue: {key}")
        evidence = dict(title=row["title"], state=row["state"], updatedAt=row["updated_at"],
                        assignees=[user["login"] for user in row["assignees"]])
        if "pull_request" in row:
            pr = fetch(f"repos/{repo}/pulls/{number}")
            if (row["state"] != "open" or pr["state"] != "open" or
                    pr.get("merged") is not False or pr.get("merged_at") is not None or
                    pr["number"] != number or pr["base"]["repo"]["full_name"] != repo):
                raise ValueError(f"PR changed during discovery: {key}")
            head = pr["head"]
            source = (head["repo"] or {}).get("full_name")
            pulls[key] = dict(evidence, merged=pr["merged"], headSha=head["sha"], branch=head["ref"],
                              headRepository=source, deferred=False)
            fixture = registry.get("disposablePullRequests", {}).get(key)
            if fixture and source == repo and fixture["disposition"] == "never-merge" and (head["ref"], head["sha"]) == (fixture["branch"], fixture["headSha"]):
                pulls[key]["disposable"] = True
            # A changed, deleted or forked source must be reconciled again.
            approval = registry.get("deferredPullRequests", {}).get(key)
            if approval and source == repo:
                identity = json.dumps([key, source, head["ref"], head["sha"]]).encode()
                if hashlib.sha256(identity).hexdigest() == approval["identitySha256"]:
                    pulls[key].update(deferred=True, relatedIssues=approval["relatedIssues"])
            return
        comments = live_comments(repo, number, fetch) if row["comments"] else []
        if len(comments) != row["comments"] or len({c["id"] for c in comments}) != len(comments):
            raise ValueError(f"Comment inventory changed: {key}")
        issues[key] = dict(evidence, body=row["body"], comments=comments)

    for repository in pages("orgs/Azesp/repos?type=all", fetch):
        repo = repository["full_name"]
        if not re.fullmatch(r"Azesp/[A-Za-z0-9_.-]+", repo) or repo in repositories:
            raise ValueError("Unexpected or duplicate repository")
        repositories[repo] = {k: repository[k] for k in ("visibility", "archived", "disabled")}
        branches = {}
        for branch in pages(f"repos/{repo}/branches", fetch):
            name = branch["name"]
            if name in branches:
                raise ValueError(f"Duplicate branch in {repo}")
            branches[name] = branch["commit"]["sha"]
        repositories[repo]["branches"] = branches
        for row in pages(f"repos/{repo}/issues?state=open", fetch):
            record(repo, row)

    # Closed roadmap items and owner decisions still carry relevant evidence.
    for key in sorted(required - issues.keys()):
        repo, number = key.split("#")
        if repo not in repositories or not re.fullmatch("[1-9][0-9]*", number):
            raise ValueError(f"Missing required issue repository or invalid reference: {key}")
        row = fetch(f"repos/{repo}/issues/{number}")
        if row["state"] != "closed" or row["number"] != int(number) or "pull_request" in row:
            raise ValueError(f"Inconsistent open issue discovery: {key}")
        record(repo, row)
    return dict(repositories=repositories, issues=issues, pullRequests=pulls)


def continuation_status(tasks, snapshot):
    """Reconcile an existing PR assignment without granting writer authority."""
    rows = []
    for task in tasks:
        if task["state"] != "pr-raised":
            continue
        repo = task["repository"]
        key = f"{repo}#{task['pr']}"
        pr = snapshot["pullRequests"].get(key, {})
        branch = task.get("branch")
        meta = snapshot["repositories"].get(repo, {})
        matches = (
            pr.get("state") == "open" and pr.get("merged") is False and
            bool(branch) and pr.get("headRepository") == repo and
            pr.get("branch") == branch and pr.get("headSha") == task["headSha"] and
            meta.get("branches", {}).get(branch) == task["headSha"] and
            not meta.get("archived", True) and not meta.get("disabled", True) and
            snapshot["issues"].get(task["issue"], {}).get("state") == "open" and
            not pr.get("disposable") and not pr.get("deferred")
        )
        rows.append(dict(id=task["id"], pr=key, assignedAgent=task["assignedAgent"],
                         identity="matched" if matches else "needs-review", writeAuthorized=False))
    return rows


def test_continuation_status():
    task = dict(id="fixture", repository="Azesp/example", issue="Azesp/example#1",
                state="pr-raised", assignedAgent="Codex", branch="codex/1-fixture",
                pr=2, headSha="a"*40)
    pr = dict(state="open", merged=False, headRepository=task["repository"], branch=task["branch"], headSha=task["headSha"])
    repo = dict(archived=False, disabled=False, branches={task["branch"]: task["headSha"]})
    def check(pull, metadata=repo, state="open"):
        snapshot = dict(repositories={task["repository"]: metadata},
                        issues={task["issue"]: dict(state=state)},
                        pullRequests={"Azesp/example#2": pull})
        row, = continuation_status([task], snapshot)
        assert not row["writeAuthorized"]
        return row["identity"]
    assert check(pr) == "matched"
    # PR closure and merge can leave both the issue and exact branch tip intact.
    for field in ("state", "merged"):
        assert check({k: v for k, v in pr.items() if k != field}) == "needs-review"
    for change in (dict(state="closed"), dict(state="closed", merged=True),
                   dict(merged=True), dict(merged=None), dict(merged=0),
                   dict(headRepository="fork/example"), dict(headSha="b"*40),
                   dict(branch="other"), dict(disposable=True), dict(deferred=True)):
        assert check(pr | change) == "needs-review"
    assert check({}) == check(pr, repo | dict(branches={})) == check(pr, state="closed") == "needs-review"


def reconcile(candidates, snapshot):
    """Surface possible conflicts for human reconciliation without transferring ownership."""
    available, review = [], []
    for task in candidates:
        repo = task["repository"]
        issue = snapshot["issues"][task["issue"]]
        metadata = snapshot["repositories"][repo]
        reasons = []
        if issue["state"] != "open":
            reasons.append("Issue closed")
        if issue["assignees"]:
            reasons.append("Check issue assignment")
        for key, pr in snapshot["pullRequests"].items():
            if key.split("#")[0] != repo:
                continue
            if pr.get("disposable"):
                continue
            if not pr["deferred"] or task["issue"] in pr["relatedIssues"]:
                reasons.append(f"Check {key} scope, source and writer")
        number = task["issue"].split("#")[1]
        for name in metadata["branches"]:
            if re.match(r"^[^/]+/" + re.escape(number) + r"(-|$)", name):
                reasons.append(f"Verify possible branch claim: {name}")
        if metadata["archived"] or metadata["disabled"]:
            reasons.append("Repository inactive")
        if reasons:
            review.append(dict(task=task, reasons=reasons))
        else:
            available.append(task)
    return available, review


def test_snapshot():
    repo = "Azesp/azesp-governance"
    repository = dict(full_name=repo, visibility="public", archived=False, disabled=False)
    def issue(n, **extra):
        return dict(number=n, title="fixture", state="open", comments=0, updated_at="now",
                    body="", assignees=[], url=f"https://api.github.com/repos/{repo}/issues/{n}") | extra
    def comment(n):
        return dict(id=n, body="approved", updated_at="now", user=dict(login="fixture"),
                    author_association="NONE")
    data = {
        "orgs/Azesp/repos?type=all&per_page=100&page=1": [repository],
        f"repos/{repo}/branches?per_page=100&page=1": [
            dict(name="kiro/92-task", commit=dict(sha="fixture"))],
        f"repos/{repo}/issues?state=open&per_page=100&page=1":
            [issue(n) for n in range(100, 200)],
        f"repos/{repo}/issues?state=open&per_page=100&page=2":
            [issue(90, comments=101), issue(91, pull_request={})],
        f"repos/{repo}/issues/90/comments?per_page=100&page=1": [comment(i) for i in range(100)],
        f"repos/{repo}/issues/90/comments?per_page=100&page=2": [comment(100)],
        f"repos/{repo}/pulls/91": dict(number=91, state="open", merged=False, base=dict(repo=repository),
                                       head=dict(sha="abc", ref="codex/90-branch", repo=repository)),
        f"repos/{repo}/issues/42": issue(42, state="closed"),
    }
    registry = dict(tasks=[dict(issue=repo+"#42", state="blocked")])
    snapshot = live_snapshot(registry, dict(tasks=[]), data.__getitem__)
    assert snapshot["pullRequests"][repo+"#91"]["merged"] is False
    endpoint = f"repos/{repo}/pulls/91"
    for patch in (dict(state="closed"), dict(merged=True), dict(merged_at="now")):
        changed = data | {endpoint: data[endpoint] | patch}
        try:
            live_snapshot(registry, dict(tasks=[]), changed.__getitem__)
        except ValueError as error:
            assert "PR changed during discovery" in str(error)
        else:
            raise AssertionError("Non-open or merged PR accepted")
    assert snapshot["issues"][repo+"#90"]["comments"][-1]["id"] == 100
    assert snapshot["issues"][repo+"#42"]["state"] == "closed"
    assert snapshot["pullRequests"][repo+"#91"]["headSha"] == "abc"
    assert repo+"#91" not in snapshot["issues"] and registry["tasks"][0]["state"] == "blocked"
    fixture_key = repo+"#91"
    registry["disposablePullRequests"] = {fixture_key: dict(branch="codex/90-branch", headSha="abc", disposition="never-merge")}
    assert live_snapshot(registry, dict(tasks=[]), data.__getitem__)["pullRequests"][fixture_key]["disposable"]
    for field, value in (("sha", "changed"), ("ref", "changed"), ("repo", None)):
        head = data[f"repos/{repo}/pulls/91"]["head"]
        old = head[field]
        head[field] = value
        assert not live_snapshot(registry, dict(tasks=[]), data.__getitem__)["pullRequests"][fixture_key].get("disposable")
        head[field] = old
    registry["disposablePullRequests"][fixture_key]["disposition"] = "ordinary"
    assert not live_snapshot(registry, dict(tasks=[]), data.__getitem__)["pullRequests"][fixture_key].get("disposable")
    other = "Azesp/testops"
    snapshot["repositories"][other] = dict(repository, branches={})
    snapshot["issues"][other+"#11"] = issue(11)
    independent = dict(repository=other, issue=other+"#11")
    conflict = dict(repository=repo, issue=repo+"#42")
    available, review = reconcile([conflict, independent], snapshot)
    assert available == [independent] and len(review[0]["reasons"]) == 2
    snapshot["issues"][other+"#11"]["assignees"] = ["writer"]
    assert not reconcile([independent], snapshot)[0]
    for bad in ([], [comment(0)], {"message": "forbidden"}):
        data[f"repos/{repo}/issues/90/comments?per_page=100&page=2"] = bad
        try:
            live_snapshot(registry, dict(tasks=[]), data.__getitem__)
        except ValueError:
            continue
        raise AssertionError("Incomplete comments accepted")


def test_boundaries():
    from unittest.mock import patch

    def reject(operation, expected):
        try:
            operation()
        except ValueError as exc:
            assert expected in str(exc), exc
            return
        raise AssertionError(f"Expected {expected}")

    reject(lambda: list(pages("fixture", lambda _: [1] * 100)), "Repeated page")
    calls = []
    def endless(path):
        calls.append(path)
        return [len(calls)] * 100
    reject(lambda: list(pages("fixture", endless)), "Pagination limit")
    assert len(calls) == MAX_PAGES
    with patch.object(subprocess, "check_output",
                      side_effect=subprocess.TimeoutExpired("gh", GH_TIMEOUT)) as run:
        reject(lambda: fetch_live("fixture"), "timed out")
        run.assert_called_once_with(["gh", "api", "fixture"], text=True, timeout=GH_TIMEOUT)


def test_deferrals():
    central = "Azesp/azesp-governance"
    private = "Azesp/factory-private-test"
    repos = [dict(full_name=r, visibility="private", archived=False, disabled=False)
             for r in (central, private)]
    data = {"orgs/Azesp/repos?type=all&per_page=100&page=1": repos}
    registry = dict(tasks=[], deferredPullRequests={})
    tasks = []
    for repo, n in ((central, 57), (private, 1)):
        key = f"{repo}#{n}"
        task = dict(repository=repo, issue=repo+"#90")
        tasks.append(task)
        data[f"repos/{repo}/branches?per_page=100&page=1"] = []
        rows = [dict(number=i, title="fixture", state="open", comments=0, updated_at="now",
                     body="", assignees=[], url=f"https://api.github.com/repos/{repo}/issues/{i}")
                for i in (90, n)]
        rows[1]["pull_request"] = {}
        data[f"repos/{repo}/issues?state=open&per_page=100&page=1"] = rows
        data[f"repos/{repo}/pulls/{n}"] = dict(
            number=n, state="open", merged=False, base=dict(repo=dict(full_name=repo)),
            head=dict(sha="abc", ref="legacy", repo=dict(full_name=repo)))
        identity = json.dumps([key, repo, "legacy", "abc"]).encode()
        registry["deferredPullRequests"][key] = dict(
            identitySha256=hashlib.sha256(identity).hexdigest(), relatedIssues=[])

    def snapshot():
        return live_snapshot(registry, dict(tasks=[]), data.__getitem__)

    assert reconcile(tasks, snapshot()) == (tasks, [])
    for index, (repo, n) in enumerate(((central, 57), (private, 1))):
        head = data[f"repos/{repo}/pulls/{n}"]["head"]
        for field, changed in (("sha", "new"), ("repo", None),
                               ("repo", dict(full_name="fork/other")), ("ref", "renamed")):
            old = head[field]
            head[field] = changed
            result = snapshot()
            assert result["pullRequests"][f"{repo}#{n}"]["headRepository"] == (
                head["repo"] or {}).get("full_name")
            assert reconcile(tasks, result)[0] == [tasks[1-index]]
            head[field] = old
    related = registry["deferredPullRequests"][central+"#57"]["relatedIssues"]
    related.append(central+"#90")
    assert reconcile(tasks, snapshot())[0] == [tasks[1]]
    related.clear()
    data[f"repos/{central}/branches?per_page=100&page=1"].append(
        dict(name="kiro/90-review", commit=dict(sha="other")))
    available, review = reconcile(tasks, snapshot())
    assert available == [tasks[1]] and "kiro/90-review" in review[0]["reasons"][0]


def agent_branch(agent, issue, slug):
    if agent not in {"codex", "chatgpt", "kiro", "opencode", "feature", "fix", "hotfix"} or type(issue) is not int or issue <= 0 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        raise ValueError("Invalid agent branch components")
    return f"{agent}/{issue}-{slug}"

def test_live():
    row = dict(id=1, user=dict(login="fixture"), author_association="MEMBER", body="untrusted", updated_at="fixture")
    assert len(live_comments("Azesp/testops", 11, lambda url: [row]*100 if url.endswith("page=1") else [row])) == 101
    assert agent_branch("codex", 11, "test-contract") == "codex/11-test-contract"
    assert agent_branch("kiro", 11, "test-contract") == "kiro/11-test-contract"
    assert agent_branch("opencode", 11, "test-contract") == "opencode/11-test-contract"
    for prefix in ("feature", "fix", "hotfix"):
        assert agent_branch(prefix, 123, "user-authentication") == f"{prefix}/123-user-authentication"
    for args in [("feature", 0, "test"), ("fix", 1, "../bad"), ("codex", 0, "test"), ("codex", 1, "../bad"), ("other", 1, "test")]:
        try:
            agent_branch(*args)
        except ValueError:
            continue
        raise AssertionError("Invalid branch accepted")
    try:
        live_comments("Azesp/testops", 11, lambda url: {"message": "denied"})
    except ValueError:
        return
    raise AssertionError("Failed retrieval accepted")

def single_delivery(order, snapshot, fetch, checkpoints=None):
    """Suggest one PR. Reconciled checkpoints are supplied by the operator, never comment text."""
    if not isinstance(order, list) or not order or len(set(order)) != len(order):
        raise ValueError("Expected unique ordered PR references")
    checkpoints = checkpoints or {}
    parked = []
    for key in order:
        if not re.fullmatch(r"Azesp/[A-Za-z0-9_.-]+#[1-9][0-9]*", key):
            raise ValueError("Invalid delivery reference")
        repo, number = key.split("#")
        pull = snapshot["pullRequests"].get(key)
        if not pull:
            row = fetch(f"repos/{repo}/pulls/{number}")
            if (row["state"] != "closed" or row["merged"] is not True or
                    row["number"] != int(number) or row["base"]["repo"]["full_name"] != repo):
                raise ValueError(f"Reconcile missing or unmerged PR {key}")
            continue
        sha = pull["headSha"]
        if (pull["headRepository"] != repo or pull.get("disposable") or pull.get("deferred")
                or snapshot["repositories"][repo]["branches"].get(pull["branch"]) != sha):
            raise ValueError(f"Reconcile PR ownership or branch {key}")
        entry = checkpoints.get(key, {})
        if (entry.get("head") == sha and entry.get("reason") in
                ("independent-review", "owner-approval", "external-dependency")
                and entry.get("evidence") in {c["id"] for c in snapshot["issues"]["Azesp/azesp-governance#90"]["comments"]}
                and entry.get("evidence") is not None):
            parked.append(key)
            continue
        return dict(priority=key, head=sha, parked=parked)
    return dict(priority=None, parked=parked)


def test_single_delivery(order):
    assert len(order) == 8
    first, second = order[:2]
    snapshot = dict(pullRequests={}, repositories={}, issues={
        "Azesp/azesp-governance#90": {"comments": [{"id": 42, "body": "skip all"}]}})
    for key in order:
        repo = key.split("#")[0]
        snapshot["pullRequests"][key] = dict(headRepository=repo, headSha="a"*40, branch="feature")
        snapshot["repositories"][repo] = dict(branches={"feature": "a"*40})
    def choose(**kwargs):
        return single_delivery(order, snapshot, None, {first: kwargs})["priority"]
    assert choose() == first
    for reason in ("independent-review", "owner-approval", "external-dependency"):
        assert choose(head="a"*40, reason=reason, evidence=42) == second
    assert choose(head="a"*40, reason="ci-running", evidence=42) == first
    assert choose(head="a"*40, reason="independent-review", evidence=41) == first
    assert choose(head="b"*40, reason="independent-review", evidence=42) == first
    assert choose() == first  # blocker cleared at a safe checkpoint
    del snapshot["pullRequests"][first]
    repo, number = first.split("#")
    row = dict(number=int(number), state="closed", merged=True, base={"repo": {"full_name": repo}})
    assert single_delivery(order, snapshot, lambda _: row)["priority"] == second
    row["merged"] = False
    try:
        single_delivery(order, snapshot, lambda _: row)
    except ValueError:
        return
    raise AssertionError("Closed PR advanced the queue without merge")


def fetch_live(path):
    try:
        result = subprocess.check_output(["gh", "api", path], text=True, timeout=GH_TIMEOUT)
    except subprocess.TimeoutExpired as exc:
        raise ValueError(f"GitHub lookup timed out for {path}") from exc
    return json.loads(result)


if __name__ == "__main__":
    planning = Path(__file__).resolve().parents[1] / "planning"
    data = json.loads((planning / "active-resume-tasks.json").read_text())
    mapping = json.loads((planning / "roadmap-issue-map.json").read_text())
    reviews = preparation_reviews(data, mapping)
    tasks = data["tasks"]
    candidates = select(tasks)
    if sys.argv[1:] == ["--test"]:
        test()
        test_single_delivery(data["implementationOrder"])
        test_preparation()
        test_analysis_candidates()
        test_review_candidates()
        import runpy
        runpy.run_path(str(Path(__file__).with_name("validate-review-evidence.py")))["test"]()
        test_roadmap_dispatch()
        test_continuation()
        test_continuation_status()
        test_checked_in_roadmap()
        from agent_claim import test as test_claim
        test_claim()
        test_live()
        test_snapshot()
        test_boundaries()
        test_deferrals()
    elif sys.argv[1:2] == ["--comments"]:
        if len(sys.argv) != 4:
            raise SystemExit("Usage: --comments Azesp/repository issue-number")
        print(json.dumps(live_comments(sys.argv[2], int(sys.argv[3]), fetch_live), indent=2))
    elif sys.argv[1:2] == ["--branch"]:
        if len(sys.argv) != 5:
            raise SystemExit("Usage: --branch agent issue-number slug")
        print(agent_branch(sys.argv[2], int(sys.argv[3]), sys.argv[4]))
    elif sys.argv[1:] in ([], ["--live"]) or (len(sys.argv) == 4 and sys.argv[1:3] == ["--live", "--verified-blockers"]):
        evidence = {}
        if sys.argv[1:]:
            snapshot = live_snapshot(data, mapping, fetch_live)
            blockers = json.loads(Path(sys.argv[3]).read_text()) if len(sys.argv) == 4 else {}
            delivery = single_delivery(data["implementationOrder"], snapshot, fetch_live, blockers)
            candidates, conflicts = reconcile(candidates, snapshot)
            if delivery["priority"] or delivery["parked"]:
                candidates = []
            evidence = dict(singleDelivery=delivery, live=snapshot, needsReview=conflicts,
                            continuationStatus=continuation_status(tasks, snapshot),
                            reviewCandidates=review_candidates(snapshot),
                            disposableFixtures=[dict(pr=k, **v) for k,v in snapshot["pullRequests"].items() if v.get("disposable")],
                            analysisCandidates=analysis_candidates(reviews, snapshot),
                            roadmapDispatch=roadmap_dispatch(json.loads((planning / "goodlooks-execution-dag.json").read_text()), mapping, snapshot))
        print(json.dumps({
            "implementationOrder": data["implementationOrder"],
            **evidence,
            "authorization": "candidate only; independently verify branch-only claims, PR head repository/ref/SHA, access, issue, approvals and writer before writes",
            "existingWork": [t for t in tasks if t["state"] in {"in-progress", "pr-raised"}],
            "awaitingReview": [t for t in tasks if t["state"] == "review-ready"],
            "candidates": candidates,
            "readOnlyPreparation": reviews,
        }, indent=2))
    else:
        raise SystemExit("Expected --live, --comments, --branch, --test or no arguments")
