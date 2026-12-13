#!/usr/bin/env bash
set -euo pipefail
[[ $# == 1 || ( $# == 2 && "$2" == --verify-merge-controls ) ]] || exit 2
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
echo "Verified baseline files for $repo only. No merge, release or publisher authorization."
# This explicit administrative audit is read-only and separate from routine CI.
if [[ ${2:-} == --verify-merge-controls ]]; then
  gh api "/repos/$repo/branches/main/protection" | jq -e '.required_status_checks.strict == true and (.required_status_checks.contexts | index("consolidate / consolidate") != null) and .enforce_admins.enabled == true and .required_pull_request_reviews.required_approving_review_count >= 1 and .required_pull_request_reviews.dismiss_stale_reviews == true and .allow_force_pushes.enabled == false and .allow_deletions.enabled == false' >/dev/null
  echo "Verified classic merge control baseline for $repo. Required checks and approvals still apply."
fi
