#!/usr/bin/env bash
set -euo pipefail
name="$1"
description="$2"
visibility="${3:-private}"
[[ "$visibility" == private || "$visibility" == public ]]
if [[ "$visibility" == public ]]; then
  # Public repositories deliberately start empty; never copy internal foundation files.
  gh api --method POST /orgs/Azesp/repos -f name="$name" -f description="$description" -F private=false -F auto_init=false --jq .html_url
  gh api "/repos/Azesp/$name" --jq .private | grep -qx false
  exit 0
fi
[[ "$name" =~ ^[a-z][a-z0-9]*(-[a-z0-9]+)*$ ]]
repo="Azesp/$name"
pin=8c00dd438fb116dabb2c221b024d3ba2282eb980
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
paths=(README.md AGENTS.md SECURITY.md STATUS.md HANDOVER.md .gitignore .editorconfig .kiro/steering/governance.md)
# Fetch reviewed content before creating anything.
for path in "${paths[@]}"; do
  mkdir -p "$tmp/$(dirname "$path")"
  gh api --method GET "/repos/Azesp/templates/contents/foundation/$path" -f ref="$pin" --jq .content | base64 -d > "$tmp/$path"
  test -s "$tmp/$path"
done
python3 - "$tmp/README.md" "$name" "$description" <<'PY'
import pathlib, sys
p = pathlib.Path(sys.argv[1])
p.write_text(p.read_text().replace("{{repository}}", sys.argv[2]).replace("{{description}}", sys.argv[3]))
PY
git -C "$tmp" init -b main
git -C "$tmp" add -f -- "${paths[@]}"
git -C "$tmp" -c user.name="Azesp Repository Factory" -c user.email="factory@users.noreply.github.com" commit -m "Initialize approved Azesp foundation"
gh api --method POST /orgs/Azesp/repos -f name="$name" -f description="$description" -F private=true -F auto_init=false --jq .html_url
# Only the just-created empty repository receives a direct initial push.
# gh credential helper uses the masked installation token, not a URL credential.
git -C "$tmp" -c credential.helper= -c 'credential.helper=!gh auth git-credential' push "https://github.com/$repo.git" HEAD:refs/heads/main
gh api --method PATCH "/repos/$repo" -f default_branch=main --jq .default_branch
for path in "${paths[@]}"; do
  gh api --method GET "/repos/$repo/contents/$path" -f ref=main --jq .content | base64 -d | cmp - "$tmp/$path"
done
echo "Verified initial foundation: $repo"
