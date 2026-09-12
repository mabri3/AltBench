# Wave 1C Compact Evaluator Package Judge Test — Run Log, Version 1

Status: **complete**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-22 | design | 1 | User authorized four-matter representative-sample test and Sol High package builder. | Accepted. | No | `origin-v1.md` | No |
| 2026-08-22 | package-builder | 1 | Dispatched one Codex `gpt-5.6-sol` High agent with ownership limited to four evaluator-package files. | Running. | If no deliverable | `evaluator-packages/` | No |
| 2026-08-22 | package-builder | 1 | Sol High completed four packages; coordinator confirmed exact ownership, 30 item indexes, 14 guard indexes, source-ID membership, heading order, reference lengths, and no identity leakage. | Passed. | No | `evaluator-packages/`, `source-coverage-v1.md` | No |
| 2026-08-22 | no-call-preflight | 1 | Prepared exact hashes and validated packages, stored answers, schedules, headings, indexes, reference lengths, and leakage rules. | Passed; 24 judgments authorized to start. | No | `freeze-manifest-v1.json` | No |
| 2026-08-22 | all 24 judge cells | 1 | Ran full authority, compact key, and compact-reference conditions twice on four matters. | 24/24 complete on attempt 1; no failure or retry. | No | `run-v1/`, `judge-manifest-sol-v1.jsonl` | No |
| 2026-08-22 | frozen analyzer | 1 | Calculated control agreement, repeatability, absolute score descriptions, and resource measures. | Complete. | No | `analysis-v1.json` | No |
| 2026-08-22 | manual adjudication | 1 | Reviewed every material and structural disagreement against stored answers and frozen sources. | Compact key does not advance; reference does not advance. | No | `adjudication-v1.json`, `adjudication-analysis-v1.json`, `manual-review-v1.md`, `results-v1.md` | No |

## Deviations from frozen protocol

No execution deviation. One record-design defect was found after the run:
`README.md` was included in the frozen hash set even though its status is
normally mutable. It remains unchanged. This has no effect on judge inputs or
results.
