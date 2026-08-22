# JIT version 2 account stored-run comparison — Source Coverage, Version 1

Status: **reviewed; gate ready**

The map and revision receive the exact clean `W1C-ACCOUNT` official packet.
The judge receives the same packet plus private evaluation items and guards.

| Item or guard family | Exact candidate-visible authority | Coverage |
|---|---|---|
| Regulation B adverse action, exclusions, and 30-day existing-account timing | Regulation B units for §§ 1002.2(c) and 1002.9. | Complete. |
| Written content, actual reasons, and separate score factors | § 1002.9 and official interpretation on specific reasons and ECOA/FCRA combined disclosures. | Complete. |
| FCRA permissible purpose and uncertainty | A24 closed-list frame; A25 § 1681b(a)(3)(A); A26 § 1681b(a)(3)(F)(ii); A2 § 1681a(k)(1)(B)(iv). | Complete. |
| FCRA § 615(a), CRA details, 60-day report right, dispute right, and score fields | A3-A10, including § 1681m(a) and its incorporated definitions. | Complete. |
| Regulation V APR condition and separate exception | A20 and A22-A24, §§ 1022.72(d)(1) and 1022.74(b). | Complete. |
| Combined notice with distinct content | Regulation B combined-disclosure interpretation plus A3-A10. | Complete. |
| Delivery, purpose, reason, score, and record controls | Timing, permissible-purpose, cause, content, and delivery units above. | Complete for this bounded item. |

The six private map guards and four prior answer guards use the same listed
units. No scored item depends on outside law.

## Leakage check

- No stored final or held-out answer enters a candidate message.
- No private required-item list or critical guard enters a candidate message.
- The generic map prompt has no question ID, benchmark law-family name,
  citation, known-error text, or private checklist.
- The candidate packet contains official authority, not a question-specific
  conclusion or teaching guide.

## Gate

Pass if the preparation script copies the exact prior input byte-for-byte and
the no-call preflight confirms all hashes, source phrases, rendered-message
separation, schema parity, and output-path absence.
