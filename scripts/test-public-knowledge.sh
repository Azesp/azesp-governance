#!/usr/bin/env bash
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export REMOTE="$tmp/remote.git"
git init --bare "$REMOTE" >/dev/null
mkdir "$tmp/bin"
cat > "$tmp/bin/gh" <<'MOCK'
#!/usr/bin/env bash
case "$*" in
  *contents/*)
    path="${4#*/contents/}"
    git --git-dir="$REMOTE" show "main:$path" | base64 -w0 ;;
  'api /repos/Azesp/data-access')
    printf '{"full_name":"Azesp/data-access","private":%s,"archived":false,"default_branch":"main"}\n' "${PRIVATE:-false}" ;;
  *) exit 99 ;;
esac
MOCK
chmod +x "$tmp/bin/gh"
export PATH="$tmp/bin:$PATH"
git config --file "$tmp/gitconfig" url."$REMOTE".insteadOf https://github.com/Azesp/data-access.git
export GIT_CONFIG_GLOBAL="$tmp/gitconfig"
if PRIVATE=true bash scripts/initialize-public-knowledge.sh data-access; then exit 1; fi
if bash scripts/initialize-public-knowledge.sh unapproved; then exit 1; fi
test -z "$(git --git-dir="$REMOTE" for-each-ref)"
bash scripts/initialize-public-knowledge.sh data-access
test "$(git --git-dir="$REMOTE" ls-tree -r --name-only main | wc -l)" -eq 12
for path in skills/README.md docs/README.md .github/workflows/project-knowledge.yml .github/workflows/publish-quality.yml; do
  git --git-dir="$REMOTE" show "main:$path" >/dev/null
done
before=$(git --git-dir="$REMOTE" rev-parse main)
bash scripts/initialize-public-knowledge.sh data-access
test "$before" = "$(git --git-dir="$REMOTE" rev-parse main)"
