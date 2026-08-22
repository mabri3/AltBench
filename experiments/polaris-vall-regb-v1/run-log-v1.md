# Polaris VALL Regulation B Comparison — Run Log, Version 1

Status: **complete with three degraded verifier cells**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-20 | design | 1 | User added VALL to the active Polaris raw test. | Registered as a matched extension so the frozen raw run remains unchanged. | N/A | `origin-v1.md`; `test-protocol-v1.md` | No |
| 2026-08-20 | source gate | 1 | Selected exact-hash reuse of four passed parent VALL packages. | 160/160 items and 20/20 guards represented by four prior 40/40 and 5/5 gates; hashes pending final freeze. | No if mismatch | `source-coverage-v1.md` | No |
| 2026-08-20 | raw-input gate | 1 | Verified exact stored Polaris raw answers. | 20/20 usable answers and hashes passed. | No | `polaris-raw-regb-v1/candidate-manifest-v1.jsonl` | No |
| 2026-08-20 | paired-judge probe | 1 | Ran the frozen two-candidate, eight-item schema. | Pass; both neutral labels returned. | No | `preflight/probe-v1.json` | No |
| 2026-08-20 | scheduling | 1 | Applied the user's prior direction to run Polaris while one Sol review runs. | One live-judge helper may score completed matters while the frozen two-slot candidate runner continues. | N/A | `execution-amendment-v1.md`; `run_live_judges_v1.py` | Scheduling only |
| 2026-08-20 | 40 frozen candidate stages | 49 total attempts | Ran all VALL verifier and revision stages with at most two Polaris calls. | 17 verifier answers; 3 final verifier failures; 20 final revision answers; 12 timed-out attempts across 9 stage cells | Frozen transient retry only | `candidate-manifest-v1.jsonl`; `run-v1/` | Degraded verifier path for RB-12, RB-15, RB-19 |
| 2026-08-20 | 20 paired judgments | 20 | Ran one blind paired Sol Medium score per completed matter. | 20/20 complete; no judge error | No | `judge-manifest-v1.jsonl`; `run-v1/` | No |
| 2026-08-20 | frozen analyzer | 1 | Computed scores, dimensions, transitions, contrasts, and resources. | Scores valid; machine status incorrectly said incomplete because it required 20 verifier answers | N/A | `analysis-v1.json` | Analyzer logic defect |
| 2026-08-20 | integrity correction | 1 | Applied the protocol's explicit degraded-verifier rule. | Status corrected to complete with degraded verifiers; no measured value changed | No | `correct_analysis_integrity_v1.py`; `analysis-v1.json` | Recorded post-run correction |
| 2026-08-20 | manual review | 1 | Reviewed all findings, item transitions, and guards; inspected key answers and RB-10 ledger. | VALL 86.31 vs Raw 64.36; 19/20 wins; RB-10 guard remains | No | `manual-review-v1.md`; `results-v1.md` | No |

## Deviations from frozen protocol

The post-freeze helper changes scheduling only. It calls the frozen judge
function and preserves all frozen inputs, labels, models, and score rules.
