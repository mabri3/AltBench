# Sol High Branch-Admission Prompt Ablation — Run Log, Version 1

Status: **complete; 30/30 calls**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-23 | setup:design | 1 | standard record created | Complete | No | New experiment folder. | No |
| 2026-08-23 | setup:construction-review | 1 | six diffs and resolved prompts reviewed | Pass | No | `construction-review-v1/` | No |
| 2026-08-23 | setup:no-call-preflight | 1 | models, schemas, separation, labels, paths, and counts checked | Pass | No | Zero model calls; 30 expected. | No |
| 2026-08-23 | graph wave | 1 | 12 fresh Sol High maps | 12 complete and schema-valid | No | `candidate-manifest-v1.jsonl` and `run-v1/sol-high-map/` | No |
| 2026-08-23 | final wave | 1 | 12 fresh Luna Medium finals | 12 non-empty answers | No | `candidate-manifest-v1.jsonl` and `run-v1/luna-final/` | No |
| 2026-08-23 | candidate freeze | 1 | 24 candidate outputs hashed | Pass | No | `candidate-output-freeze-v1.json` | No |
| 2026-08-23 | judge wave | 1 | 6 blind Sol Medium paired judgments | 6 complete and normalized | No | `judge-manifest-sol-v1.jsonl` and `run-v1/judge/` | No |
| 2026-08-23 | analysis and reconciliation | 1 | score analysis and complete manual review | Hypothesis falsified; current observed leader | No | `analysis-v1.json`, `analysis-reconciliation-v1.json`, `manual-review-v1.md`, `results-v1.md` | No |

## Deviations from frozen protocol

None.
