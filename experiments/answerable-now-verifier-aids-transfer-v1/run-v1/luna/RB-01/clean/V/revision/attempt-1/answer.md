No. Do not launch this automated notice process yet. On the fixed facts, the TreeSHAP results and mapping have not been tested to show that the reasons accurately identify the principal factors actually considered or scored. A notice based on unsupported or inaccurate factors would not satisfy Regulation B.

The denial of a completed application is adverse action. Under 12 C.F.R. § 1002.9(a)(1)(i), send notice within 30 days after receiving the completed application.

The written notice must include:
- The action taken (denial);
- The creditor’s name and address;
- A statement substantially similar to the ECOA notice in § 1002.9(b)(1), including the appropriate Federal enforcement agency’s name and address; and
- The specific principal reasons for denial. See § 1002.9(a)(2) and § 1002.9(b)(2).

Use the specific-reasons option. “Failed our score,” “did not meet internal standards,” or similar generic wording is insufficient. The Official Interpretations to § 1002.9(b)(2) require reasons that relate to and accurately describe factors actually considered or scored. They also require disclosure of each principal reason; Regulation B does not require a specific number. Four negative TreeSHAP contributions are not automatically the required four reasons. They may be used only if testing shows that they are the principal actual factors and that the consumer-facing wording is accurate. Regulation B does not require SHAP or another particular explanation method.

Before automation, put these controls in place:
1. Validate TreeSHAP against the XGBoost model, inputs, preprocessing, and denial result. Confirm that selected reasons were actually scored and are principal factors for the individual denial.
2. Test each technical-to-consumer mapping. Use precise wording. A broader code is acceptable only if it still accurately describes the actual factor and does not omit or combine principal factors inaccurately. Appendix C’s Official Interpretation 4 rejects using the “closest” reason when it is not the factor actually used.
3. Define and test the reason-selection method, including ties, correlated features, missing values, thresholds, and boundary cases.
4. Version the model, features, explanation logic, mappings, and notice template. Require documented testing and legal/compliance approval before changes go live.
5. Log or retain enough information to reproduce the decision and notice. Include the application, scored inputs, model version, decision, explanation, mapped reasons, notice text, and delivery date. Stop automated notices and route failures for review.

Under § 1002.12(b)(1), retain these application, evaluation, notice, and reason records for 25 months after notifying the applicant, or retain a system that can regenerate all pertinent information.