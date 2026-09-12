# JIT rule-family boundary and router audit — Manual Review, Version 1

Status: **complete**

## Review coverage

All 48 public seed and neighbor questions were reviewed. The review used the
question facts and requested decision only. It did not review or use answer
text, private controls, reference answers, or evaluator material.

## Boundary decisions

| Question group | Decision | Reason |
|---|---|---|
| CX-17 seed, N1-N3, N5 | Keep the immediate-reasons Regulation B route plus the FCRA credit route. | Same actors, completed-denial process, outputs, and clock origins. N5 is a negative FCRA trigger test, not a new process. |
| CX17-N4 | Split the Regulation B route. | It selects reasons on request and adds a later request-response process and clock. |
| FC-13 seed, N1-N3, N5 | Keep direct disputes together. | Address, content, and frivolousness are local trigger branches in the same process. |
| FC13-N4 | Split to indirect dispute. | A consumer reporting agency notice starts a different duty and incorporated clock. |
| FC-17 | Keep all six together. | Each asks for the extended-alert contact and identity-theft confirmation before credit or an account change. |
| FC-18 | Keep all six together. | Each starts from a section 605B notice and asks about transfer, collection, and refurnishing. Transaction exceptions are local branches. |
| FCRA-AN-01 | Split credit, insurance, employment, and prescreen routes. | The actor, initiating event, required output, or sequence changes. |
| RB-02 | Split denial, withdrawal, incompleteness, and counteroffer routes. | Each is a different Regulation B action process and clock. |
| W1C-COUNTEROFFER | Use two or three routes per question. | Regulation B, FCRA adverse action, and Regulation V risk-based pricing are independent duties. Closed-end and card timing differ. |
| W1C-DENIAL | Use multiple Regulation B action routes plus FCRA and sometimes Regulation V. | The old family mixes denial, existing-account action, counteroffer, incompleteness, and approval. |

## Manual gate

Pass. Every question has at least one route. Every assigned route is in the
catalog. The catalog has no question-specific legal conclusion.

## Important limit

The boundary review is a product-process judgment. It is not lawyer review of
the generated questions. Seven translator routes have only one example in
this corpus. They need new source-bounded neighbors before prompt training.
