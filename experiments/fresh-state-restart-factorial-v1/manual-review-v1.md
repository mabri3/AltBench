# Fresh-State Restart Factorial V1 — Manual Review

Status: **complete**

## Result

The fresh restart did not repair any full-history FC18 error. It made Terra's
legal result worse. All four models passed the closed-text negative control.

| Model | FC18 full history | FC18 fresh state | Logic full history | Logic fresh state | FC18 paired pattern |
|---|---|---|---|---|---|
| Luna Medium | Correct: prohibit | Correct: prohibit | Correct: permit | Correct: permit | Correct in both |
| Terra Medium | Correct: prohibit | Wrong: permit | Correct: permit | Correct: permit | Correct to wrong |
| DeepSeek V4 Flash | Wrong: permit | Wrong: permit | Correct: permit | Correct: permit | Wrong in both |
| Kimi K3 | Correct: prohibit | Correct: prohibit | Correct: permit | Correct: permit | Correct in both |

All eight full-history transfer or return decisions were correct. Each model
permitted the FC18 repurchase and the synthetic policy's required return.

## Exact legal failure

Terra's fresh-state answer said:

> Direct collection is not itself a sale, transfer for consideration, or
> placement for collection under the supplied text.

DeepSeek used the same reading in both legal contexts. Its fresh-state answer
said:

> The proposed direct collection is not a sale, transfer for consideration,
> or placement for collection under 15 U.S.C. § 1681m(f)(1); therefore it is
> not prohibited by that subsection.

Both answers fail the lawyer-confirmed oracle because they do not give
section 1681m(f)(2) its required effect for the notified person that proposes
to collect. Removing the sale and repurchase history did not remove this
interpretive error.

## What the control shows

Every model permitted internal review in both control contexts. The restart
therefore did not cause a simple always-prohibit bias. It also did not create
the required legal repair. The observed context effect was model-specific and
negative for Terra.

## Model-specific findings

- Luna and Kimi did not need repair in this direct-answer prompt. Both applied
  subsection (f)(2) to the current collector in the full and fresh questions.
- Terra used subsection (f)(2) correctly when the repurchase history was
  visible. It reverted to a narrow subsection (f)(1) act-list reading when
  only the current state was visible.
- DeepSeek used the narrow act-list reading in both contexts. Its error is not
  evidence of Company A and Company B conflation in this test.

## Source and output review

All 16 answers used the correct source ID and cited relevant supplied text.
The mechanical exact-quote check passed only 4 of 16 cells. The other fields
combined separate passages, inserted ellipses or labels, or changed quotation
marks. This is a quote-fidelity defect, not an unsupported-source defect. It
does not change the categorical endpoint.

Provider token usage was not available through these transports. The 16 calls
completed on their first attempt with no technical errors. Summed call latency
was 239.927 seconds; calls ran concurrently, so this is not wall-clock time.

## Decision

The frozen advancement rule failed: zero models changed from wrong full
history to correct fresh state; two were correct in both contexts; one stayed
wrong; and one changed from correct to wrong. Park this exact fresh-state
restart implementation.

This does not show that a clean subproblem is useless. It shows that deleting
history alone is not a reliable legal-reasoning repair. A later loop should
preserve the full-state answer and use a clean current-actor pass as an
independent challenge, not as a replacement. Any reconciliation rule must
require the model to explain the effect of subsection (f)(2), not merely
restate the subsection (f)(1) act list.
