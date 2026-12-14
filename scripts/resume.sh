#!/usr/bin/env bash
set -euo pipefail
: "${AZESP_GOVERNANCE:?Set AZESP_GOVERNANCE to trusted governance clone}"
exec python3 -I -B "$(dirname "${BASH_SOURCE[0]}")/local-bootstrap.py" --read-only
