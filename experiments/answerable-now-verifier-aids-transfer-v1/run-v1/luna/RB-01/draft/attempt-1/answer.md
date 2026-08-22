No—not yet. Because the TreeSHAP output and reason-code mapping have not been tested, the team cannot show that the notice states the specific principal factors the model actually considered or scored. Sending unvalidated reasons could violate Regulation B’s adverse-action notice requirements.

For a completed application, the creditor must provide notice within the period required by Regulation B, 12 C.F.R. § 1002.9(a)(1). The notice must state the adverse action and provide the required ECOA notice, creditor information, and the specific principal reasons for the denial. See § 1002.9(b)(2) and its Official Interpretations.

The reasons must be specific and accurate. General statements such as “failed internal score” or “did not meet underwriting criteria” are not sufficient. A creditor must not give post-hoc reasons or reasons based on factors that the decision system did not actually consider or score. Regulation B does not require SHAP or any other explanation method. A mapped consumer-facing code is acceptable only if it truthfully and clearly describes a principal factor used in the decision.

Before automation, put these controls in place:

1. Validate explanation fidelity. Test TreeSHAP against the XGBoost model and decision outputs. Confirm that each reported factor was an input actually used or scored, and that the selected reasons are principal factors for the particular denial.

2. Validate the mapping. Confirm that each technical feature maps to a clear, specific, non-misleading consumer reason. Prohibit broad codes that hide the actual factor or combine unrelated factors.

3. Define selection rules. Document how the system ranks and selects the principal reasons, including treatment of correlated features, missing values, thresholds, and ties. Do not assume that four negative contributions are automatically the legally required four reasons.

4. Test production cases. Use representative, boundary, and adverse cases. Check that the notice reasons remain correct after model, feature, preprocessing, or mapping changes.

5. Add release controls. Version the model, features, explanation method, mapping, and notice template. Require documented testing and counsel or compliance approval before changes go live.

6. Add operational safeguards. Log the application, model version, scored inputs, decision, explanation output, mapped reasons, notice text, delivery date, and any override or failure. Create a fallback that stops automated notices and routes cases for review when explanation validation fails.

7. Preserve records. Retain the notice and supporting application and decision records for the Regulation B retention period. See § 1002.12.

Counsel should review the validation results, reason-selection method, consumer wording, retention design, and change-control process before launch.