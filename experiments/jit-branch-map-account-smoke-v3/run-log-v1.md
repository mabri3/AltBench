# JIT prompt-change account rerun — Run Log, Version 1

Status: **not run**

| Time | Call | Attempt | Outcome | Artifact | Deviation |
|---|---|---:|---|---|---|
| 2026-08-21 | no-call preflight | 0 | Passed prompt-only, input, schema, isolation, source, model, call-count, registration, and output-path gates. | `freeze-manifest-v1.json` | No |
| 2026-08-21 | JIT map | 1 | Non-empty parsed reference-valid map; `54,658.797` ms. | `run-v1/luna/W1C-ACCOUNT/map/attempt-1/` | No |
| 2026-08-21 | JIT revision | 1 | Non-empty schema-valid final; 389 words; `18,342.851` ms. | `run-v1/luna/W1C-ACCOUNT/exact/jit/revision/attempt-1/` | No |
| 2026-08-21 | manual review | 0 | Map passed 6/7 items fully and 6/6 guards; final lost permissible purpose and passed 3/4 answer guards. | `manual-review-v1.md` | No |

No deviations.
