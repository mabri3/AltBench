# Wave 1C v2: Combined Regulation B and FCRA VALL smoke — Source Coverage, Version 1

Status: **pass**

## Coverage basis

The exact item and guard mapping is frozen in
`experiments/fcra-wave-1b-question-first-v5/source-coverage-v1.md`. Wave 1B v5
passes both public-build validators and final independent review. This Wave 1C
version generates one combined packet per question from those exact mappings.

| Matter | Regulation B authority | FCRA and Regulation V authority | Required aid packets | Complete? |
|---|---|---|---|---|
| W1C-DENIAL | § 1002.2(c); § 1002.9(a)-(b) and interpretations | A1-A10, A24-A25 | PK-DENIAL, PK-CROSS, PK-PERMISSIBLE plus frozen Regulation B aids | Yes |
| W1C-COUNTEROFFER | § 1002.2(c); § 1002.9(a) and counteroffer interpretations | A1-A21, A24-A25, A27-A29 as routed | PK-COUNTER-FCRA, PK-COUNTER, PK-COUNTER-EXCEPTIONS, PK-CROSS, PK-PERMISSIBLE plus frozen Regulation B aids | Yes |
| W1C-ACCOUNT | § 1002.2(c); § 1002.9(a)-(b) and interpretations | A1-A10, A22, A24-A26 | PK-ACCOUNT, PK-CROSS, PK-PERMISSIBLE plus frozen Regulation B aids | Yes |

## Leakage check

- [x] Candidate packets contain no evaluator checklist or critical guard.
- [x] Synthetic aids are labeled and do not contain held-out expected answers.
- [x] Official authority and teaching aids are visibly separate.
- [x] Every evaluator item maps to candidate-visible authority.
- [x] No full-law coverage claim.

## Gate

Pass. Any hash mismatch, validator regression, or review status change stops
the run before calls.
