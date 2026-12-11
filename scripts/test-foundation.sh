#!/usr/bin/env bash
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export TRACE="$tmp/trace" REMOTE="$tmp/remote.git"
git init --bare "$REMOTE" >/dev/null
mkdir "$tmp/bin"
cat > "$tmp/bin/gh" <<'MOCK'
#!/usr/bin/env bash
case "$*" in
  *templates/contents/foundation/*)
    if [[ "${FAIL_FETCH:-0}" == 1 ]]; then exit 1; fi
    printf '%s\n' '{{repository}} {{description}}' | base64 -w0 ;;
  *POST*orgs/Azesp/repos*private=false*auto_init=false*) echo public-create >> "$TRACE"; echo https://example.invalid/public ;;
  *repos/Azesp/mock-public*--jq*.private*) echo false ;;
  *POST*orgs/Azesp/repos*) echo create >> "$TRACE"; echo https://example.invalid/repo ;;
  *PATCH*default_branch*) echo main ;;
  *contents/*)
    path="${4#*/contents/}"
    git --git-dir="$REMOTE" show "main:$path" | base64 -w0 ;;
  *) exit 99 ;;
esac
MOCK
chmod +x "$tmp/bin/gh"
export PATH="$tmp/bin:$PATH"
git config --file "$tmp/gitconfig" url."$REMOTE".insteadOf https://github.com/Azesp/mock-pilot.git
export GIT_CONFIG_GLOBAL="$tmp/gitconfig"
if FAIL_FETCH=1 bash scripts/create-from-foundation.sh mock-pilot "Test description"; then exit 1; fi
test ! -e "$TRACE"
bash scripts/create-from-foundation.sh mock-pilot "Test description"
test "$(cat "$TRACE")" = create
test "$(git --git-dir="$REMOTE" rev-list --count main)" = 1
test "$(git --git-dir="$REMOTE" ls-tree -r --name-only main | wc -l)" = 8
test "$(git --git-dir="$REMOTE" show main:README.md)" = "mock-pilot Test description"

# Public creation must not fetch or push internal foundation content.
FAIL_FETCH=1 bash scripts/create-from-foundation.sh mock-public "Public test" public
test "$(tail -n 1 "$TRACE")" = public-create
test "$(git --git-dir="$REMOTE" rev-list --count main)" = 1
if bash scripts/create-from-foundation.sh mock-invalid "Invalid test" internal; then exit 1; fi
test "$(wc -l < "$TRACE")" = 2
