# Wave 1B: Offline FCRA corpus skill — Source Coverage, Version 1

Status: **passed before run**

## Coverage rule

Every scored legal proposition and critical guard must map to exact candidate-
visible authority. Include operative text, definitions, exceptions, and needed
cross-references. Evaluator-only law cannot make a candidate item answerable.

## Proposition matrix

| Matter | Item or guard | Legal proposition | Candidate file | Exact unit | Complete? | Evaluator-only addition? | Disposition |
|---|---|---|---|---|---|---|---|
| Denial based partly on report | Definitions, permissible purpose, and notice | 15 U.S.C. §§ 1681a, 1681b, 1681m | `usc-15-1681a.txt`, `usc-15-1681b.txt`, `usc-15-1681m.txt` | Stored anchors in `rules.json` | Yes | No | included |
| Counteroffer / less-favorable terms | Trigger, content, and exception | 12 CFR §§ 1022.72–.74 | `ecfr-12-1022-72.txt` through `ecfr-12-1022-74.txt` | Stored anchors in `rules.json` | Yes | No | included |
| Existing account action | Account review and exception | 12 CFR §§ 1022.72–.74 | `ecfr-12-1022-72.txt` through `ecfr-12-1022-74.txt` | Stored anchors in `rules.json` | Yes | No | included |
| Regulatory examples | Specific terms and joint consumers | 12 CFR §§ 1022.74–.75 | `ecfr-12-1022-74.txt`, `ecfr-12-1022-75.txt` | Stored anchors in `casebook.json` | Yes | No | included |

## Candidate packet leakage check

- [x] No held-out answer.
- [x] No private required-issue checklist.
- [x] No private critical-error guard.
- [x] No question-specific conclusion in teaching material.

## Gate

Status: **pass.** This is a corpus-only gate. It includes the three named Wave 1C issue families, but no expected answer or evaluator-only rule.
