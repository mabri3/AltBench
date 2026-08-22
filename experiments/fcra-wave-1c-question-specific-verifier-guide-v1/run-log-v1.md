# Wave 1C question-specific verifier guide — Run Log, Version 1

Status: **complete; no deviation**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| pre-call | schedule | 0 | planned | 10 treatment calls and 5 paired judgments | n/a | freeze pending | no |
| pre-call | preflight | 0 | deterministic gate | Passed source coverage, prompt and revision parity, stored-control parity, labels, and 15-call reconciliation. | n/a | `freeze-manifest-v1.json` | no |
| run | Luna verifier calls | 1 | five calls | All five returned usable, schema-valid answers. | no | `candidate-manifest-luna-v1.jsonl` | no |
| run | Luna revision calls | 1 | five calls | All five returned usable, schema-valid answers. | no | `candidate-manifest-luna-v1.jsonl` | no |
| run | Sol paired judgments | 1 | five calls | All five blind judgments returned usable, schema-valid results. | no | `judge-manifest-luna-v1.jsonl` | no |
| post-run | analysis | 0 | deterministic analysis | Valid: 10 candidate successes, 5 judge successes, no retry, no missing cell. | n/a | `analysis-v1.json` | no |

## Deviations from frozen protocol

None.
