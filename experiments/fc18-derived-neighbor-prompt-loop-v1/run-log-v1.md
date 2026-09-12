# FC-18 Derived-Neighbor Prompt Loop — Run Log, Version 1

Status: **not run**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-23 | iteration-4-setup | 1 | Local run command before freeze creation | Failed before preflight and before any model call because the preceding diagnostic `diff` returned status 1 and stopped the `&&` command before `prepare`; `run` then found no `iterations/004/freeze-manifest-v1.json`. | yes; create the planned freeze and run once | `FileNotFoundError: .../iterations/004/freeze-manifest-v1.json` | No protocol input or model call changed. |
| 2026-08-23 | adaptive-iterations-1-9 | 1 | Nine adaptive iterations | 108 logical calls completed: 72 Luna map/revision calls and 36 Sol judgments. No model retry or missing answer. Iterations 7, 8, and 9 passed consecutively with the exact same prompt hashes. | no | `iterations/001/` through `iterations/009/`; `iteration-summary-v1.jsonl` | No model-call deviation. |
| 2026-08-23 | heldout-v1 | 1 | Frozen held-out run after adaptive stop | Six logical calls completed. FC18-N4 passed. FC18-N5 failed with accuracy 86, two material errors, one material omission, and guard FC18-N5-G1 breached. | no | `heldout-v1/analysis-v1.json` | No. Held-out failure did not reopen training. |

## Deviations from frozen protocol

The iteration-4 local setup error occurred before preflight and before a model
call. The unchanged planned freeze then passed and ran once. It does not change
the causal inputs or score evidence.
