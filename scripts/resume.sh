#!/usr/bin/env bash
set -euo pipefail
root="${AZESP_GOVERNANCE:?Set AZESP_GOVERNANCE to trusted governance clone}"
cd "$root"
case "$(git remote get-url origin)" in
  https://github.com/Azesp/azesp-governance|https://github.com/Azesp/azesp-governance.git|git@github.com:Azesp/azesp-governance.git) ;;
  *) echo "Unexpected governance origin" >&2; exit 1;;
esac
git fetch --no-tags origin refs/heads/main
sha=$(git rev-parse FETCH_HEAD)
printf 'Governance revision: %s\n' "$sha"
for path in AGENTS.md planning/AGENT-REVIEW-PROTOCOL.md planning/LOCAL-RESUME.md planning/managed-steering.json; do
  printf '\n--- %s ---\n' "$path"
  git show "$sha:$path"
done
git status --short
