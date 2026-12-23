#!/usr/bin/env bash
set -euo pipefail
name="$1"
[[ "$name" =~ ^[a-z][a-z0-9]*(-[a-z0-9]+)*$ ]]
repo="Azesp/$name"
base=$(gh api "/repos/$repo" --jq '.default_branch')
[[ "$(gh api "/repos/$repo" --jq .private)" == true ]]
branch=chore/factory-initialization
# Existing open PRs are left for normal review; never overwrite their branches.
prs=$(gh api --method GET "/repos/$repo/pulls" -f state=open -f head="Azesp:$branch" -f base="$base")
count=$(jq -er 'if type == "array" then length else error("Expected PR array") end' <<< "$prs")
if (( count > 0 )); then
  jq -er '.[].html_url' <<< "$prs"
  echo "Initialization PR already open for $repo; readiness pending owner review; CI eligibility is independent of branch protection; retain configured rules"
  exit 0
fi
declare -A files
files[AGENTS.md]='# Agent instructions
Read [SKILL.md](SKILL.md) and follow https://github.com/Azesp/azesp-governance/blob/main/AGENTS.md and applicable standards. Use cohesive delivery PRs, private artifacts and no secrets. Codex delivers cohesive review-ready PRs. On Resume discover approved repositories dynamically via central governance; verify local knowledge, CI, protection, ownership and actual access. Follow the single active implementation PR rule across Azesp. Switch only after verified merge or a documented qualifying blocker under central governance. Preserve commits; regular merge only, no squash, rebase merge or force-push. Codex stops at review-ready PR and never merges; independent ChatGPT review and routine eligible merge follow central governance. Record blockers and next action in HANDOVER.md. Discovery grants no permissions or implementation authorization. Update STATUS.md and HANDOVER.md.'
files[SKILL.md]="# Purpose
Repository: $repo; approved scope pending.
# End goal
Deliver approved project scope.
# Capabilities
Establish approved architecture and acceptance criteria before implementation.
# Boundaries
No secrets or unapproved changes. Codex must not approve or merge PRs.
# Discovery
Read [AGENTS.md](AGENTS.md), [STATUS.md](STATUS.md), [HANDOVER.md](HANDOVER.md) and central governance at https://github.com/Azesp/azesp-governance/blob/main/SKILL.md.
# Continuation
Inspect live issues, source and exact-head CI; record verified achievements, blockers and next actions. Stop at review-ready PR; central governance governs independent review."
files[.azesp-profile.json]='{"profile": "generic", "version": 1}'
files[SECURITY.md]='# Security
Follow https://github.com/Azesp/azesp-governance/blob/main/SECURITY.md. Report vulnerabilities privately to maintainers.'
files[STATUS.md]='# Status
Repository provisioned. Implementation and runtime validation pending.'
files[HANDOVER.md]='# Handover
Read AGENTS.md and canonical governance before implementation. Record actual validation evidence.'
files[.kiro/steering/governance.md]=$'---\ninclusion: always\n---\nFollow AGENTS.md and canonical Azesp governance. GitHub Issues are the engineering tracker; never invent IDs.'
files[README.md]='# Project
Purpose and scope require approval.'
files[ARCHITECTURE.md]='# Architecture
Pending approved architecture.'
files[DECISIONS.md]='# Decisions
No new decisions implied by initialization.'
files[ROADMAP.md]='# Roadmap
Follow approved governance milestones.'
files[skills/README.md]='# Skills
Read [root skill](../SKILL.md).'
files[docs/README.md]='# Documentation
Read [architecture](../ARCHITECTURE.md).'
# Reuse the public-safe reporting contract for private repositories as well.
while IFS= read -r path; do
  files[$path]=$(jq -er --arg path "$path" '.workflows[$path]' planning/public-product-capabilities.json)
done < <(jq -er '.workflows | keys[]' planning/public-product-capabilities.json)
missing=()
for path in "${!files[@]}"; do
  if result=$(gh api --include "/repos/$repo/contents/$path?ref=$base" 2>&1); then
    continue
  elif grep -qE 'HTTP/[0-9.]+ 404|HTTP 404' <<< "$result"; then
    missing+=("$path")
  else
    echo "Cannot inspect $repo/$path" >&2
    exit 1
  fi
done
if (( ${#missing[@]} == 0 )); then
  echo "Initialization files present for $repo; CI acceptance still required; CI eligibility is independent of branch protection; retain configured rules"
  exit 0
fi
sha=$(gh api "/repos/$repo/git/ref/heads/$base" --jq .object.sha)
gh api --method POST "/repos/$repo/git/refs" -f ref="refs/heads/$branch" -f sha="$sha" --jq .ref
for path in "${missing[@]}"; do
  encoded=$(printf '%s\n' "${files[$path]}" | base64 -w0)
  gh api --method PUT "/repos/$repo/contents/$path" -f message="Initialize $path" -f branch="$branch" -f content="$encoded" --jq .content.path
done
created=$(gh api --method POST "/repos/$repo/pulls" -f head="$branch" -f base="$base" -f title="Initialize repository governance" -f body="Factory-generated missing governance files only. Review and validate before merging.")
jq -er 'select(.state == "open" and (.number | type == "number")) | .html_url' <<< "$created"
