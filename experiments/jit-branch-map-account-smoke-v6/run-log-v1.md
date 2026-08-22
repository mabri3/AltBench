# JIT reference-contract repair account rerun — Run Log

Status: **complete; answer scored; no retries or deviations**

| Time | Call | Attempt | Outcome | Artifact | Deviation |
|---|---|---:|---|---|---|
| 2026-08-22 | no-call preflight | 0 | Passed schema v3, fact-gap, warning, graceful-revision, isolation, model, and count gates. | `freeze-manifest-v1.json` | No |
| 2026-08-22 | Luna map | 1 | Compiled valid version 3 map with no reference warning; `52,936.802` ms. | `run-v1/luna/W1C-ACCOUNT/map/attempt-1/` | No |
| 2026-08-22 | Luna revision | 1 | Returned schema-valid 414-word answer; `21,655.172` ms. | `run-v1/luna/W1C-ACCOUNT/exact/jit/revision/attempt-1/` | No |
| 2026-08-22 | Sol absolute grade | 1 | Completed; aggregate `87.650`; `53,631.038` ms. | `sol-score-v1/run-v1/attempt-1/` | No |

