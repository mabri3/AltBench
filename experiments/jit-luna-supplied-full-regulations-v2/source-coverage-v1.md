# Luna JIT with supplied full Regulation B, Regulation V, and FCRA texts — Source Coverage, Version 1

Status: **passed before calls**

## Candidate packet

| File | Characters | Words | Covered authority |
|---|---:|---:|---|
| `samples/RegbECOA.txt` | 544,928 | 83,896 | Complete supplied Regulation B text and interpretations, including §§ 1002.2, 1002.9, 1002.12, and Appendix C. |
| `samples/RegVFCRA.txt` | 259,572 | 41,009 | Complete supplied Regulation V text, including §§ 1022.70–1022.74 and appendices. |
| `samples/fair-credit-reporting-act-0918.txt` | 247,796 | 38,807 | Complete supplied September 2018 FCRA compendium, including §§ 603, 604, 609, and 615. |

Total source text: 1,052,296 characters and 163,712 words before bundle
headings, prompts, facts, drafts, schemas, or outputs.

## Proposition matrix

| Matter | Items and guards | Candidate-visible authority | Complete? | Disposition |
|---|---|---|---|---|
| W1C-DENIAL | Regulation B classification, timing, reasons, combination, and records | `RegbECOA.txt`: §§ 1002.2, 1002.9, 1002.12, Appendix C and interpretations | Yes | Include |
| W1C-DENIAL | FCRA report notice, score fields, fifth inquiry factor | FCRA file: §§ 603(k), 609(f), 615(a); Regulation B Appendix C | Yes | Include |
| W1C-COUNTEROFFER | Accepted counteroffer and action-taken notice | `RegbECOA.txt`: §§ 1002.2(c), 1002.9 | Yes | Include |
| W1C-COUNTEROFFER | Independent FCRA adverse-action branch and § 615(a) duty | FCRA file: §§ 603(k)(1)(B)(iv), 615(a) | Yes | Include |
| W1C-COUNTEROFFER | Regulation V risk-based-pricing coverage, timing, content, and exceptions | `RegVFCRA.txt`: §§ 1022.70–1022.74 | Yes | Include |
| RB-02 | All eight Regulation B items and two guards | `RegbECOA.txt`: §§ 1002.2, 1002.9, 1002.12 and interpretations | Yes | Include |
| FCRA-AN-01 | Permissible purpose and use restrictions | FCRA file: § 604(a)(3)(A), (f) | Yes | Include |
| FCRA-AN-01 | Adverse-action definition and § 615(a) notice | FCRA file: §§ 603(k), 615(a) | Yes | Include |
| FCRA-AN-01 | Score fields and fifth-inquiry rule | FCRA file: § 609(f)(1), (2), and (9) | Yes | Include |

## Candidate/evaluator separation

- [x] No held-out answer in the candidate packet.
- [x] No private required-item checklist in the candidate packet.
- [x] No private critical-error guard in the candidate packet.
- [x] No question-specific teaching conclusion in the candidate packet.
- [x] Every scored legal proposition maps to candidate-visible text.

## Gate

Pass. Version 2 repairs the version 1 missing-input defect without reducing or
curating any of the three supplied texts. All 30 required items and 14 guards
are source-supported for the exact four-question evaluation universe.
