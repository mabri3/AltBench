# Wave 1A: Regulation B + FCRA source extraction fidelity — Run Log, Version 1

Status: **complete**

| Time | Cell | Attempt | Event | Outcome | Retry allowed? | Artifact | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-20T19:01Z | preflight-7-pages | 1 | Live official-source retrieval and both extractions | Seven pages retrieved; current loader passed preflight units; Trafilatura missed a marked heading/current-status unit on every page. | Yes, before freeze only | `outputs-v1/preflight-comparison-v1.json` | No |
| 2026-08-20T19:01Z | preflight-repeat | 1 | Same-byte repeat extraction | Stable for both arms on all seven pages. | No change needed | `outputs-v1/preflight-comparison-v1.json` | No |
| 2026-08-20T19:04Z | frozen-replay-v1 | 1 | Frozen replay | Failed before result: undefined live-response variable in replay code. | No result retry; preserve as failed setup | `freeze-manifest-v1.json` | No |
| 2026-08-20T19:05Z | frozen-replay-v2 | 1 | Corrected frozen replay from identical raw files | Current loader 7/7 passes; Trafilatura 0/7 passes. | Not needed | `outputs-v1/comparison-v2.json` | No |

## Deviation recorded before freeze

Direct eCFR presentation URLs redirected this environment to
`unblock.federalregister.gov`. The frozen eCFR sources use eCFR's official
renderer and versioner API endpoints instead. This preserves eCFR content and
is a necessary transport substitution, not an extraction-arm change.
