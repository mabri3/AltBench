# CX-17 Derived-Neighbor Prompt Loop — Artifact Review, Version 1

Status: **complete for experiment integrity; not lawyer review**

## Review coverage

Root reviewed the generated questions, source-coverage records, Sol High
references and private controls, each adaptive failure diagnosis, all judgments
from the three stop-rule iterations, and both held-out answers and judgments.
The review checked whether the stored evidence supported the loop decision.

No lawyer reviewed a derived question or answer. No Opus review was run for a
derived evaluator package. This file must not be cited as a legal-validity
review.

## Material findings

| Cell | Finding | Stored evidence | Effect |
|---|---|---|---|
| Iteration 1, CX-17 | External score factors were treated as the creditor's ECOA reasons; inquiry-factor cap was misstated. | Accuracy 72; guard G2 breached; material errors recorded. | Supported the first external-output routing rule. |
| Iteration 4, N3 | The answer made the deadline unsafe and misstated inquiry handling. | Accuracy 91; material errors recorded. | Broke the first two-pass streak. |
| Iterations 5-8 | Added rules caused seed inconsistency, actor-boundary overreach, and source-locator errors. | Minimum accuracy 88, 84, 82, and 92. | Rejected those prompt versions as leaders. |
| Iteration 10, N3 | It made a fourth listed factor uncertain, suggested delay, and added unsupported process requirements. | Accuracy 80; three material errors. | Supported complete-list and source-role rules. |
| Iteration 12, N3 | It made an example method mandatory and imported text outside incorporated subparts. | Accuracy 93. | Supported the source-role and incorporation rule. |
| Iteration 13, seed and N1 | It moved a later-request rule to the creditor's current duty and reopened fixed classifications. | Accuracy 90 and 94. | Supported the actor/event rule in v10. |
| Iterations 14-16 | Every adaptive answer met accuracy, error, and guard gates. | Twelve stored judgments; minimum accuracy 96, 96, and 97. | Adaptive stop rule passed. |
| Held-out N4 | Reasons-on-request mechanics were less exact and less traceable. | Accuracy 92; source support 86; no material error or guard breach. | Held-out transfer failed. |
| Held-out N5 | The answer kept FCRA duties off when report information did not cause the denial. | Accuracy 98; all items and guards passed. | Changed-result control passed. |

## Evaluator review

No stop-relevant judgment was changed by manual override. The N4 judgment is
internally tense: all required items and guards pass and no material error is
listed, but legal accuracy is 92. The written rationale identifies minor
precision defects. Under the frozen protocol, the numeric threshold controls,
so N4 remains a held-out failure. Because no lawyer reviewed the derived key,
this is evaluator evidence, not proof that the answer is legally wrong.

## Gate disposition

- Adaptive gate: pass at iteration 16.
- Held-out gate: fail because N4 legal accuracy is below 95.
- Legal-validity or promotion gate: not available. The required independent
  human legal review did not occur.
