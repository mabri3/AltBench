# Fresh-State Restart Factorial V1 — Run Log, Version 1

Status: **complete**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-25 | preflight | — | Frozen-artifact, count, and separation checks | Passed: 4 questions × 4 models; no judge calls | — | `run_candidates_v1.py preflight` | No |
| 2026-08-25 | 16 candidate cells | 1 | Four-model parallel run | 16 usable answers; 0 technical errors | No quality retry | `candidate-manifest-v1.jsonl`; `run-v1/` | No |
| 2026-08-25 | categorical review | — | Compare first usable outputs with private oracles | 14/16 later decisions correct; 0 FC18 repair events; 1 FC18 regression | — | `analysis-v1.json` | No |
| 2026-08-25 | rationale and source review | — | Review all answers and quote fields | All source IDs correct; 4/16 mechanically exact quotes | — | `manual-review-v1.md` | No |

## Deviations from frozen protocol

None.
