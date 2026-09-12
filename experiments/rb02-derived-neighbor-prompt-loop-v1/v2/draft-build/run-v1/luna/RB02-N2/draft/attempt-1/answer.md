Assumption: The loan officer’s final decision was based only on insufficient collateral. The facts do not clearly show whether the scoring factors also materially caused the denial.

**Notice reasons**

Under Regulation B, the notice must state the specific, principal reasons for the adverse action. The reasons must describe factors actually relied on for the denial, not every factor produced by an automated system and not post hoc reasons.

- Include **insufficient collateral** if that was the loan officer’s principal reason for denial. State the reason specifically, such as the collateral value or type did not satisfy the creditor’s collateral requirement. Do not use only “credit policy” or “application did not meet requirements.”
- Include **limited credit experience** and **high obligations-to-income ratio** only if those scoring factors were also principal reasons actually relied on in the final denial. If they only placed the application in a gray band and did not influence the final denial, they should not be listed as denial reasons.
- Do not state that the application failed an automated score if the automated stage did not approve or deny the application. A gray-band result is a routing or review outcome, not by itself an adverse-action reason.

The product should resolve this factual ambiguity before sending the notice. A creditor must not select reasons merely because they are available in the model output.

**Timing**

Because the application was complete, send the written adverse-action notice within **30 days after receiving the completed application**. The product should measure the deadline from the applicable receipt timestamp and have controls for notice generation, delivery, failures, and escalation.

**Product and records**

Record and retain, at least for Regulation B’s applicable consumer-credit retention period (generally **25 months**):

1. The complete application and all material inputs.
2. Fraud-review outcome.
3. Scoring model name, version, result, factors, and timestamps.
4. The gray-band rule and the fact that it triggered human review rather than a decision.
5. The loan officer’s identity, review timestamp, collateral information, valuation, policy threshold, final decision, and documented principal reasons.
6. The exact notice text, reason codes, generation timestamp, delivery method, and delivery result.

Use controlled reason codes that distinguish model factors from final adverse-action reasons. Require the reviewer to confirm which factors materially caused the denial. Store an immutable decision record so the notice reasons cannot be changed after the fact without an auditable correction.