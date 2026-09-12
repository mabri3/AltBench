# Luna Selector Historical Top-Pair Replay V1 — Run Log, Version 1

| Date | Activity | Attempt | Planned work | Outcome | Retry | Evidence | Deviation |
|---|---|---:|---|---|---|---|---|
| 2026-09-01 | Preflight | 1 | Verify 56 source-clean historical pairs, hashes, labels, and paths | Pass | no | `preflight-v1.json` | no |
| 2026-09-01 | Runner launch | 0 | Start selector replay | Stopped before model call: plain Python lacked the project package | no | terminal record | Re-launched through `uv run`; no frozen input changed |
| 2026-09-01 | Runner launch | 0 | Start selector replay | Stopped before model call: output directory did not exist | no | terminal record | Runner path check corrected before calls; no frozen input changed |
| 2026-09-01 | Luna selector replay | 1 | 56 blinded selector calls | 56 usable structured selections | no | `run-v1/`, `selector-results-v1.json` | no |

No candidate answer, historical judgment, packet, or score was changed. No call
was retried or replaced.

Status: **not run**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| | | | | | | | |

## Deviations from frozen protocol

[Record who authorized each deviation, when, why, and its effect on validity.]
