# Wave 1C: Combined Regulation B and FCRA VALL readiness smoke — Source Coverage, Version 1

Status: **failed setup; no hypothesis result**

## Coverage rule

Every scored legal proposition and critical guard must map to exact candidate-
visible authority. Include operative text, definitions, exceptions, and needed
cross-references. Evaluator-only law cannot make a candidate item answerable.

## Proposition matrix

| Matter | Item or guard | Legal proposition | Candidate file | Exact unit | Complete? | Evaluator-only addition? | Disposition |
|---|---|---|---|---|---|---|---|
| Planned three-matter set | All items and guards | Three question-specific, cross-law item maps are required. | No current passing question-first package | Not available | No | No | Stop before matter freeze and calls. |
| v4 Q1 | Ordinary multiple-score content | The applicable score-selection rule must be present. | `experiments/fcra-wave-1b-question-first-v4/forward-run-v1/clean/ecfr-12-1022-73.txt` | 12 C.F.R. § 1022.73(d) | No | No | Material omission in independent review. |
| v4 Q1 | Numerical-score definition and enquiry factor | Incorporated score content and the fifth enquiry factor must be present. | `experiments/fcra-wave-1b-question-first-v4/forward-run-v1/clean/usc-15-1681g.txt` | 15 U.S.C. § 1681g(f)(2)(A), (9) | No | No | Missed limiting cross-reference. |
| v4 Q1 | Residential-collateral guard | Mortgage and non-mortgage paths cannot be selected while collateral is unknown. | `experiments/fcra-wave-1b-question-first-v4/forward-run-v1/clean/ecfr-12-1022-74.txt`; `experiments/fcra-wave-1b-question-first-v4/forward-run-v1/clean/usc-15-1681g.txt` | 12 C.F.R. § 1022.74(d); 15 U.S.C. § 1681g(g) | No | No | False exclusion; question not ready. |
| v4 Q1 | Adverse-action stop routing | The index and guide must load the same needed packet. | Candidate guide and packet index | PK2/PK3 | No | No | Routing mismatch can omit needed material. |
| v2 three matters | Current question-first plan | Every question must have hashes, resolved branch facts, atomic dispositions, matched contrasts, and indexed files. | `experiments/fcra-wave-1b-legal-aids-v2/workspace-v2/candidate/` | Required `coverage-plan.json` | No | No | Current lint reports missing artifact. |

## Candidate packet leakage check

- [x] No held-out answer found by the stored independent reviews.
- [x] No private required-issue checklist found in candidate aids.
- [x] No private critical-error guard found in candidate aids.
- [x] No question-specific conclusion found in teaching material.

## Gate

Status: **fail**

The v4 package has material source-coverage and routing failures after the
superseded complete-question size finding is removed. The v2 package cannot
substitute because it lacks the current question-first coverage plan. A new
Wave 1B package version must pass both validators and independent review before
a new Wave 1C setup version can freeze three scored matter maps.
