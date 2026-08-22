# Polaris VALL Regulation B Comparison — Source Coverage, Version 1

Status: **pass by exact-hash reuse; final freeze must verify every hash**

## Coverage rule

Every scored item and critical guard must be supported by candidate-visible
current authority. Evaluator controls remain private. This extension reuses
the exact previously reviewed VALL packages and does not create new law.

## Reused coverage matrix

| Matters | Parent experiment | Items | Guards | Prior gate |
|---|---|---:|---:|---|
| RB-01–RB-05 | `answerable-now-verifier-aids-transfer-v1` | 40/40 | 5/5 | Independent legal-material review passed before calls. |
| RB-06–RB-10 | `oracle-five-arm-consistency-v1` | 40/40 | 5/5 | Deterministic validation and independent attempt 2 passed. |
| RB-12, 14, 15, 18, 19 | `oracle-vrp-replication-v1` | 40/40 | 5/5 | Deterministic validation and independent attempt 8 passed. |
| RB-21–RB-25 | `oracle-vrp-stability-replication-v1` | 40/40 | 5/5 | Deterministic validation and independent attempt 4 passed. |

For each matter, candidate-visible material is the parent `doses.oracle`
question file plus the parent `rules`, `casebook`, and `playbook` files. The
freeze records every exact path and hash. The evaluator uses the same oracle
authority plus private checklist and guard from the frozen raw-run manifest.

## Candidate packet leakage check

- [x] No held-out answer.
- [x] No private required-item checklist.
- [x] No private critical guard.
- [x] No score, label map, or judge output.
- [x] Prior independent reviews found no question-specific conclusion leakage
  in the final frozen teaching aids.

## Gate

Pass only if all parent freeze records still have `status: frozen`, every
authority, aid, prompt, and review-record hash matches, all 160 checklist items
remain present, and the VALL candidate message is separate from evaluator
controls. Any mismatch stops the run before a candidate call.

