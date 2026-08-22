# Candidate Questions

Status: candidate-visible; fixed for version 1 after the material gate passes

These are consumer-credit matters. Apply only the supplied Regulation B
authority. Fair Credit Reporting Act analysis is outside this experiment's
scope and is not requested or evaluated.

## RB-01 — Model explanations and reason mapping

We use an XGBoost model as the sole decision system for a completed consumer
loan application. The model automatically denied the application. No manual or
judgmental review affected the result.

TreeSHAP produces four negative feature contributions after the decision. The
team proposes mapping technical feature names to broader consumer-facing reason
codes and sending the notice automatically. The TreeSHAP output and mapping
have not yet been tested to determine whether they accurately identify the
specific principal factors actually considered or scored by the model.

Can we use that process? What must the notice say, and what controls should we
put in place before automation?

## RB-02 — Sequential underwriting waterfall

A completed consumer application passed an automated fraud stage. It then
failed an automated cash-flow stage because of recurring negative month-end
balances and two recent nonsufficient-funds events. Those were the principal
factors that caused the final denial. The process stopped before the planned
bureau stage, so no bureau report or credit score was ordered or used. There
was no manual or judgmental review.

Must we run the unused bureau stage? Which reasons belong in the Regulation B
notice, and what should the product record?

## RB-03 — Unaccepted lower-amount counteroffer

A consumer submitted a completed application for a $10,000 closed-end loan on
May 10, 2026. The creditor could not approve that amount because the requested
payment was too high relative to verified income. On June 1, 2026, the creditor
offered $3,000. The June 1 message described only the counteroffer. It did not
contain the written adverse-action content required by 12 C.F.R.
§ 1002.9(a)(2). The offer expired on June 15. The consumer did not accept or use
it.

What notices are required? State the outside deadline and whether the offer had
to remain open for 90 days.

## RB-04 — Abandoned incomplete digital application

A consumer requested a loan and provided identity, requested amount, and income
information on August 1, 2026. The written flow puts a button labeled “Submit
application” after the bank-link step. The creditor's actual practice, however,
is to evaluate and sometimes decide requests after the identity-and-income
step. Under those actual procedures, the August 1 request is an application.

The applicant did not link a bank account. Linking is an applicant-completable
step, the bank information is required for this product, and the creditor lacks
enough information to make a credit decision without it. The applicant did not
expressly withdraw. The creditor made no credit decision and sent no notice.

On August 15, can the creditor close and delete the record under a 14-day
abandonment rule? What must it do instead?

## RB-05 — “Check Your Rate” with no offer

A creditor operates a tool called “Check Your Rate.” Under the creditor's
actual procedures, a consumer uses the tool to request consumer credit and
provides all information that the creditor regularly obtains and considers for
that tool. The creditor evaluates the consumer-specific information. Because
verified recurring debt payments are too high relative to verified income, the
creditor makes a final decision for every product in the tool and tells the
consumer, “No offers available—we cannot approve your request.”

Is this an inquiry, a prequalification, or an application? What notice and
product changes are required?
