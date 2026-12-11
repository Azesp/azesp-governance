#!/usr/bin/env bash
set -euo pipefail
name="$1"
[[ "$name" =~ ^[a-z][a-z0-9]*(-[a-z0-9]+)*$ ]]
repo="Azesp/$name"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
manifest=$(mktemp)
trap 'rm -rf "$tmp"; rm -f "$manifest"' EXIT
python3 scripts/profile-manifest.py "$name" > "$manifest"
while IFS= read -r path; do
  mkdir -p "$tmp/$(dirname "$path")"
  gh api --method GET "/repos/$repo/contents/$path" -f ref=main --jq .content | base64 -d > "$tmp/$path"
done < <(jq -r '.requiredFiles[]' "$manifest")
python3 scripts/validate-project-knowledge.py "$tmp"
python3 scripts/validate-capability-drift.py "$tmp" --manifest "$manifest"
# Do not replace existing protection or silently weaken it.
branch=$(gh api "/repos/$repo/branches/main")
if jq -e '.protected == false' <<< "$branch" >/dev/null; then
  jq -n '{required_status_checks:{strict:true,contexts:["consolidate / consolidate"]},enforce_admins:true,required_pull_request_reviews:{dismiss_stale_reviews:true,required_approving_review_count:1},restrictions:null,allow_force_pushes:false,allow_deletions:false}' |
    gh api --method PUT "/repos/$repo/branches/main/protection" --input - >/dev/null
fi
gh api "/repos/$repo/branches/main/protection" | jq -e '.required_status_checks.strict == true and (.required_status_checks.contexts | index("consolidate / consolidate") != null) and .enforce_admins.enabled == true and .required_pull_request_reviews.required_approving_review_count >= 1 and .required_pull_request_reviews.dismiss_stale_reviews == true and .allow_force_pushes.enabled == false and .allow_deletions.enabled == false' >/dev/null
echo "Verified baseline files and branch protection: $repo; live CI and publisher acceptance still required."
