# Two-View Authority Reconciliation V1 — Run Log, Version 1

Status: **complete**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-25 | static preflight | — | Compile runner; verify 16 reusable views, label balance, sources, JSON, and counts | Passed | — | Static checks | No |
| 2026-08-25 | frozen preflight | — | Verify all frozen hashes and candidate/private separation | Passed: 4 models × 2 families; no judge calls | — | `run_reconciliation_v1.py preflight` | No |
| 2026-08-25 | 8 reconciliation cells | 1 | Same-model two-view reconciliation | 8 usable answers; 0 technical errors | No quality retry | `reconciliation-manifest-v1.jsonl`; `run-v1/` | No |
| 2026-08-25 | categorical review | — | Compare reconciliation with frozen full, fresh, and private oracles | 6/8 correct; 0 repairs; 1 regression | — | `analysis-v1.json` | No |
| 2026-08-25 | rationale and source review | — | Review all legal applications, forks, controls, and quotes | All controls correct; 0 forks; 7/8 exact quote sets | — | `manual-review-v1.md` | No |

## Deviations from frozen protocol

None.
