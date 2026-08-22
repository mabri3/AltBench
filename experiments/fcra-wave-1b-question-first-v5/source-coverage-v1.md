# Wave 1B v5: Three-family question-first legal-aids build — Source Coverage, Version 1

Status: **pass; evaluator-only coverage finalized after independent issue map**

## Coverage rule

Every scored legal proposition and critical guard maps to exact authority that
will be visible to the Wave 1C candidate. The new package supplies bounded
FCRA and Regulation V authority. The separate frozen Regulation B files supply
Regulation B authority. Evaluator controls add no law that is absent from that
combined candidate context.

## Exact candidate-visible source sets

- FCRA and Regulation V authority: `forward-run-v1/candidate/authority-map.json`
  and the exact selected `forward-run-v1/clean/` source files.
- FCRA and Regulation V aids: `forward-run-v1/candidate/`.
- Regulation B authority: `samples/regulation-b-1002-2.txt` and
  `samples/regulation-b-1002-9.txt`.
- Regulation B aids: `experiments/reg-b-casebook/matched-rule-summary-v2.md`,
  `casebook-v2.md`, and `adverse-action-playbook-v2.md`.

## Proposition matrix

| Matter | Required item or guard | Exact candidate-visible authority | Candidate aid and packet | Complete? | Evaluator-only addition? |
|---|---|---|---|---|---|
| W1C-DENIAL | Credit-application permissible purpose | A24-A25: 15 U.S.C. § 1681b(a), (a)(3)(A) | R8; C14-C15; P5; PK-PERMISSIBLE | Yes | No |
| W1C-DENIAL | Completed-application denial and 30-day action notice | `samples/regulation-b-1002-2.txt`, § 1002.2(c)(1)(i); `samples/regulation-b-1002-9.txt`, § 1002.9(a)(1)(i) and comment 9(a)(1)-1 | Frozen Regulation B summary, casebook, and playbook | Yes | No |
| W1C-DENIAL | Regulation B notice content and actual principal reasons | `samples/regulation-b-1002-9.txt`, § 1002.9(a)(2), (b)(1)-(2), comments 9(b)(2)-1 through -9 | Frozen Regulation B summary and playbook §§ 4-5 | Yes | No |
| W1C-DENIAL | Report-caused FCRA adverse action and complete § 615(a) content | A1-A6: 15 U.S.C. §§ 1681a(k)(1), 1681m(a)(1)-(4) | R1-R2; C1-C2; P1; PK-DENIAL | Yes | No |
| W1C-DENIAL | Used numerical score, range, date, provider, factors, and fifth enquiries factor | A4, A7-A10: 15 U.S.C. §§ 1681m(a)(2), 1681g(f)(1)(B)-(E), (2), (9) | R2; C3-C4; P1; PK-DENIAL | Yes | No |
| W1C-DENIAL | Keep principal reasons and score factors separate; one complete document permitted | `samples/regulation-b-1002-9.txt`, comment 9(b)(2)-9; A4, A7-A10 | R2, R7; P4; PK-CROSS plus frozen Regulation B aids | Yes | No |
| W1C-COUNTEROFFER | Credit-application permissible purpose | A24-A25: 15 U.S.C. § 1681b(a), (a)(3)(A) | R8; C14-C15; P5; PK-PERMISSIBLE | Yes | No |
| W1C-COUNTEROFFER | Express acceptance is Regulation B approval/action taken, not later adverse action on the original request | `samples/regulation-b-1002-2.txt`, § 1002.2(c)(1)(i) and comment 2(c)(2)(v)-1; `samples/regulation-b-1002-9.txt`, § 1002.9(a)(1)(i), (iv) and comments 9(a)(1)-5 through -6 | Frozen Regulation B summary §§ 71-101 and playbook § 3 | Yes | No |
| W1C-COUNTEROFFER | Accepted report-caused worse offer is additional FCRA adverse action | A1-A3: 15 U.S.C. §§ 1681a(k)(1)(A)-(B), (B)(iv), 1681m(a)(1) | R1, R7; C5, C7, C18; P2, P4; PK-COUNTER-FCRA, PK-CROSS | Yes | No |
| W1C-COUNTEROFFER | Complete § 615(a) and used-score content | A4-A10: 15 U.S.C. §§ 1681m(a)(2)-(4), 1681g(f) | R2; P2, P4; PK-COUNTER-FCRA | Yes | No |
| W1C-COUNTEROFFER | Regulation V trigger for materially less favorable closed-end APR | A11-A14: 12 C.F.R. §§ 1022.70(a)(1), 1022.71(n)(2), (o), 1022.72(a) | R3; C5-C6, C18; P2; PK-COUNTER | Yes | No |
| W1C-COUNTEROFFER | Actual § 615(a) delivery invokes the Regulation V exception | A20: 12 C.F.R. § 1022.74(b) | R5, R7; C19; P2, P4; PK-COUNTER-EXCEPTIONS, PK-CROSS | Yes | No |
| W1C-COUNTEROFFER | Fallback standard notice content, form, and pre-consummation timing | A15-A18: 12 C.F.R. § 1022.73(a)(1), (b)(1), (c)(1)(i) | R4; C5, C9; P2; PK-COUNTER | Yes | No |
| W1C-COUNTEROFFER | Requested-specific-terms and unavailable disclosure-program branches | A19, A21, A27-A29: 12 C.F.R. § 1022.74(a)(1), (e)(1)-(3) | R5; C6, C8; P2; PK-COUNTER-EXCEPTIONS | Yes | No |
| W1C-ACCOUNT | Account-review permissible purpose and continued-terms cross-reference | A24-A26: 15 U.S.C. § 1681b(a), (a)(3)(A), (a)(3)(F)(ii) | R8; C16-C17; P5; PK-PERMISSIBLE | Yes | No |
| W1C-ACCOUNT | Non-class-wide line decrease is Regulation B adverse action; 30 days after action | `samples/regulation-b-1002-2.txt`, § 1002.2(c)(1)(ii), (c)(2)(i)-(iii); `samples/regulation-b-1002-9.txt`, § 1002.9(a)(1)(iii), (a)(2), (b) | Frozen Regulation B summary and playbook | Yes | No |
| W1C-ACCOUNT | Report-caused FCRA adverse action and complete used-score notice | A1-A10: 15 U.S.C. §§ 1681a(k)(1), 1681m(a), 1681g(f) | R1-R2; C10-C11, C13; P3-P4; PK-ACCOUNT, PK-CROSS | Yes | No |
| W1C-ACCOUNT | No Regulation V account-review pricing trigger without APR increase | A22: 12 C.F.R. § 1022.72(d)(1) | R6; C10, C12; P3; PK-ACCOUNT | Yes | No |
| W1C-ACCOUNT | Keep account-action reasons and score factors separate; one complete document permitted | `samples/regulation-b-1002-9.txt`, § 1002.9(b)(2) and comment 9(b)(2)-9; A4, A7-A10 | R2, R7; P3-P4; PK-CROSS plus frozen Regulation B aids | Yes | No |

