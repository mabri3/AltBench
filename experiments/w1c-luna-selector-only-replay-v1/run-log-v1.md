# W1C Luna Selector-Only Replay V1 — Run Log, Version 1

Status: **complete**

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-09-01 | setup | 0 | System-Python preflight command | Failed before runner start because Python lacked `tomllib`; no model call | Not applicable | Terminal-only environment error | no |
| 2026-09-01 | setup | 0 | Repository `uv` preflight | All identity, catalog, hash, path, count, target, and separation checks passed | no | `freeze-manifest-v1.json` | no |
| 2026-09-01 | luna:W1C-DENIAL:selector | 1 | Luna Medium selection | Selected Candidate B / Statement A; target miss | no | `run-v1/selector/W1C-DENIAL/attempt-1/` | no |
| 2026-09-01 | luna:W1C-COUNTEROFFER:selector | 1 | Luna Medium selection | Selected Candidate B / Statement A; target match | no | `run-v1/selector/W1C-COUNTEROFFER/attempt-1/` | no |
| 2026-09-01 | luna:W1C-ACCOUNT:selector | 1 | Luna Medium selection | Selected Candidate B / control; target match | no | `run-v1/selector/W1C-ACCOUNT/attempt-1/` | no |

## Deviations from frozen protocol

None. The system-Python import error occurred before the frozen runner
preflight and before any model call. The unchanged command then ran under the
repository `uv` runtime. All three planned calls completed on attempt 1.

