# Luna four-question full-clean-context JIT prompt accuracy loop — Source Coverage, Version 1

Status: **passed before calls**

## Coverage rule

Every scored legal proposition and critical guard must map to exact candidate-
visible authority. Include operative text, definitions, exceptions, and needed
cross-references. Evaluator-only law cannot make a candidate item answerable.

## Proposition matrix

| Matter | Item or guard | Legal proposition | Candidate file | Exact unit | Complete? | Evaluator-only addition? | Disposition |
|---|---|---|---|---|---|---|---|
| W1C-DENIAL | 7 items; 4 guards | Regulation B adverse action, timing, reasons, records; FCRA adverse action and score disclosures | `jit-luna-four-question-full-clean-context-v1/full-clean-authority-v1.md` | Complete §§ 1002.2, 1002.9, 1002.12, Appendix C, 1681a, 1681g, 1681m, and §§ 1022.70-74 | Yes | No | Include |
| W1C-COUNTEROFFER | 6 items; 4 guards | Accepted counteroffer, independent FCRA branch, ordinary risk-based-pricing notice and exceptions | Same full clean bundle | Same complete sections | Yes | No | Include |
| RB-02 | 8 items; 2 guards | Notice timing, actual reasons, automation, records, and unused bureau stage | Same full clean bundle | Complete §§ 1002.2, 1002.9, 1002.12, Appendix C | Yes | No | Include |
| FCRA-AN-01 | 9 items; 4 guards | Permissible purpose, adverse-action notice, score fields, fifth enquiry factor, and records | Same full clean bundle | Complete §§ 1681a, 1681b, 1681g, and 1681m | Yes | No | Include |

## Candidate packet leakage check

- [x] No held-out answer.
- [x] No private required-issue checklist.
- [x] No private critical-error guard.
- [x] No teaching material is included.

## Gate

Status: **pass**

This is the exact full-clean bundle and exact 30 items and 14 guards used in
the completed full-clean run. All needed authority was present there. The
runner rechecks source hashes, material anchors, leakage, and source count
before every iteration. No item is excluded.
