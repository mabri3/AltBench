# Polaris Raw Regulation B Baseline — Source Coverage, Version 1

Status: **reviewed raw-baseline exception; evaluator coverage inherited**

## Coverage rule

The user expressly requested no packet. Polaris receives no legal authority.
This experiment therefore measures raw model knowledge, not source-grounded
performance. Exact oracle authority and eight-item controls are evaluator-only.
This follows the stored Sol Light and Gemma raw-baseline method. The score must
not be interpreted as proof that candidate-visible sources were sufficient.

## Proposition matrix

| Matter | Item or guard | Legal proposition | Candidate file | Exact unit | Complete? | Evaluator-only addition? | Disposition |
|---|---|---|---|---|---|---|---|
| RB-01–RB-05 | 40 items and guards | Frozen Regulation B controls | None by treatment | Parent oracle files in `answerable-now-verifier-aids-transfer-v1` | Evaluator complete | Yes | Include as raw baseline only. |
| RB-06–RB-10 | 40 items and guards | Frozen Regulation B controls | None by treatment | Parent oracle files in `oracle-five-arm-consistency-v1` | Evaluator complete | Yes | Include as raw baseline only. |
| RB-12/RB-14/RB-15/RB-18/RB-19 | 40 items and guards | Frozen Regulation B controls | None by treatment | Parent oracle files in `oracle-vrp-replication-v1` | Evaluator complete | Yes | Include as raw baseline only. |
| RB-21–RB-25 | 40 items and guards | Frozen Regulation B controls | None by treatment | Parent oracle files in `oracle-vrp-stability-replication-v1` | Evaluator complete | Yes | Include as raw baseline only. |

## Candidate packet leakage check

- [x] No held-out answer.
- [x] No private required-issue checklist.
- [x] No private critical-error guard.
- [x] No question-specific conclusion or teaching material.
- [x] Candidate message contains only the core prompt and normalized matter.

## Gate

Status: **pass for a raw no-packet baseline only**

All 160 items have exact evaluator authority inherited by hash. Candidate
source coverage is intentionally zero. Do not compare source-support scores
with a packet condition as if candidate access were held constant.