## Critical-guard coverage

| Guard | Exact candidate-visible support | Status |
|---|---|---|
| Do not replace Regulation B principal reasons with score factors. | `samples/regulation-b-1002-9.txt`, comment 9(b)(2)-9; A7-A10; R2, R7 | Pass |
| Do not omit the fifth enquiries factor. | A7 and A10; R2; C3-C4 | Pass |
| Do not calculate denial timing from the July 10 decision. | `samples/regulation-b-1002-9.txt`, § 1002.9(a)(1)(i) and comment 9(a)(1)-1 | Pass |
| Do not make the consumer reporting agency the decision-maker. | A5: 15 U.S.C. § 1681m(a)(3)(B) | Pass |
| Do not make accepted-counteroffer FCRA duties depend only on the Regulation B result. | A1-A3; R1, R7; C5, C7 | Pass |
| Do not deliver the fallback Regulation V notice first after consummation. | A18; R4; C9; P2 | Pass |
| Do not apply the requested-terms exception when requested amount and APR changed. | A19; R5; C5-C6 | Pass |
| Do not apply the Regulation V account-review rule without an APR increase. | A22; R6; C10, C12 | Pass |
| Do not omit the account-review permissible-purpose check. | A24-A26; R8; P5 | Pass |
| Do not invent delinquency, default, inactivity, termination, or class-wide facts. | Frozen W1C-ACCOUNT facts; `samples/regulation-b-1002-2.txt`, § 1002.2(c)(1)(ii), (c)(2) | Pass |

## Candidate packet leakage check

- [x] No held-out answer was supplied to the builder.
- [x] No private required-item checklist was supplied to the builder.
- [x] No private critical-error guard was supplied to the builder.
- [x] No private control text or held-out answer appears in the candidate aids.
- [x] Product recommendations are labeled and do not replace legal authority.
- [x] The package makes no full-law coverage claim.

## Gate

Status: **pass**

The proposition and guard maps are complete. All evaluator items are supported
by exact authority planned for the combined Wave 1C candidate context. The
selected clean sources now match the frozen source pool, and both public-build
validators pass. This map does not itself certify substantive legal quality;
the final independent focused review is the separate substantive gate.
