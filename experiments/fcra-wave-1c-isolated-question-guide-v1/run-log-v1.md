# Wave 1C isolated question guide — Run Log, Version 1

Status: **failed setup; no model calls**

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| pre-call | freeze | 0 | freeze inputs | Five isolated guides, three-arm schedule, and 15 calls froze. | n/a | `freeze-manifest-v1.json` | no |
| pre-call | preflight | 1 | schema dependency check | Stopped because optional `jsonschema` was unavailable. No model call. | correction allowed | `ModuleNotFoundError` | no |
| pre-call | preflight | 2 | dependency-free schema and context check | Stopped because the frozen `FCRA-AN-01` authority packet begins with foreign ID `W1C-DENIAL`. No model call. | new version requires user direction | source packet line 1 | no |

## Deviations from frozen protocol

None. The fail-closed rule worked as designed.
