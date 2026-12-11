#!/usr/bin/env bash
set -euo pipefail
name="${1:?approved repository name required}"
[[ "$name" =~ ^[a-z][a-z0-9]*(-[a-z0-9]+)*$ ]] || exit 1
repo="Azesp/$name"
labels=$(gh api --paginate --slurp "/repos/$repo/labels?per_page=100" | jq -ce 'add // []')
while IFS='|' read -r label color description; do
  if ! jq -e --arg label "$label" 'any(.[]; .name == $label)' <<< "$labels" >/dev/null; then
    gh api --method POST "/repos/$repo/labels" -f name="$label" -f color="$color" -f description="$description" >/dev/null
  fi
  encoded=$(jq -rn --arg label "$label" '$label|@uri')
  gh api "/repos/$repo/labels/$encoded" | jq -e --arg label "$label" '.name == $label' >/dev/null
done <<'LABELS'
priority:p0|b60205|Mandatory foundation or critical blocker
priority:p1|d93f0b|High priority prerequisite
priority:p2|fbca04|Normal platform delivery
priority:p3|0e8a16|Later product delivery
status:candidate|c5def5|Requires live eligibility verification
status:ready|0e8a16|Verified eligible for delivery
status:blocked|b60205|Prerequisite or approval missing
status:in-progress|1d76db|Assigned active delivery
status:pr-raised|5319e7|Implementation PR open
status:review-ready|0052cc|Exact-head validation complete
status:accepted|0e8a16|Applicable acceptance recorded
LABELS
