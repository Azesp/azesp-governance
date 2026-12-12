"""Read-only pilot collector; deliberately does not publish a merge status."""
import json
import os
import re
import sys
import urllib.request

REPO = "Azesp/factory-sandbox"
MARKER = "AZESP-REVIEW-EVIDENCE-V1\n"

def get(path):
    request = urllib.request.Request("https://api.github.com" + path, headers={
        "Authorization": "Bearer " + os.environ["GH_TOKEN"],
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28"})
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            raise ValueError("Unexpected API redirect")
    with urllib.request.build_opener(NoRedirect()).open(request, timeout=30) as response:
        if 'rel="next"' in response.headers.get("Link", ""):
            raise ValueError("Pagination unsupported: refusing partial evidence")
        return json.load(response)

def collect(number):
    if not re.fullmatch(r"[1-9][0-9]*", number):
        raise ValueError("Invalid PR number")
    prefix = "/repos/" + REPO
    path = prefix + "/pulls/" + number
    pr = get(path)
    comments = get(prefix + "/issues/" + number + "/comments?per_page=100")
    reviews = get(path + "/reviews?per_page=100")
    commits = get(path + "/commits?per_page=100")
    checks = get(prefix + "/commits/" + pr["head"]["sha"] + "/check-runs?per_page=100&filter=all")
    records = []
    for comment in comments:
        body = comment.get("body") or ""
        if body.startswith(MARKER):
            records.append(dict(login=comment["user"]["login"],
                                edited=comment["created_at"] != comment["updated_at"],
                                record=json.loads(body[len(MARKER):]), id=comment["id"]))
    if reviews != get(path + "/reviews?per_page=100") or commits != get(path + "/commits?per_page=100") or checks != get(prefix + "/commits/" + pr["head"]["sha"] + "/check-runs?per_page=100"):
        raise ValueError("Review, commit or CI evidence changed during collection")
    latest_comments = get(prefix + "/issues/" + number + "/comments?per_page=100")
    if comments != latest_comments:
        raise ValueError("Comments changed during collection")
    latest = get(path)
    if any(pr[k]["sha"] != latest[k]["sha"] for k in ("head","base")) or any(pr[k] != latest[k] for k in ("state","draft")):
        raise ValueError("PR changed during collection")
    return dict(pr=REPO+"#"+number, headSha=pr["head"]["sha"], baseSha=pr["base"]["sha"],
                open=pr["state"]=="open", draft=pr["draft"], reviews=records,
                observedNativeReviews=reviews, observedCommits=commits,
                observedChecks=checks, complete=False, requiredCiPassed=False,
                contributors=[], limitation="Contributor and required CI policy resolution pending")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: collect-review-evidence.py PR_NUMBER")
    print(json.dumps(collect(sys.argv[1]), indent=2))
