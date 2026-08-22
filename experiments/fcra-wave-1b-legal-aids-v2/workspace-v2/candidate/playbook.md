# Product-Counsel Playbook

Entry condition: a consumer-credit product event may have used a consumer
report. Source check: use only authority units in `authority-map.json` and the
separate frozen Regulation B packet. Output check: preserve each notice type's
content and timing as a separate checklist before any combined delivery.
Escalate when report use, score use, accepted terms, account status, source
currency, or the governing exception cannot be confirmed.

## P1 — Freeze the event facts

Record the product, requested terms, offered or changed terms, whether credit was accepted or provided, the action date, and whether the account already existed.

## P2 — Identify report use

Identify each report, reporting agency, score, and permitted purpose. Record which report data and scores the decision system actually used. Do not infer use only because data was available.

## P3 — Classify the action

Classify denial, unaccepted counteroffer, accepted less-favorable terms, line decrease, annual-percentage-rate increase, or another account change. Apply the separate Regulation B materials to application status and adverse action.

## P4 — Test causation

Ask whether report information contributed in whole or in part to the action or pricing. Preserve model inputs, reason codes, policy rules, and the final human or system decision.

## P5 — Select the FCRA or Regulation V branch

- Adverse action plus report contribution: section 615(a).
- Credit provided on qualifying materially less favorable terms: Regulation V risk-based pricing, subject to exceptions.
- Existing-account review plus report-based annual-percentage-rate increase: Regulation V account-review branch, subject to exceptions.
- Existing-account line decrease without an annual-percentage-rate increase: no special account-review pricing trigger, but still test section 615(a).

## P6 — Check exceptions before drafting

For risk-based pricing, check specific-terms, section 615(a) adverse-action, and applicable credit-score disclosure exceptions. Prescreening is outside this package. Use only exceptions supported by the transaction facts.

## P7 — Build separate content blocks

Keep these lists separate: Regulation B principal reasons; FCRA adverse-action report disclosures; FCRA used-score fields and score factors; and Regulation V risk-based-pricing content. Combine them in one delivery only when the combined notice preserves each required block.

## P8 — Check person, form, and time

Confirm who must give the notice, whether each joint consumer needs a separate notice, the allowed form, and the deadline. Check the current official model form if the product chooses to use one; model forms are optional only as stated in the governing rule.

## P9 — Product controls (recommendation)

Log report and score use, the selected legal branch, exception evidence, final reasons, notice version, delivery time, and consumer identity. Test accepted and rejected counteroffers separately. Test line decreases separately from annual-percentage-rate increases.

## P10 — Lawyer review (recommendation)

Counsel must review legal classification, source currency, notice wording, and the Regulation B interaction. This playbook is an analysis aid, not a self-executing legal determination.
