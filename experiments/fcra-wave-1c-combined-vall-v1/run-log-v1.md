# Wave 1C: Combined Regulation B and FCRA VALL readiness smoke — Run Log, Version 1

Status: **failed setup; no hypothesis result**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-20 | SETUP-V2-LINT | 1 | Current authored-aid validation of old v2 package | Failed: missing `coverage-plan.json` | No | `fcra-wave-1b-legal-aids-v2/workspace-v2/validation/authored-aids-validation.json` | No |
| 2026-08-20 | SETUP-V4-LINT | 1 | Current authored-aid validation of v4 package | Failed: unresolved branch facts and invalid unknowns field | No | `fcra-wave-1b-question-first-v4/forward-run-v1/validation/authored-aids-validation.json` | No |
| 2026-08-20 | SETUP-V4-REVIEW | 1 | Audit stored independent legal review under current size rule | Failed: material omissions, false exclusion, missed cross-reference, and routing mismatch remain | No | `fcra-wave-1b-question-first-v4/forward-run-v1/validation/authored-aids-review.md` | No |
| 2026-08-20 | WAVE-1C-STOP | 1 | Apply frozen source and evaluator gate | Stopped before matter freeze, provider probe, candidate call, or judge call | No | `source-coverage-v1.md` | No |

## Deviations from frozen protocol

None. No failed input was repaired, no model was called, and no result was
pooled.
