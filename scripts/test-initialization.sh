#!/usr/bin/env bash
set -euo pipefail
# Mock API: an empty PR array must reach file inspection; API errors must fail.
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cat > "$tmp/gh" <<'MOCK'
#!/usr/bin/env bash
case "$*" in
  *default_branch*) echo main ;;
  *.private*) echo true ;;
  */pulls*) case "$MODE" in empty) echo '[]';; existing) echo '[{"html_url":"https://example.invalid/pr/1"}]';; error) exit 1;; malformed) echo '{}';; esac ;;
  */contents/*) echo "$*" >> "$TRACE"; echo '{}' ;;
  *) exit 99 ;;
esac
MOCK
chmod +x "$tmp/gh"
export PATH="$tmp:$PATH" TRACE="$tmp/trace"
MODE=empty bash scripts/initialize-repository.sh templates
test "$(wc -l < "$TRACE")" -eq 15
grep -q "/contents/SKILL.md?ref=main" "$TRACE"
grep -q "/contents/.github/workflows/project-knowledge.yml?ref=main" "$TRACE"
grep -q "/contents/.github/workflows/publish-quality.yml?ref=main" "$TRACE"
rm "$TRACE"
MODE=existing bash scripts/initialize-repository.sh templates
test ! -e "$TRACE"
for mode in error malformed; do
  if MODE="$mode" bash scripts/initialize-repository.sh templates; then
    echo "Unexpected success: $mode" >&2; exit 1
  fi
done
test ! -e "$TRACE"
