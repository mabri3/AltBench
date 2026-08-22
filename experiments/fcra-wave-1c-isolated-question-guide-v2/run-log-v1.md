# Wave 1C isolated question guide clean rerun — Run Log, Version 1

Status: **complete; no deviation**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| pre-call | freeze | 0 | freeze | Five clean packets, five guides, two arms, and 30 calls frozen. | n/a | `freeze-manifest-v1.json` | no |
| pre-call | preflight | 0 | no-call gate | Passed source, correction, prompt, schema, schedule, count, label, client, and context-isolation checks. | n/a | `preflight_check_v1.py` | no |
| run | Luna candidate batch | 1 | 25 logical calls | Five drafts, ten verifiers, and ten revisions completed; all usable and schema-valid. | no | `candidate-manifest-luna-v1.jsonl` | no |
| post-candidate | actual-message audit | 0 | isolation recheck | No foreign question ID appeared in any stored candidate message. | n/a | `run-v1/luna/` | no |
| run | Sol judge batch | 1 | 5 blind paired calls | All five judgments completed with valid schemas. | no | `judge-manifest-luna-v1.jsonl` | no |
| post-run | deterministic analysis | 0 | validation | 30/30 successes, no retries, no missing cells, no foreign facts, no deviation. | n/a | `analysis-v1.json` | no |

## Deviations from frozen protocol

None.
