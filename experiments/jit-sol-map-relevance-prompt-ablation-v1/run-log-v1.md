# Sol High Graph-Relevance Prompt Ablation — Run Log, Version 1

Status: **complete**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-23 | no-call launch | 1 | Plain `python3` preflight launch | Failed before package import; no model call | Not applicable | `ModuleNotFoundError: altbench` | No; reran with repository `uv` environment |
| 2026-08-23 | preflight | 1 | Freeze and validate exact inputs | Passed | No | `preflight-v1.json` | No |
| 2026-08-23 | 12 Sol High map calls | 1 each | Generate both fresh map arms | 12 usable schema-valid maps | No | `candidate-manifest-v1.jsonl`; `run-v1/sol-high-map/` | No |
| 2026-08-23 | 12 Luna Medium final calls | 1 each | Generate one final from each fresh map | 12 usable answers | No | `candidate-manifest-v1.jsonl`; `run-v1/luna-final/` | No |
| 2026-08-23 | 6 Sol Medium paired judgments | 1 each | Blind paired scoring | 6 valid judgments | No | `judge-manifest-sol-v1.jsonl`; `run-v1/judge/` | No |
| 2026-08-23 | frozen analysis | 1 | Compute dimensions, colors, transitions, and resources | Complete | No | `analysis-v1.json`; `dimension-scores-v1.md` | No |

## Deviations from frozen protocol

None. The plain-Python launch failure happened before freeze execution and
before any model call. The repository `uv` environment then ran the frozen
protocol without changing an input. All 30 model calls completed on attempt 1.
