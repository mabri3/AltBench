No—not yet. Because TreeSHAP and the mapping are untested, the team cannot show that the notice will identify the specific principal factors actually considered or scored. Do not automate notices until that is demonstrated.

This is a completed application with an automatic scoring-system denial. Under 12 C.F.R. § 1002.9(a)(1)(i), written adverse-action notice is due within 30 days after receiving the completed application.

The notice must state: (1) the action taken; (2) the creditor’s name and address; (3) the required § 701(a) ECOA notice; (4) the responsible federal agency; and (5) either the specific principal reasons or the complete right-to-request-reasons disclosure in § 1002.9(a)(2). The latter must state that reasons may be requested within 60 days, identify the office’s name, address, and telephone number, and state the applicable 30-day response and written-confirmation rights. See §§ 1002.9(a)(2), (b)(1).

Reasons must be specific, principal, and accurate. They must relate only to factors actually scored, and no principal factor may be omitted. “Failed our model,” “failed internal standards,” or “failed to achieve a qualifying score” is insufficient. See § 1002.9(b)(2) and Official Interpretations 1–4. Regulation B does not require SHAP or a particular selection method. Four negative contributions are not automatically the required four reasons; the number and selection must reflect the principal factors.

Before launch:
1. Validate TreeSHAP against the production XGBoost decision logic, including interactions, correlated features, missing values, thresholds, and automatic-denial behavior.
2. Validate each mapping. It must describe the actual factor specifically. Do not use a broad or merely similar code. Appendix C, general comment 4, rejects selecting the closest listed reason when it is not the actual factor.
3. Define and document reason-ranking and tie rules. Test representative, boundary, and adverse cases.
4. Version the model, inputs, preprocessing, explanation method, mapping, and notice template. Re-test after each relevant change.
5. Store the decision stage, scored factors, explanation output, mapped reasons, final notice, model versions, and delivery event. Stop automated delivery and route failures for review.
6. Have counsel review the validation evidence, wording, controls, and recordkeeping design before launch. Confirm any additional record-retention requirements through separate review of the full Regulation B recordkeeping authority.