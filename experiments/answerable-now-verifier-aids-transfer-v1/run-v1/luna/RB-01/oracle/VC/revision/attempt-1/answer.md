Not yet. Because TreeSHAP and the reason-code mapping are untested, the team cannot currently show that the notice will identify the specific principal factors actually considered or scored. Automated use therefore presents a Regulation B compliance risk; it is not yet a final violation determination.

For this completed application, send written adverse-action notice within 30 days after receiving the completed application. Under 12 C.F.R. § 1002.9(a)(1)(i)–(2), the notice must state the action taken; the creditor’s name and address; the required ECOA/§ 701(a) notice; the responsible Federal agency’s name and address; and either:

- specific principal reasons for the denial; or
- the applicant’s right to request those reasons within 60 days, including the office’s name, address, and telephone number. If reasons are provided orally, the notice must also state the right to written confirmation within 30 days after a written request.

Under § 1002.9(b)(2) and its Official Interpretations, reasons must be specific, principal, and accurate. “Failed our model,” “failed to achieve a qualifying score,” and similar internal-policy or score statements are insufficient. Reasons must relate only to factors actually considered or scored, and no principal reason may be omitted. Four negative TreeSHAP contributions are not automatically the legally required four reasons; no fixed number is required, although more than four is unlikely to help. The supplied authority does not prescribe SHAP. A consumer-facing code may be used only if it clearly and accurately describes an actual principal factor. Do not select the closest broad label when it is not the actual factor (Appendix C, general comments 3–4).

Before launch, implement these recommended controls:

1. Validate TreeSHAP outputs against the production XGBoost logic, scored inputs, and denial outcomes. Confirm that selected reasons are actual principal drivers, including for correlated, interacting, missing, threshold, and automatic-denial cases.
2. Validate each mapping for specificity and accuracy. Prohibit codes that combine unrelated factors or conceal the actual factor.
3. Document and test the reason-selection method. Regulation B permits different methods if they produce substantially similar compliant results (Official Interpretation 5).
4. Test normal, boundary, adverse, and changed-model cases. Version the model, features, preprocessing, explanation method, mapping, and template. Require documented release approval.
5. Log the decision inputs, model version, outputs, selected reasons, final notice, delivery date, and failures. Stop automated notices and route failed validation cases for review.
6. Have counsel confirm applicable record-retention requirements; the supplied excerpt does not include § 1002.12’s retention rules.

Counsel should review the validation evidence, selection method, wording, fallback, and change controls before automation.