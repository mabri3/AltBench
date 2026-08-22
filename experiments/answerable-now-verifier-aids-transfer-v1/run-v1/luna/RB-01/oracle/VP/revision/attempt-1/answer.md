Not yet. Do not automate the notice until testing shows that TreeSHAP and the mapping identify the specific principal factors that the XGBoost system actually considered or scored. Under 12 C.F.R. § 1002.9(b)(2) and its Official Interpretations, reasons must be specific, accurate, and complete as to the principal factors. Unvalidated reasons create a material compliance risk.

Because the application was completed, written adverse-action notice is due within 30 days after the creditor receives the completed application. Under § 1002.9(a)(2), the notice must include:
- the action taken;
- the creditor’s name and address;
- the required Equal Credit Opportunity Act (§ 701(a)) notice;
- the name and address of the federal agency that administers compliance; and
- either specific principal reasons or the prescribed right-to-request process.

If providing reasons, use the actual principal factors. “Failed internal score” and “Did not meet underwriting criteria” are insufficient. Four negative TreeSHAP contributions are not automatically the required four reasons. Regulation B sets no fixed number, and more than four is unlikely to help. The notice must not substitute a generic or broader code that does not accurately describe the factor. Appendix C general comments 3–5 also warn that selecting the closest listed reason is insufficient when it was not the factor actually used.

The supplied excerpts prescribe the notice result, not a particular explanation method. TreeSHAP is therefore usable only if it produces reliable, validated reasons. Put these controls in place before launch:
1. Test TreeSHAP against the model, inputs, preprocessing, thresholds, and denial result.
2. Test the technical-to-consumer mapping for accuracy, clarity, and non-misleading wording.
3. Define and document reason-selection rules, including correlated features, missing values, ties, and automatic denial logic.
4. Test normal, boundary, and adverse cases, and retest after model, feature, preprocessing, mapping, or template changes.
5. Version the model, inputs, explanation method, mapping, template, and approval records.
6. Log the application, decision, model version, scored factors, explanation output, mapped reasons, final notice, and delivery event.
7. Stop notice automation and route the case for review when validation fails or the reason chain is uncertain.

Counsel or compliance should review the validation evidence, reason-selection method, wording, change controls, and record-retention design before launch. Confirm any applicable retention period from the governing § 1002.12 text; it is not supplied here.