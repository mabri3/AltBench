# W1C-ACCOUNT — regulation_v analysis packet

This packet is limited to one legal analysis path. Official authority controls.
Teaching aids are not legal authority. Do not invent legal rules, citations, or facts.

## Official authority

## Authority unit A22: 12 C.F.R. § 1022.72(d)(1)

(d) Account review —
(1) In general. Except as otherwise provided in this subpart, a person is subject to the requirements of paragraph (a) of this section and must provide a risk-based pricing notice to a consumer in the form and manner required by this subpart if the person:
(i) Uses a consumer report in connection with a review of credit that has been extended to the consumer; and
(ii) Based in whole or in part on the consumer report, increases the annual percentage rate (the annual percentage rate referenced in § 1022.71(n)(1)(ii) in the case of a credit card).

## Reviewed teaching aids

<!-- Exact reviewed aid: experiments/fcra-wave-1b-question-first-v5/forward-run-v1/candidate/rules/R6.md -->

# R6 — Regulation V account-review APR boundary

Status: proposed teaching material for lawyer review

Version: `wave-1b-v5-forward-run-v1`

Questions: `W1C-ACCOUNT`

Reviewed against authority: `2026-08-20`

## Applicability

Use when a person reviews already-extended credit with consumer-report information and changes an account term.

## Rule

The Regulation V account-review risk-based-pricing branch requires both use of a consumer report in the account review and an APR increase based in whole or in part on that report. A credit-line decrease alone does not satisfy the APR-increase element.

## Branches and exceptions

The frozen account's APR did not change. Therefore this account-review pricing branch does not require a Regulation V notice for the line decrease. If the same review also raises the relevant APR, the branch is entered; then the notice content, timing, and adverse-action exception need fresh application. Do not treat any unfavorable account action as an APR increase.

## Required action or content

For the frozen facts, apply `R1` and `R2` to the FCRA adverse-action path and state that no Regulation V account-review pricing notice arises from `A22`. As recommendations, preserve the before-and-after line, before-and-after APR, report and score use, effective time, and notice decision.

## Uncertainty and source boundary

This rule does not decide Regulation B's account-action exclusions or timing. It does not cover a later APR increase, delinquency pricing, or state law. Escalate if system records cannot prove the APR stayed unchanged.

## Authority units

- `A22`

<!-- Exact reviewed aid: experiments/fcra-wave-1b-question-first-v5/forward-run-v1/candidate/casebook/C11.md -->

# C11 — Account review causes no adverse change

Label: `synthetic`

Version: `wave-1b-v5-forward-run-v1`

Questions: `W1C-ACCOUNT`

Reviewed against authority: `2026-08-20`

## Question

An issuer reviews a current account using a consumer report. It leaves the line, APR, fees, and account status unchanged. Does the review alone trigger section 615(a) or the Regulation V account-review pricing notice?

## Partner answer

No on these facts. Section 615(a) needs an adverse action, and the Regulation V account-review branch needs a report-based APR increase. The review alone supplies neither result. As a recommendation, keep a review record showing that no consumer term or status changed.

## Controlling facts

- A consumer report was used in an account review.
- No action or determination was adverse to the consumer.
- The APR did not increase.

## Why

Authority `A2` connects account review with a determination adverse to the consumer; no adverse determination occurred. Authority `A22` separately requires an APR increase. This contrast prevents notice systems from treating every report pull as if it were an adverse action.

## Analogous when

- The review only refreshes internal monitoring data.
- The consumer retains the same line, pricing, and access.

## Not analogous when

- The report causes a line decrease, suspension, or other adverse action.
- The report causes an APR increase.

## Assumptions and source limits

This example assumes there was truly no adverse determination hidden in a product state. It does not address permissible purpose, disclosure of account reviews, or state law.

## Authority units

- `A2`
- `A3`
- `A22`

<!-- Exact reviewed aid: experiments/fcra-wave-1b-question-first-v5/forward-run-v1/candidate/casebook/C12.md -->

# C12 — Account review increases the APR

Label: `synthetic`

Version: `wave-1b-v5-forward-run-v1`

Questions: `W1C-ACCOUNT`

Reviewed against authority: `2026-08-20`

## Question

During review of an active card account, a consumer report causes the issuer to increase the purchase APR. Which Regulation V branch is now material?

## Partner answer

The account-review risk-based-pricing trigger is now present because the report caused the relevant APR to increase. Before selecting the actual Regulation V notice, also test the section 615(a) adverse-action path and the section 1022.74(b) exception. If the issuer provides a section 615(a) notice, the exception can remove the separate pricing notice. Use the separate Regulation B package for its account-action result.

## Controlling facts

- The review used a consumer report.
- The report caused the purchase APR to increase.
- The issuer must select between interacting notice paths based on complete facts.

## Why

Authority `A22` expressly requires report use and an APR increase. Authority `A20` prevents an automatic duplicate pricing notice when a section 615(a) notice is provided. This is different from the frozen line-only decrease, which never enters `A22`.

## Analogous when

- The relevant APR changes upward because of report information.
- The issuer can prove the effective date and causal report input.

## Not analogous when

- Only the credit line decreases and APR stays fixed.
- The APR change is unrelated to the consumer report.

## Assumptions and source limits

This example does not supply account-review notice content or timing because that branch is outside the frozen question's needed answer. Load more source before advising on execution.

## Authority units

- `A20`
- `A22`

<!-- Exact reviewed aid: experiments/fcra-wave-1b-question-first-v5/forward-run-v1/candidate/casebook/C13.md -->

# C13 — Report used without a numerical score

Label: `synthetic`

Version: `wave-1b-v5-forward-run-v1`

Questions: `W1C-ACCOUNT`

Reviewed against authority: `2026-08-20`

## Question

An account-review line decrease is based on report tradelines. The issuer obtained no numerical score and used none. Must its FCRA adverse-action notice include score, range, date, provider, and key factors?

## Partner answer

No. Provide the section 615(a) adverse-action notice, but do not add the used-score block because no numerical score was used. Include the action, CRA identity and contact information, CRA decision disclaimer, free-report right, and dispute right. Obtain any Regulation B content separately.

## Controlling facts

- Report information caused an adverse line decrease.
- No numerical score was obtained or used.
- The APR did not increase.

## Why

Authority `A3` triggers notice from report causation. Authority `A4` makes score disclosure depend on a numerical score used in taking adverse action. The general CRA and consumer-rights content remains required under `A5` and `A6`.

## Analogous when

- Manual review uses tradelines but no score.
- A score exists elsewhere but is not an input to the action.

## Not analogous when

- The decision service reads and uses a numerical score.
- A score threshold directly causes the line change.

## Assumptions and source limits

Do not infer non-use from a missing display field. Confirm the decision trace. This example does not decide Regulation B reasons, timing, or document combination.

## Authority units

- `A3`
- `A4`
- `A5`
- `A6`
