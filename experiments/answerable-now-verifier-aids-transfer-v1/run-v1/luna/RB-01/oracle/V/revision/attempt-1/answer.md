Not yet. Do not automate the notice until testing shows that TreeSHAP and the mapping accurately identify the principal factors actually considered or scored by the XGBoost system. Otherwise, the process creates Regulation B compliance risk.

For this completed application, send written adverse-action notice within 30 days after receiving the completed application. Under 12 C.F.R. § 1002.9(a)(1)(i) and (a)(2), the notice must state:

- The denial;
- The creditor’s name and address;
- The required § 701(a) statement;
- The name and address of the agency that administers compliance for the creditor; and
- The specific principal reasons for denial.

Use the direct-reasons option in § 1002.9(a)(2)(i). The ECOA notice must be substantially similar to the language in § 1002.9(b)(1), including the proper administering agency. If the denial resulted from an automatic-denial factor, disclose that specific factor. See the Official Interpretation to § 1002.9(b)(2).

Reasons must be specific, principal, and accurate. “Failed internal score,” “did not meet underwriting criteria,” and similar statements are insufficient. Reasons must relate to factors actually considered or scored, and no principal scored factor may be omitted. A broader consumer-facing code is acceptable only if it accurately describes the actual factor and does not obscure or replace it with a generic reason. Appendix C, general comment 4, also warns against selecting the closest generic reason when it is not the actual factor.

Regulation B does not require TreeSHAP or a particular selection method. It also does not require exactly four reasons. The four negative contributions must be validated as principal reasons; four outputs are not automatically the legally required disclosures.

Before launch, recommended controls are:

1. Test TreeSHAP against the model, scored inputs, and denial result.
2. Test each technical-feature mapping for accurate, clear consumer wording.
3. Document and test the reason-selection method, including ties, correlated features, missing values, and thresholds.
4. Test normal, boundary, and automatic-denial cases, and retest after model, feature, preprocessing, mapping, or template changes.
5. Version the model, inputs, explanation output, mapping, and notice template. Require compliance or counsel approval before release.
6. Record the decision, versions, explanation, mapped reasons, final notice, delivery date, and failures. Stop automated notices and route failed validation cases for review.

Counsel should review the validation evidence, reason-selection method, notice wording, and change controls before launch.