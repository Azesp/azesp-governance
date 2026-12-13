# Live negative validation

Positive run: https://github.com/Azesp/factory-sandbox/actions/runs/49065444439 (success status 61434518300, non-authorizing).

Stale-base rejection: https://github.com/Azesp/factory-sandbox/actions/runs/49066582966 (assertion before protected preflight, failure status 61434869759). This does not establish other negative cases.

Before refreshing fixture, consolidate publisher changes. For each subsequent negative case establish a valid exact-head/base positive baseline, mutate only the named evidence condition, verify actual automatic run logs and failure status, restore via fresh owner-confirmed evidence and verify positive recovery. Cases: missing marker, edited marker, deleted marker, duplicate/conflicting marker, stale head, contributor mismatch, failed CI, unavailable API. Preserve historical evidence and never merge fixture. Do not manufacture owner acceptance. Record exact run IDs, status IDs and rejection reasons. A generic workflow failure alone is insufficient. Required-check enforcement remains separate; asynchronous invalidation and shared-account identity limitations remain unresolved. No production protection changes.
