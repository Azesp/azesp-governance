#!/usr/bin/env bash
set -euo pipefail
name="$1"
[[ "$name" =~ ^[a-z][a-z0-9]*(-[a-z0-9]+)*$ ]]
repo="Azesp/$name"
jq -e --arg name "$name" 'any(.[]; .name == $name and .visibility == "public")' planning/approved-repositories.json >/dev/null
metadata=$(gh api "/repos/$repo")
jq -e --arg repo "$repo" '.full_name == $repo and .private == false and .archived == false and .default_branch == "main"' <<< "$metadata" >/dev/null
refs=$(git -c credential.helper= -c 'credential.helper=!gh auth git-credential' ls-remote "https://github.com/$repo.git")
if [[ -n "$refs" ]]; then
  echo "Existing refs; no bootstrap write: $repo"
  exit 0
fi
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 scripts/render-public-knowledge.py "$name" "$tmp"
python3 scripts/validate-project-knowledge.py "$tmp"
manifest=$(mktemp)
trap 'rm -rf "$tmp"; rm -f "$manifest"' EXIT
python3 scripts/profile-manifest.py "$name" > "$manifest"
python3 scripts/validate-capability-drift.py "$tmp" --manifest "$manifest"
git -C "$tmp" init -b main
git -C "$tmp" add -- .
git -C "$tmp" -c user.name="Azesp Repository Factory" -c user.email="factory@users.noreply.github.com" commit -m "Initialize public project knowledge (governance #90)"
# Explicit empty expected ref prevents overwriting a concurrently initialized main.
git -C "$tmp" -c credential.helper= -c 'credential.helper=!gh auth git-credential' push --force-with-lease=refs/heads/main: "https://github.com/$repo.git" HEAD:refs/heads/main
while IFS= read -r relative; do
  path="$tmp/$relative"
  gh api --method GET "/repos/$repo/contents/${path#"$tmp"/}" -f ref=main --jq .content | base64 -d | cmp - "$path"
done < <(jq -r '.requiredFiles[]' "$manifest")
echo "Verified public knowledge: $repo"
