# Cross-Model Claim Adjudication V1 — Run Log, Version 1

Status: **failed setup**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-25 | freeze | 1 | Four cells, two models, balanced labels, two probes, and eight legal calls froze | Passed | — | `freeze-manifest-v1.json` | No |
| 2026-08-25 | static preflight | 1 | Hash, source-separation, model, schedule, and call-count checks | Passed | — | Console record | No |
| 2026-08-25 | `probe:deepseek` | 1 | Minimal strict structured-output probe | HTTP 400; no model text | No | `adjudication-manifest-v1.jsonl` | No |

## Deviations from frozen protocol

None. The frozen stop rule was followed. Version 2 is a separate setup with a
transport-only correction.
