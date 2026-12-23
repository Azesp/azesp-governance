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
# Data Access uses the pinned library profile. Check every expected path.
python3 scripts/profile-manifest.py data-access | jq -r '.requiredFiles[]' | LC_ALL=C sort > "$tmp/expected"
git --git-dir="$REMOTE" ls-tree -r --name-only main | LC_ALL=C sort > "$tmp/actual"
diff -u "$tmp/expected" "$tmp/actual"
git --git-dir="$REMOTE" show main:AGENTS.md | grep -q 'single active implementation PR'
for path in skills/README.md docs/README.md .github/workflows/quality.yml .github/workflows/solutions.yml .github/workflows/publish-quality.yml; do
  git --git-dir="$REMOTE" show "main:$path" >/dev/null
done
before=$(git --git-dir="$REMOTE" rev-parse main)
bash scripts/initialize-public-knowledge.sh data-access
test "$before" = "$(git --git-dir="$REMOTE" rev-parse main)"

# Exercise a future approved name without changing the real catalogue.
mkdir -p "$tmp/fixture/scripts" "$tmp/fixture/planning" "$tmp/generated"
cp scripts/render-public-knowledge.py "$tmp/fixture/scripts/"
cp planning/public-product-capabilities.json planning/factory-profiles.json "$tmp/fixture/planning/"
printf '%s\n' '[{"name":"future-product","visibility":"public","description":"Approved future product"}]' > "$tmp/fixture/planning/provisioning.json"
printf '%s\n' '[{"name":"future-product","visibility":"public"}]' > "$tmp/fixture/planning/approved-repositories.json"
python3 "$tmp/fixture/scripts/render-public-knowledge.py" future-product "$tmp/generated"
python3 scripts/validate-project-knowledge.py "$tmp/generated"
python3 scripts/validate-capability-drift.py "$tmp/generated" --manifest planning/public-product-capabilities.json
test "$(find "$tmp/generated" -type f | wc -l)" -eq 13
grep -q 'single active implementation PR' "$tmp/generated/AGENTS.md"
grep -q 'Approved future product' "$tmp/generated/README.md"
mkdir "$tmp/rejected"
if python3 "$tmp/fixture/scripts/render-public-knowledge.py" unapproved "$tmp/rejected"; then exit 1; fi
test -z "$(ls -A "$tmp/rejected")"
printf '%s\n' '[{"name":"future-product","visibility":"private"}]' > "$tmp/fixture/planning/approved-repositories.json"
if python3 "$tmp/fixture/scripts/render-public-knowledge.py" future-product "$tmp/rejected"; then exit 1; fi
test -z "$(ls -A "$tmp/rejected")"
printf '\n# drift\n' >> "$tmp/generated/.github/workflows/project-knowledge.yml"
if python3 scripts/validate-capability-drift.py "$tmp/generated" --manifest planning/public-product-capabilities.json; then exit 1; fi
