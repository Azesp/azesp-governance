#!/usr/bin/env bash
# No real GitHub requests or credential access.
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export SEED="$tmp/seed" CALLS="$tmp/calls" PATH="$tmp:$PATH"
mkdir "$SEED"
python3 scripts/render-public-knowledge.py data-access "$SEED"
cat >"$tmp/gh" <<'MOCK'
#!/usr/bin/env bash
set -euo pipefail
echo "$*" >> "$CALLS"
case "$*" in
  'api --method GET /repos/Azesp/data-access/contents/'*)
    path=${4#/repos/Azesp/data-access/contents/}
    base64 "$SEED/$path" ;;
  'api /repos/Azesp/data-access/branches/main/protection')
    [[ "$MODE" != absent ]] || exit 1
    jq -n --argjson strict "$MODE" '{required_status_checks:{strict:$strict,contexts:["consolidate / consolidate"]},enforce_admins:{enabled:true},required_pull_request_reviews:{required_approving_review_count:1,dismiss_stale_reviews:true},allow_force_pushes:{enabled:false},allow_deletions:{enabled:false}}' ;;
  *) exit 91 ;;
esac
MOCK
chmod +x "$tmp/gh"
readiness() { bash scripts/verify-public-readiness.sh "$@"; }
export MODE=absent
readiness data-access
if grep -q branches "$CALLS"; then exit 1; fi
for mode in absent false; do
  if MODE=$mode readiness data-access --verify-merge-controls; then exit 1; fi
done
MODE=true readiness data-access --verify-merge-controls
if readiness ../wrong || readiness data-access --bypass; then exit 1; fi
if grep -E 'PUT|DELETE|PATCH|POST' "$CALLS"; then exit 1; fi
grep -Fxq "    if: github.ref == 'refs/heads/main' && (github.event_name == 'push' || github.event_name == 'workflow_dispatch')" .github/workflows/repository-factory.yml
echo "Read-only readiness and separate merge-control fixtures passed."
