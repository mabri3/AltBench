No—not yet. Do not automate the notice until testing shows that TreeSHAP and the mapping identify the specific principal factors actually considered or scored by the XGBoost system. Unvalidated reasons create a Regulation B compliance risk under § 1002.9(a)(2) and its Official Interpretations.

For this completed application, send notice within 30 days after receiving the completed application. Under § 1002.9(a)(2), the written notice must include:
- The action taken (denial);
- The creditor’s name and address;
- The required ECOA § 701(a) notice; and
- The administering Federal agency’s name and address.

The notice must provide specific principal reasons, or disclose the applicant’s right to request them within 60 days. If requested, provide the reasons within 30 days. See § 1002.9(a)(2)(i)-(ii) and § 1002.9(b)(2). Direct reasons are preferable for this automated process, but only after validation.

Reasons must accurately describe factors actually considered or scored. “Failed our model,” “failed to achieve a qualifying score,” and “did not meet internal standards” are insufficient. A consumer-facing label is acceptable only if it remains specific and does not replace or obscure the actual factor. Four negative TreeSHAP contributions are not automatically the four required reasons. The notice must include each principal reason and should generally disclose no more than four. See the Official Interpretations to § 1002.9(b)(2), comments 1-5 and 8.

Before launch:
1. Test TreeSHAP against the production model, inputs, preprocessing, thresholds, interactions, and decision output.
2. Confirm that the selected reasons are principal factors for each denial and that no principal factor is omitted.
3. Test and approve each technical-to-consumer mapping for accuracy, specificity, and clear wording. Do not use the nearest broad code merely because it is available.
4. Document reason-selection rules, including ties, correlated features, missing values, and automatic-denial factors.
5. Test representative and boundary cases, and repeat testing after model, feature, preprocessing, explanation, or mapping changes. If the system qualifies as an empirically derived, demonstrably and statistically sound scoring system, apply the validation and periodic revalidation principles in § 1002.2(p).
6. Version and log the model, scored inputs, decision, explanation output, mapped reasons, notice text, and delivery date. Stop automated notices and route failures for review.
7. Retain the application, evaluation records, notice, and reasons for 25 months after notice under § 1002.12(b)(1). Computerized records may be used if all pertinent information can be timely regenerated.

Have counsel or compliance review the validation results, reason-selection method, notice wording, records, and change controls before launch. These are recommended controls, not express Regulation B approval requirements.