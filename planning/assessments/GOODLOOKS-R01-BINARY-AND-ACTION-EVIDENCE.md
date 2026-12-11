# R01 binary and action compatibility evidence

Codex, user-directed foundation continuation, run ID unavailable. Readback on 2026-12-11 against [governance main `354feeca0d9645331df40ab4d752b5495c269a11`](https://github.com/Azesp/azesp-governance/commit/354feeca0d9645331df40ab4d752b5495c269a11). [PR #131 post-merge reporting-policy CI](https://github.com/Azesp/azesp-governance/actions/runs/48853523266) passed. This evidence concerns tooling suitability for R01. No adopted pin or milestone state changed.

## SDK binary

Downloaded the [official .NET SDK 10.0.405 Linux x64 archive](https://builds.dotnet.microsoft.com/dotnet/Sdk/10.0.405/dotnet-sdk-10.0.405-linux-x64.tar.gz) named in the prior CI logs and verified its SHA-512 against the [pinned Microsoft release metadata](https://github.com/dotnet/core/blob/3e3ae8f925f839e60c74295b871de8b95b5b5baf/release-notes/10.0/releases.json). The downloaded archive matched. Read the version marker and confirmed that `shared/Microsoft.NETCore.App/10.0.16/` was present. Read these root files directly from the verified archive.

| File | Evidence | SHA-256 |
| --- | --- | --- |
| `LICENSE.txt` | MIT, 1,116 bytes | `cfc21f5e8bd655ae997eec916138b707b1d290b83272c02a95c9f821b8c87310` |
| `ThirdPartyNotices.txt` | 92,819 bytes, includes third-party terms with Apache, BSD, ICU and MIT references | `a23b002c46aefb09cc66525318ccb6db0023f1cee96c35918a13bdb0242b6896` |

Preserve the bundled notices if the archive is redistributed. Evidence applies to the Linux x64 archive checked here; it does not characterize separately distributed SDK images or platforms.

## Published action advisories and bundled notices

Queried GitHub's public repository and global advisory APIs on the four exact action repository names. Both sources returned one [download-artifact advisory](https://github.com/advisories/GHSA-cxww-7g56-2vh6) for versions `>=4.0.0,<4.1.3`. The adopted download-action commit declares 4.3.0 and the candidate declares 8.0.2, both outside that range. The checkout, setup-dotnet and upload-artifact queries returned no entries. This is a point-in-time lookup for named action advisories. Bundled package advisories require separate resolved-version review.

The upstream MIT grants were read in the prior assessment. Direct inspection of each exact candidate repository archive also found these `.licenses/**/*.dep.yml` records.

| Candidate | Records | Entries requiring explicit disposition |
| --- | ---: | --- |
| [checkout 7.0.1](https://github.com/actions/checkout/tree/3d3c42e5aac5ba805825da76410c181273ba90b1/.licenses) | 24 | 2 `other` |
| [setup-dotnet 6.1.0](https://github.com/actions/setup-dotnet/tree/0f4a354dd5547a28c70b7853dbd95d5b67886e73/.licenses) | 62 | 4 `other`, 1 BlueOak-1.0.0 |
| [upload-artifact 7.0.2](https://github.com/actions/upload-artifact/tree/cf430e030ddbb5b0abf93d22962f4752f3646cd9/.licenses) | 6 | 1 BlueOak-1.0.0 |
| [download-artifact 8.0.2](https://github.com/actions/download-artifact/tree/9000827ccba6bdab643e8b6fd33ac0654aef8333/.licenses) | 138 | 18 `other`, 4 BlueOak-1.0.0 |

The existing product dependency allowlist does not list BlueOak-1.0.0. Resolve the applicable development-tool policy and individual bundled terms through [#42](https://github.com/Azesp/azesp-governance/issues/42). The manifest labels alone do not establish approval or a policy violation. No allowlist amendment is proposed here.

### Bundled npm advisory query

On the review date, queried [OSV](https://osv.dev/) by exact npm package name and version from the four candidate `.licenses` manifests. Parsed every record, deduplicated to 175 package/version pairs, and received 175 nonpaginated responses. Fourteen pairs returned 48 distinct advisory IDs. A manifest match is a triage signal. Confirm the actual compiled bundle and applicability before approving a pin.

| Candidate action | Matched bundled package versions |
| --- | --- |
| actions/checkout | `undici@6.27.0` |
| actions/setup-dotnet | `fast-xml-parser@5.10.1`, `minimatch@10.2.5` |
| actions/upload-artifact | `minimatch@10.2.4` |
| actions/download-artifact | `@isaacs/brace-expansion@5.0.0`, `brace-expansion@2.0.2`, `cross-spawn@7.0.6`, `fast-xml-parser@5.3.4`, `glob@10.5.0`, `lodash@4.17.23`, `minimatch@10.1.1`, `minimatch@5.1.6`, `minimatch@9.0.5`, `undici@6.23.0` |

Exact advisory IDs are preserved below to make the review reproducible.

- `@isaacs/brace-expansion@5.0.0` [GHSA-7h2j-956f-4vf2](https://osv.dev/vulnerability/GHSA-7h2j-956f-4vf2)
- `brace-expansion@2.0.2` [GHSA-3jxr-9vmj-r5cp](https://osv.dev/vulnerability/GHSA-3jxr-9vmj-r5cp) [GHSA-6j4f-fj2g-mc7p](https://osv.dev/vulnerability/GHSA-6j4f-fj2g-mc7p) [GHSA-f886-m6hf-6m8v](https://osv.dev/vulnerability/GHSA-f886-m6hf-6m8v) [GHSA-mh99-v99m-4gvg](https://osv.dev/vulnerability/GHSA-mh99-v99m-4gvg) [GHSA-q2hr-2g5m-vwhr](https://osv.dev/vulnerability/GHSA-q2hr-2g5m-vwhr) [GHSA-qhr7-859c-m2p7](https://osv.dev/vulnerability/GHSA-qhr7-859c-m2p7) [GHSA-rgw5-rvv9-x895](https://osv.dev/vulnerability/GHSA-rgw5-rvv9-x895)
- `cross-spawn@7.0.6` [GHSA-ghv9-86vm-4v8m](https://osv.dev/vulnerability/GHSA-ghv9-86vm-4v8m) [GHSA-m6qr-m48x-3xhh](https://osv.dev/vulnerability/GHSA-m6qr-m48x-3xhh) [GHSA-w3gc-668g-rf8f](https://osv.dev/vulnerability/GHSA-w3gc-668g-rf8f)
- `fast-xml-parser@5.10.1` [GHSA-474x-hrwr-fgx4](https://osv.dev/vulnerability/GHSA-474x-hrwr-fgx4) [GHSA-7cfw-w2rf-f3jc](https://osv.dev/vulnerability/GHSA-7cfw-w2rf-f3jc)
- `fast-xml-parser@5.3.4` [GHSA-474x-hrwr-fgx4](https://osv.dev/vulnerability/GHSA-474x-hrwr-fgx4) [GHSA-7cfw-w2rf-f3jc](https://osv.dev/vulnerability/GHSA-7cfw-w2rf-f3jc) [GHSA-8gc5-j5rx-235r](https://osv.dev/vulnerability/GHSA-8gc5-j5rx-235r) [GHSA-fj3w-jwp8-x2g3](https://osv.dev/vulnerability/GHSA-fj3w-jwp8-x2g3) [GHSA-gh4j-gqv2-49f6](https://osv.dev/vulnerability/GHSA-gh4j-gqv2-49f6) [GHSA-jmr7-xgp7-cmfj](https://osv.dev/vulnerability/GHSA-jmr7-xgp7-cmfj) [GHSA-jp2q-39xq-3w4g](https://osv.dev/vulnerability/GHSA-jp2q-39xq-3w4g) [GHSA-m7jm-9gc2-mpf2](https://osv.dev/vulnerability/GHSA-m7jm-9gc2-mpf2)
- `glob@10.5.0` [GHSA-3g3m-2fjr-6pw4](https://osv.dev/vulnerability/GHSA-3g3m-2fjr-6pw4) [GHSA-c6wh-w8c3-cv3g](https://osv.dev/vulnerability/GHSA-c6wh-w8c3-cv3g)
- `lodash@4.17.23` [GHSA-f23m-r3pf-42rh](https://osv.dev/vulnerability/GHSA-f23m-r3pf-42rh) [GHSA-r5fr-rjxr-66jc](https://osv.dev/vulnerability/GHSA-r5fr-rjxr-66jc)
- `minimatch@10.1.1` [GHSA-23c5-xmqv-rm74](https://osv.dev/vulnerability/GHSA-23c5-xmqv-rm74) [GHSA-3ppc-4f35-3m26](https://osv.dev/vulnerability/GHSA-3ppc-4f35-3m26) [GHSA-7r86-cg39-jmmj](https://osv.dev/vulnerability/GHSA-7r86-cg39-jmmj) [GHSA-c859-jr93-m5j4](https://osv.dev/vulnerability/GHSA-c859-jr93-m5j4) [GHSA-g3hv-75wg-m249](https://osv.dev/vulnerability/GHSA-g3hv-75wg-m249)
- `minimatch@10.2.4` [GHSA-c859-jr93-m5j4](https://osv.dev/vulnerability/GHSA-c859-jr93-m5j4) [GHSA-g3hv-75wg-m249](https://osv.dev/vulnerability/GHSA-g3hv-75wg-m249)
- `minimatch@10.2.5` [GHSA-c859-jr93-m5j4](https://osv.dev/vulnerability/GHSA-c859-jr93-m5j4) [GHSA-g3hv-75wg-m249](https://osv.dev/vulnerability/GHSA-g3hv-75wg-m249)
- `minimatch@5.1.6` [GHSA-23c5-xmqv-rm74](https://osv.dev/vulnerability/GHSA-23c5-xmqv-rm74) [GHSA-3ppc-4f35-3m26](https://osv.dev/vulnerability/GHSA-3ppc-4f35-3m26) [GHSA-7r86-cg39-jmmj](https://osv.dev/vulnerability/GHSA-7r86-cg39-jmmj)
- `minimatch@9.0.5` [GHSA-23c5-xmqv-rm74](https://osv.dev/vulnerability/GHSA-23c5-xmqv-rm74) [GHSA-3ppc-4f35-3m26](https://osv.dev/vulnerability/GHSA-3ppc-4f35-3m26) [GHSA-7r86-cg39-jmmj](https://osv.dev/vulnerability/GHSA-7r86-cg39-jmmj) [GHSA-c859-jr93-m5j4](https://osv.dev/vulnerability/GHSA-c859-jr93-m5j4) [GHSA-g3hv-75wg-m249](https://osv.dev/vulnerability/GHSA-g3hv-75wg-m249)
- `undici@6.23.0` [GHSA-2m5v-pch6-74hx](https://osv.dev/vulnerability/GHSA-2m5v-pch6-74hx) [GHSA-2mjp-6q6p-2qxm](https://osv.dev/vulnerability/GHSA-2mjp-6q6p-2qxm) [GHSA-35p6-xmwp-9g52](https://osv.dev/vulnerability/GHSA-35p6-xmwp-9g52) [GHSA-4992-7rv2-5pvq](https://osv.dev/vulnerability/GHSA-4992-7rv2-5pvq) [GHSA-4qv8-2p9j-2685](https://osv.dev/vulnerability/GHSA-4qv8-2p9j-2685) [GHSA-8xcm-r25x-g524](https://osv.dev/vulnerability/GHSA-8xcm-r25x-g524) [GHSA-9fm3-97px-rjf6](https://osv.dev/vulnerability/GHSA-9fm3-97px-rjf6) [GHSA-f269-vfmq-vjvj](https://osv.dev/vulnerability/GHSA-f269-vfmq-vjvj) [GHSA-g8m3-5g58-fq7m](https://osv.dev/vulnerability/GHSA-g8m3-5g58-fq7m) [GHSA-m8rv-5g2x-5cg5](https://osv.dev/vulnerability/GHSA-m8rv-5g2x-5cg5) [GHSA-p88m-4jfj-68fv](https://osv.dev/vulnerability/GHSA-p88m-4jfj-68fv) [GHSA-qrxm-fqhp-jwvm](https://osv.dev/vulnerability/GHSA-qrxm-fqhp-jwvm) [GHSA-r53p-7pc4-xj5r](https://osv.dev/vulnerability/GHSA-r53p-7pc4-xj5r) [GHSA-rfgv-xxqx-mfg5](https://osv.dev/vulnerability/GHSA-rfgv-xxqx-mfg5) [GHSA-v3r7-h72x-cjcm](https://osv.dev/vulnerability/GHSA-v3r7-h72x-cjcm) [GHSA-v9p9-hfj2-hcw8](https://osv.dev/vulnerability/GHSA-v9p9-hfj2-hcw8) [GHSA-vrm6-8vpv-qv8q](https://osv.dev/vulnerability/GHSA-vrm6-8vpv-qv8q) [GHSA-vxpw-j846-p89q](https://osv.dev/vulnerability/GHSA-vxpw-j846-p89q) [GHSA-xjj6-f33q-929c](https://osv.dev/vulnerability/GHSA-xjj6-f33q-929c)
- `undici@6.27.0` [GHSA-2m5v-pch6-74hx](https://osv.dev/vulnerability/GHSA-2m5v-pch6-74hx) [GHSA-3wwx-pv8p-q78v](https://osv.dev/vulnerability/GHSA-3wwx-pv8p-q78v) [GHSA-4qv8-2p9j-2685](https://osv.dev/vulnerability/GHSA-4qv8-2p9j-2685) [GHSA-8xcm-r25x-g524](https://osv.dev/vulnerability/GHSA-8xcm-r25x-g524) [GHSA-9fm3-97px-rjf6](https://osv.dev/vulnerability/GHSA-9fm3-97px-rjf6) [GHSA-m8rv-5g2x-5cg5](https://osv.dev/vulnerability/GHSA-m8rv-5g2x-5cg5) [GHSA-qrxm-fqhp-jwvm](https://osv.dev/vulnerability/GHSA-qrxm-fqhp-jwvm) [GHSA-r53p-7pc4-xj5r](https://osv.dev/vulnerability/GHSA-r53p-7pc4-xj5r) [GHSA-rfgv-xxqx-mfg5](https://osv.dev/vulnerability/GHSA-rfgv-xxqx-mfg5) [GHSA-v3r7-h72x-cjcm](https://osv.dev/vulnerability/GHSA-v3r7-h72x-cjcm) [GHSA-xjj6-f33q-929c](https://osv.dev/vulnerability/GHSA-xjj6-f33q-929c)

## Isolated compatibility evidence

[Validation-only PR #132](https://github.com/Azesp/azesp-governance/pull/132) passed at `ff9fce9e89b84a17b823339a3290f199a97801a6` in [run 48855113286](https://github.com/Azesp/azesp-governance/actions/runs/48855113286). The candidate producer checked out the expected revision, asserted the local credential configuration, explicitly selected SDK 10.0.405 and uploaded a synthetic report. Both the adopted and candidate download consumers verified the original checksum and rejected deliberate local modification.

With one artifact matched by pattern and `merge-multiple: false`, the adopted action extracted `incoming/candidate-report/report.json`; the candidate extracted `incoming/report.json`. This difference reproduced side by side. The current [consolidator](https://github.com/Azesp/devops/blob/9985a028e175469cb470a7a9d2e557fefdd6c28c/reporting/consolidate.py#L7-L16) searches recursively. Its full publisher chain and multiple-artifact behavior still need a fixture exercising real category reports and accompanying evidence files.

The [initial run](https://github.com/Azesp/azesp-governance/actions/runs/48854561125) failed an SDK assertion after installation. Explicit SDK resolution fixed it. The [second run](https://github.com/Azesp/azesp-governance/actions/runs/48854783143) downloaded successfully but failed on the assumed nested path. The final fixture discovered the actual path and tested both download actions. No adopted pins changed.

## Handoff

R01 still requires disposition of the candidate bundled terms and the applicable transitive advisory matches, compatibility of the full publisher/consolidator and owner acceptance of applicable tool suitability. Historical portfolio recovery and formal writer coordination stay with the assignments recorded in [HANDOVER](../../HANDOVER.md). Product implementation is still gated.
