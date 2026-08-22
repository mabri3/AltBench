# Wave 1C v3: Luna and Gemini Oracle V versus VALL — Source Coverage

Status: **pass**

## Coverage basis

This version changes only candidate model and presence of authored aids. It
uses the exact three questions, private controls, official authority, and VALL
packets frozen in Wave 1C v2. Wave 1B v5 passed both validators and final
independent legal review. That review found every question-material branch
covered and all eight quality categories at 2/2.

Both V and VALL receive identical official authority. VALL additionally
receives the exact routed aids. Therefore every item is answerable from V;
the aids are the isolated treatment.

| Matter | Regulation B authority | FCRA and Regulation V authority | Scored coverage | V and VALL identical? |
|---|---|---|---|---|
| W1C-DENIAL | § 1002.2(c); § 1002.9(a)-(b) and interpretations | A1-A10, A20, A24-A26 | Denial classification and timing; complete Regulation B and FCRA content; score block; reason/factor separation; combined document; controls | Yes |
| W1C-COUNTEROFFER | § 1002.2(c); § 1002.9(a) and counteroffer interpretations | A1-A21, A24-A29 as routed, excluding retired A23 | Accepted Regulation B result; independent FCRA branch; complete § 615(a) and score content; Regulation V trigger, exception, fallback content, and timing; controls | Yes |
| W1C-ACCOUNT | § 1002.2(c); § 1002.9(a)-(b) and interpretations | A1-A10, A20, A22, A24-A26 | Permissible purpose; account adverse action and timing; complete FCRA content; no-APR Regulation V boundary; combined document; controls | Yes |

The exact proposition and guard mapping remains in
`experiments/fcra-wave-1b-question-first-v5/source-coverage-v1.md`. The final
substantive review remains in
`experiments/fcra-wave-1b-question-first-v5/forward-run-v1/validation/authored-aids-review.md`.

## Candidate packet separation

- [x] V contains official authority only.
- [x] VALL contains the same authority plus candidate-visible teaching aids.
- [x] No candidate packet contains private required items or guards.
- [x] No candidate packet contains a held-out answer, prior candidate output,
  prior judgment, or prior result.
- [x] Teaching aids are labeled as aids, not authority.
- [x] Neither arm claims complete coverage of either law.

## Gate

Pass. Freeze must fail if a V official-authority packet is not the exact prefix
of its VALL packet, if a VALL packet differs from Wave 1C v2, if a Wave 1B gate
regresses, or if any candidate/evaluator separation check fails.
