#!/usr/bin/env bash
set -euo pipefail
jq -e '.permissions.issues == "write" or .permissions.pull_requests == "write"' >/dev/null || { echo "::error::Factory requires issues or pull requests write permission for delivery labels"; exit 1; }
