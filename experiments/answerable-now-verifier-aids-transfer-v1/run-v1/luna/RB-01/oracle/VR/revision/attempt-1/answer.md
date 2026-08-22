No—not yet. Do not automate the notice until testing shows that TreeSHAP and the mapping identify and accurately describe the model’s specific principal factors actually considered or scored. This follows from 12 C.F.R. § 1002.9(b)(2) and Official Interpretations 9(b)(2)-2 and -4.

Because the application is completed and was denied, send written adverse-action notice within 30 days after receiving the completed application. Under § 1002.9(a)(2), the notice must include:
- the action taken;
- the creditor’s name and address;
- the required ECOA nondiscrimination notice under § 1002.9(b)(1);
- the applicable federal agency; and
- either specific principal reasons, or the complete procedure for requesting reasons within 60 days, including the contact’s name, address, and telephone number, delivery of reasons within 30 days after a timely request, and the right to written confirmation within 30 days if reasons are first given orally.

If reasons are provided, they must be specific, accurate, and limited to factors actually scored. “Failed our score,” “did not meet policy,” or similar statements are insufficient. Do not use a broad code that hides the actual factor or substitute a nearby generic reason. No principal reason may be omitted. Four negative TreeSHAP contributions are not automatically the legally required four reasons. Regulation B does not require SHAP or any particular selection method, but the selected method must produce compliant reasons. See Official Interpretation 9(b)(2)-1, -2, and -5.

Recommended controls before launch:
1. Test TreeSHAP fidelity against the XGBoost decision and confirm the selected factors were actually scored and are principal reasons.
2. Test each technical-feature mapping for accurate, specific, consumer-readable wording.
3. Document and test reason ranking, correlated features, missing values, thresholds, ties, and coverage of all principal reasons.
4. Test representative, boundary, and adverse cases, including model, feature, preprocessing, mapping, and template changes.
5. Version those components and require documented compliance or counsel approval before release.
6. Log inputs, model version, decision, explanation, mapped reasons, final notice, delivery date, and failures. Block or route notices for review when validation fails.
7. Confirm and implement applicable record-retention requirements under § 1002.12.

Counsel should review the validation evidence, reason-selection method, wording, controls, and § 1002.12 retention design before launch.