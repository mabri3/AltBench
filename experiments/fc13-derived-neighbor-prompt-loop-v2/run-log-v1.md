# FC-13 Corrected Derived-Neighbor Prompt Loop — Run Log, Version 1

Status: **complete**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-23 | setup-correction-v2 | 1 | Correct version 1 seed contradiction before the new loop | Added the missing fixed fact that support chat was not an address provided by the furnisher and shown on the consumer report. Preserved version 1 unchanged. | n/a | `origin-v1.md`; `input/seed-config-v1.json` | Authorized new experiment version. Legal review remains pending. |
| 2026-08-23 | adaptive-iterations-1-12 | 1 | First 12 completed adaptive iterations | 144 logical calls completed on attempt 1. The stop rule did not pass. | no | `iterations/001/` through `iterations/012/` | No. |
| 2026-08-23 | iteration-013-preflight | 1 | Exact prompt repeat after failed iteration 12 | Preflight failed `one_change_or_repeat` because the prompt did not change and iteration 12 had not passed. No model call ran. | no retry of frozen iteration 13 | `iterations/013/preflight-v1.json` | Preserved failed setup; iteration 13 is not a completed adaptive iteration. |
| 2026-08-23 | adaptive-iterations-14-25 | 1 | Continue with versioned prompt changes, then exact leader repetitions | 144 logical calls completed on attempt 1. Iterations 23, 24, and 25 passed with identical prompt hashes. | no | `iterations/014/` through `iterations/025/`; `iteration-summary-v1.jsonl` | Iteration numbering retains the failed preflight gap. |
| 2026-08-23 | heldout-v1 | 1 | Frozen held-out run after adaptive stop | Six logical calls completed. FC13-N4 failed at 72 accuracy with three material errors and guard FC13-N4-G2 breached. FC13-N5 passed at 99 accuracy. | no | `heldout-v1/analysis-v1.json` | No. Held-out failure did not reopen training. |

## Deviations from frozen protocol

Version 2 is the authorized setup correction. Iteration 13 failed before model
calls and remains excluded from completed-iteration counts. No weak answer was
retried or replaced. The held-out failure did not change the frozen prompt.
