# Sol High Map to Luna Medium Final Adherence — Run Log, Version 1

Status: **complete**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-23 | no-call preflight | 0 | Freeze and validate | Pass: six cells, exact map/final prompts, source coverage, private separation, models, schemas, balanced labels, and 24-call count. | No | `preflight-v1.json` | No |
| 2026-08-23 | Sol High map wave | 1 | Six map calls | 6/6 complete and schema-valid. | No | `candidate-manifest-v1.jsonl`; `run-v1/sol-high-map/` | No |
| 2026-08-23 | Luna control final wave | 1 | Six stored-Luna-map finals | 6/6 usable answers. | No | `candidate-manifest-v1.jsonl`; `run-v1/luna-final/luna_map/` | No |
| 2026-08-23 | Luna treatment final wave | 1 | Six fresh-Sol-map finals | 6/6 usable answers. | No | `candidate-manifest-v1.jsonl`; `run-v1/luna-final/sol_map/` | No |
| 2026-08-23 | Blind paired judge wave | 1 | Six Sol Medium judgments | 6/6 complete. | No | `judge-manifest-sol-v1.jsonl`; `run-v1/judge/` | No |
| 2026-08-23 | Frozen analyzer | 0 | Compute scores and initial hypothesis flag | Scores valid; automatic safety flag later found too permissive. | No | `analysis-v1.json` | No |
| 2026-08-23 | Complete manual review | 0 | Review all maps, finals, judgments, items, and guards | Observed leader confirmed; one treatment-caused counteroffer map error. | No | `manual-review-v1.md`; `analysis-reconciliation-v1.json` | No |

## Deviations from frozen protocol

None. All 24 calls completed on attempt 1. The post-run reconciliation corrects
an analyzer classification rule; it changes no candidate output, judgment, or
score and is not a protocol deviation.
