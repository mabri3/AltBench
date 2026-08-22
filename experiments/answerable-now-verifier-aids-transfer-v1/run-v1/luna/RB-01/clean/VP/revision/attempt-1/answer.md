No—not yet. The untested TreeSHAP output and mapping do not yet establish that the notice will identify the specific principal factors actually considered or scored. Automatic delivery could therefore violate Regulation B.

This is a completed-application denial and adverse action under §§ 1002.2(c)(1)(i), 1002.2(f), and 1002.9. Notice is due within 30 days after receiving the completed application. Under § 1002.9(a)(2), the written notice must include:

- The action taken;
- The creditor’s name and address;
- The required ECOA notice under § 1002.9(b)(1), including the responsible Federal agency’s name and address; and
- Either specific reasons or a compliant disclosure of the applicant’s right to request specific reasons.

Use the direct-specific-reasons option. The reasons must be principal, specific, and accurate. They must relate to factors actually considered or scored. “Failed to achieve a qualifying score,” “internal standards,” or similar generic statements are insufficient. See § 1002.9(b)(2) and Official Interpretations 2–4. The notice need not explain why a factor affected the result. A consumer-facing mapping is acceptable only if it preserves the actual factor and is not misleading or overly broad.

Four negative TreeSHAP contributions are not automatically the required four reasons. Regulation B does not prescribe TreeSHAP or another explanation method. It does require disclosure of every principal scored factor and does not set a required number of reasons. See Official Interpretations 1 and 5.

Before launch:

1. Test TreeSHAP against the XGBoost model, inputs, thresholds, and decision result.
2. Test the technical-to-consumer mapping for accuracy, specificity, and misleading simplification.
3. Document reason-selection rules, including correlated features, missing values, ties, and automatic-denial conditions.
4. Test normal, boundary, and failure cases. Re-test after model, feature, preprocessing, explanation, mapping, or template changes.
5. Version and retain the model, inputs, decision, explanation, mapped reasons, notice text, and delivery event. Add a fail-safe that stops notices and routes failed validation cases for review.
6. Have counsel or compliance approve the reason method, wording, records, and change controls before release.

Under § 1002.12(b)(1), retain the application, information used to evaluate it, notice, and specific reasons for 25 months after notifying the applicant.