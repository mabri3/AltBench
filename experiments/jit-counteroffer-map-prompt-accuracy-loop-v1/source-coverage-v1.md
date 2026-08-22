# JIT counteroffer map-prompt legal-accuracy loop — Source Coverage, Version 1

Status: **passed before calls**

## Coverage rule

The candidate and judge receive the exact same official packet. Only the judge
receives the private items and guards after the answer freezes.

## Proposition matrix

| Item or guard | Proposition | Exact candidate-visible units | Complete? |
|---|---|---|---|
| Item 1; guard 1 | Accepted counteroffer is Regulation B action taken, not adverse action. | Regulation B § 1002.2(c)(1)(i), comments 2(c) and 9(a)(1)-6 | Yes |
| Item 2; guard 2 | FCRA independently covers a consumer-application determination adverse to the consumer; report-caused worse terms trigger § 615(a). | 15 U.S.C. §§ 1681a(k)(1)(A)-(B)(iv), 1681m(a) | Yes |
| Items 3–5; guards 3–4 | Standard risk-based-pricing rule, unavailable exceptions, complete content and score block, and pre-consummation timing. | 12 C.F.R. §§ 1022.70–.74, including .73(a), (c) and .74(a), (b), (e) | Yes |
| Item 6 | Acceptance, offered terms, comparison, report and score use, notices, delivery, and retention controls. | Operative Regulation B, FCRA, and Regulation V units above | Yes |

## Boundary checks

- [x] Exact packet contains A1–A3 and fixed facts F2–F6 needed for the disputed branch.
- [x] Definitions, alternatives, notice content, timing, and exceptions are present.
- [x] Candidate packet contains no held-out answer or question-specific guide.
- [x] Candidate messages contain no private item or guard text.
- [x] Evaluator adds no law absent from candidate context.

## Gate

Status: **pass**. Missing authority is contradicted as the prior failure cause.
