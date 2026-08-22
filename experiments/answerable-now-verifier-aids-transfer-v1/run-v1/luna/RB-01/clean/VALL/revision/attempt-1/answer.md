No—not yet. Do not automate the adverse-action reasons until testing shows that TreeSHAP and the mapping identify and accurately describe the specific principal factors actually scored by the XGBoost system. Regulation B permits any reason-selection method; it does not require SHAP. See Official Interpretation to § 1002.9(b)(2)-2, -4, and -5.

Because this was a completed application and the model denied the requested loan, provide notice within 30 days after receiving the completed application. See § 1002.9(a)(1)(i).

A written adverse-action notice must include:
- the action taken;
- the creditor's name and address;
- the required ECOA nondiscrimination statement;
- the name and address of the applicable federal enforcement agency; and
- either the specific principal reasons or the complete right-to-request-reasons disclosure under § 1002.9(a)(2)(ii).

If giving reasons, state the actual principal factors that the model scored. Do not use “failed our model,” “failed internal standards,” a generic policy code, or a broad substitute that does not accurately describe the factor. Do not omit a principal factor or add a post-decision factor. The Official Interpretation to § 1002.9(b)(2) states that reasons must relate to and accurately describe factors actually considered or scored. Appendix C also rejects simply selecting the closest sample-form reason when it is not the factor actually used.

Before launch, use these controls:
1. Test TreeSHAP against the production XGBoost outputs, including correlated features, interactions, missing values, thresholds, and boundary cases.
2. Test the mapping from technical feature to consumer wording. Reject wording that combines unrelated factors, hides the actual factor, or is otherwise misleading.
3. Document and test the method for selecting principal reasons. Four negative contributions are not automatically the legally required reasons.
4. Re-test representative production cases after any model, feature, preprocessing, explanation, mapping, or template change.
5. Version the model, inputs, explanation method, mapping, and notice template. Stop automated notices and route failures for review.
6. Log the decision stage, scored inputs, actual factors, explanation output, mapped reasons, final notice, and delivery event.

Retain the application, evaluation information, notice, and statement of reasons for 25 months after notice, as required by § 1002.12(b)(1). The additional technical logs above are prudent controls; the supplied authority does not list each one expressly. Counsel or compliance should approve the validation results, reason-selection method, wording, retention design, and change controls before deployment.