# Sandbox provider evidence — #194

The v1 registry is a pending proposal. Validate with
`python3 -I scripts/validate-provider-registry.py`. A valid document grants
nothing. Revalidate within 30 days of the 2026-12-13 UTC assessment and on
any package, notice, scope, platform, tag, digest, advisory or runner change.
An expired snapshot must be replaced through review, never extended silently.

[Sandbox evidence](https://github.com/Azesp/factory-sandbox/pull/50#issuecomment-7671326274)
binds the restored archives and notice hashes. Preserve Npgsql's copyright,
permission and disclaimers. Microsoft SNI section 1 covers development and
test subject to its embedded terms. No redistribution, production, publication
or general SPDX exception. The owner recommendation is preliminary.

On 2026-12-13 the schema 2 MCR manifest matched the recorded SHA-256.
Linux amd64 layer correlation is documented on #50. Docker Hub tag,
PostgreSQL security, SQL servicing and Microsoft download pages returned
HTTP 403 through the network proxy. MCR config redirected and earlier
retrieval was denied. No current PostgreSQL binding, provenance, complete
CVE inventory, SQL Developer edition or EULA acceptance has been established.
Null evidence means unavailable. Neither image is executable under v1.

DevOps #78 may build and test a digest-bound copy independently. Adoption
requires both PRs accepted, a separately reviewed policy revision with exact
owner and licensing reviewer evidence, supported patches, advisory timestamps,
verified notices, and independent review under #174. Kiro/security must verify
platform manifests, provenance and current scans including base layers, SQL
edition and EULA, and isolated trusted runner controls before any execution.
Update the consumer snapshot and digest together after approval. Roll back
by reverting the snapshot change while retaining all existing SBOM denials.

## Synchronized review and renewal

Governance owns schema.py and registry.json. Ordinary CI validates structure
and warns on expiry. Runtime freshness ends at the exact UTC deadline.
Expiry never causes automatic renewal. Refresh the evidence and obtain
review of a new immutable Governance revision before consumer adoption.
Copy both files byte-for-byte into DevOps reporting/providers, regenerate
source.json with the full commit and both SHA-256 values, then update the
consumer's independent manifest pin. From a Governance checkout containing
the commit run the following offline comparison with the reviewed SHA.

    python3 -I -B scripts/validate-provider-registry.py ../devops/reporting/providers FULL_SHA

Review both diffs and CI together. Roll back both files, manifest and pin
as a unit to a previously reviewed revision. Expired evidence still denies
use after rollback. Never reset the clock or bypass independent review.
