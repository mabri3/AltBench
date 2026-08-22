# Existing-account action: product-counsel playbook

## FAM3-P1 — Gather and classify facts

Entry conditions: A team proposes or has made an existing-account action after review.

Facts to confirm: Account type, report source, information used, consumer purpose, action, APR before and after, decision date, communication date, and whether a score was used.

Classification steps: Determine whether the information is a consumer report and whether the action is adverse in connection with an account review.

Source checks: `fam3-consumer-report-definition`; `fam3-adverse-action-account-review`.

Output checks: Record unresolved facts and do not label them as legal conclusions.

Escalation: Ask counsel to review uncertain classifications. Recommendation: preserve the decision record.

## FAM3-P2 — Choose the notice branch

Entry conditions: The facts support a report-based adverse action or the § 1022.72(d) trigger.

Facts to confirm: Whether the action is based in whole or part on report information and whether an FCRA section 615(a) adverse-action notice will be provided.

Classification steps: Test FCRA adverse-action notice requirements. Test the account-review risk-based-pricing trigger independently. Apply the cited exception before deciding that a separate risk-based-pricing notice is required.

Source checks: `fam3-fcra-adverse-action-notice`; `fam3-rbp-account-review-trigger`; `fam3-rbp-adverse-action-exception`.

Output checks: State which branch is supported and what fact controls it.

Escalation: Ask counsel to resolve overlapping or additional notice duties. Recommendation: do not merge FCRA and Regulation B explanations without source mapping.

## FAM3-P3 — Check consumer-facing notice

Entry conditions: The risk-based-pricing account-review branch remains after the exception check.

Facts to confirm: CRA identity, report use, score use, APR change, intended form, and delivery time.

Classification steps: Compare the notice to the account-review content list, conditional score content, form rule, and timing rule.

Source checks: `fam3-rbp-account-review-content`.

Output checks: List each supported field and flag missing facts.

Escalation: Obtain lawyer review before release. Recommendation: retain the completed field-to-source checklist with the account record.
