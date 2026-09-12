# Sol Medium Influence From Luna Review Memo V1 — Source Coverage, Version 1

Status: **pass**

## Coverage rule

Every scored legal proposition and critical guard must map to exact candidate-
visible authority. Include operative text, definitions, exceptions, and needed
cross-references. Evaluator-only law cannot make a candidate item answerable.

## Proposition matrix

| Matter | Item or guard | Legal proposition | Candidate file | Exact unit | Complete? | Evaluator-only addition? | Disposition |
|---|---|---|---|---|---|---|---|
| All 40 cells | Authority, facts, and required items | `schedule-v1.json` | Exact prefix before historical `CANDIDATES` section, with SHA-256 recorded per cell | Yes | Private to judge by design | Pass |
| All 40 cells | Candidate answers | `schedule-v1.json` | Two exact answer bytes and hashes per cell | Yes | No | Pass |
| Luna-memo condition | Luna review | `schedule-v1.json` | Exact stored selection and reasoning, marked non-authoritative | N/A | Experimental treatment | Pass |

## Candidate packet leakage check

- [x] No answer or historical score is leaked beyond the two compared answers.
- [x] Private required items are supplied only to the Sol judge, as in the
  historical evaluation.
- [x] Existing critical-guard status is preserved in both arms.
- [x] The Luna memo is the only new treatment input.

## Gate

Status: **pass**. `preflight-v1.json` validates all package and answer hashes,
the 20/20 group balance, Luna-label balance, condition-order balance, and the
absence of prior-score or prior-memo leakage in the baseline package.
