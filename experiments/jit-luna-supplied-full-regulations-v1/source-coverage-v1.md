# Luna JIT with supplied full Regulation B and Regulation V texts — Source Coverage, Version 1

Status: **failed before calls**

## Candidate packet

| File | Size | Coverage found |
|---|---:|---|
| `samples/RegbECOA.txt` | 544,928 characters; 83,896 words | Regulation B, including §§ 1002.2, 1002.9, 1002.12, Appendix C, and official interpretations. |
| `samples/RegVFCRA.txt` | 259,572 characters; 41,009 words | Regulation V, including §§ 1022.70–1022.74 and appendices. It references FCRA statutory sections but does not reproduce their operative text. |

Combined active source context would be 804,500 characters and 124,905 words,
before question, facts, prompts, draft, schema, or model output.

## Proposition matrix

| Matter | Scored proposition | Exact candidate-visible unit | Complete? | Disposition |
|---|---|---|---|---|
| W1C-DENIAL | Regulation B classification, timing, reasons, combination, and records | `RegbECOA.txt`, §§ 1002.2, 1002.9, 1002.12, Appendix C and interpretations | Yes | Eligible |
| W1C-DENIAL | FCRA report-based notice and score disclosures | Only cross-references and model-form fragments; operative §§ 1681g(f) and 1681m(a) absent | No | Ineligible |
| W1C-COUNTEROFFER | Regulation B accepted-counteroffer result and action-taken notice | `RegbECOA.txt`, §§ 1002.2 and 1002.9 | Yes | Eligible |
| W1C-COUNTEROFFER | Regulation V coverage, timing, content, and exceptions | `RegVFCRA.txt`, §§ 1022.70–1022.74 | Yes | Eligible |
| W1C-COUNTEROFFER | Independent FCRA adverse-action definition and § 615(a) duty | Regulation V references §§ 1681a(k) and 1681m but omits the operative alternatives and notice rule | No | Ineligible |
| RB-02 | All eight Regulation B items and two guards | `RegbECOA.txt`, §§ 1002.2, 1002.9, 1002.12 and interpretations | Yes | Eligible |
| FCRA-AN-01 | Permissible purpose and use limits | Operative § 1681b(a)(3)(A) and (f) absent | No | Ineligible |
| FCRA-AN-01 | Adverse-action definition and § 615(a) notice | Operative §§ 1681a(k) and 1681m(a) absent | No | Ineligible |
| FCRA-AN-01 | Score fields and fifth-inquiry rule | Regulation V contains similar score-disclosure text, but operative § 1681g(f) for this scored duty is absent | No | Ineligible |

## Leakage check

- [x] No held-out answer found.
- [x] No private required-item checklist found.
- [x] No private critical-error guard found.
- [x] No question-specific teaching conclusion found.

## Gate

Fail. Three matters contain one or more scored FCRA propositions that are not
supported by candidate-visible operative authority. The judge would receive
private rules that the candidate packet does not supply. Running this version
could not distinguish context-size burden from missing-input failure.
