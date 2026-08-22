# JIT revision v16 answerable-rest model transfer — Source Coverage, Version 1

Status: **passed before calls**

## Coverage rule

Every scored proposition and guard maps to exact candidate-visible official
authority. Candidate and judge use the same exact packet. The judge alone gets
the private items and guards after candidate answers freeze.

## Proposition matrix

| Matter | Items or guards | Proposition | Candidate file | Exact authority units | Complete? |
|---|---|---|---|---|---|
| W1C-DENIAL | Items 1-2; guards 1,4 | Regulation B adverse action, 30-day completion trigger, content, actual reasons, and reason/score separation | `packets/W1C-DENIAL.md` | Regulation B §§ 1002.2(c), 1002.9(a)-(b), comments 9(b)(1)-4 and 9(b)(2)-1 to -9 | Yes |
| W1C-DENIAL | Items 3-5; guards 2-3 | FCRA § 615(a), CRA disclosures, free-report/dispute rights, score fields, and fifth enquiries factor | same | 15 U.S.C. §§ 1681m(a), 1681g(f)(1), (2), (9) | Yes |
| W1C-DENIAL | Items 6-7 | Combined-document limits and release, delivery, and record controls | same | Comment 9(b)(2)-9 and the operative notice provisions above | Yes |
| W1C-COUNTEROFFER | Item 1; guard 1 | Accepted counteroffer is Regulation B approval/action taken | `packets/W1C-COUNTEROFFER.md` | Regulation B § 1002.2(c)(1)(i), comment 9(a)(1)-6 | Yes |
| W1C-COUNTEROFFER | Item 2; guard 2 | Independent FCRA adverse-action branch for adverse offered terms | same | 15 U.S.C. §§ 1681a(k)(1)(B)(iv), 1681m(a) | Yes |
| W1C-COUNTEROFFER | Items 3-5; guards 3-4 | Standard risk-based-pricing rule, specific-terms exception, content, score block, and timing | same | 12 C.F.R. §§ 1022.72, 1022.73, 1022.74(a), (d)-(f) | Yes |
| W1C-COUNTEROFFER | Item 6 | Acceptance, comparison, notice, delivery, and retention controls | same | Operative Regulation B, FCRA, and Regulation V units above | Yes |
| RB-02 | Items 1-4,6; guards 1-2 | No unused bureau-stage duty; actual cash-flow reasons; no generic source labels | `packets/RB-02.md` | Regulation B § 1002.9(b)(2), comments 9(b)(1)-1 to -4 and 9(b)(2)-1 to -9 | Yes |
| RB-02 | Items 5,7-8 | 30-day completed-application duty, written content, records, and closed facts | same | Regulation B §§ 1002.9(a)-(b), 1002.12 | Yes |
| FCRA-AN-01 | Items 1-5; guards 2-4 | Credit-application permissible purpose and complete § 615(a) duties without Regulation B or invented deadline | `packets/FCRA-AN-01.md` | 15 U.S.C. §§ 1681b(a)(3)(A), 1681m(a) | Yes |
| FCRA-AN-01 | Items 6-7; guard 1 | Used-score fields and fifth enquiries factor | same | 15 U.S.C. § 1681g(f)(1), (2), (9) | Yes |
| FCRA-AN-01 | Items 8-9 | Immediate-release and access, causation, content, delivery, and timestamp records | same | Operative FCRA units above; no numeric § 615(a) delivery period supplied | Yes |

## Candidate packet leakage and boundary check

- [x] No held-out answer.
- [x] No private required-item checklist.
- [x] No private critical guard.
- [x] No question-specific guide or conclusion.
- [x] Candidate and judge packet bytes match per matter.
- [x] `RB-02` remains Regulation B only.
- [x] `FCRA-AN-01` remains FCRA only.

## Gate

Status: **pass**

These exact four packets and evaluator items passed the clean isolated-guide v2
source gate. This experiment rechecked every included item and guard against
the operative units above. No evaluator-only law is needed.
