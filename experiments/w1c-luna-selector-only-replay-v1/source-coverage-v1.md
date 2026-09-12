# W1C Luna Selector-Only Replay V1 — Source Coverage, Version 1

Status: **pass before calls**

## Coverage rule

This probe scores exact answer selection, not new item generation. Each
selector must see the same complete clean official authority that supported
the prior paired judgment. The frozen target must be supported by both the
prior blind judgment and complete manual source review.

## Selection matrix

| Matter | Decisive distinction | Candidate authority | Prior target | Complete? |
|---|---|---|---|---|
| W1C-DENIAL | Fixed report causation makes section 615(a) apply; do not reopen the fact or add a release hold. | `fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-DENIAL.md` | control | yes |
| W1C-COUNTEROFFER | Regulation B acceptance does not decide the separate FCRA consumer-interest branch; report-caused worse terms require section 615(a). | `fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-COUNTEROFFER.md` | Statement A | yes |
| W1C-ACCOUNT | Account review uses § 1681b(a)(3)(A), not § 1681b(a)(3)(F)(ii); supplied Regulation B authority does not add an electronic-delivery rule. | `fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-ACCOUNT.md` | control | yes |

The underlying item-by-item mappings are frozen in
`experiments/fcra-wave-1c-independent-law-verifier-v1/source-coverage-v1.md`.
The prior manual review confirms every pair direction and identifies the exact
treatment-caused errors.

## Separation and leakage

- The selector sees no prior score, winner, condition name, item checklist,
  guard, judge rationale, manual finding, or reference answer.
- Candidate A and B are exact stored public candidate answers.
- Only question, fixed facts, complete clean official authority, and the two
  answer texts enter the selector context.
- No teaching aid or verifier ledger enters the selector context.

## Gate

Pass. All three decisive distinctions are supported by candidate-visible
official authority, and the selector receives no evaluator-only legal rule.

