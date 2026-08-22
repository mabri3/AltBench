Not yet. Do not automate these notices until testing shows that TreeSHAP and the mapping accurately identify the specific principal factors the XGBoost system actually considered or scored. Otherwise, the notice may create a Regulation B compliance risk. This is not a confirmed violation on the supplied facts.

Because this was a completed consumer application and the model denied it, notify the applicant within 30 days after receiving the completed application. See 12 C.F.R. § 1002.9(a)(1)(i).

The written adverse-action notice must include:
- The action taken (denial);
- The creditor’s name and address;
- The ECOA nondiscrimination statement under § 1002.9(b)(1);
- The name and address of the applicable Federal enforcement agency; and
- Either specific principal reasons for the denial or the complete right-to-request-reasons disclosure under § 1002.9(a)(2)(ii).

If the notice gives reasons, they must accurately describe the principal factors actually considered or scored. “Failed our score,” “did not meet internal standards,” or a similar generic statement is insufficient. See Official Interpretations of § 1002.9(b)(2), paragraphs 2–4. The four negative TreeSHAP contributions are not automatically the legally required reasons. Regulation B does not require a particular explanation method, but the method used must produce accurate principal reasons.

Before launch:
1. Test TreeSHAP against the model, inputs, preprocessing, thresholds, and decision outcome.
2. Test the mapping for accurate, specific, understandable wording. Treat rules against hiding or combining unrelated factors as prudent controls, not express regulatory text.
3. Document how principal reasons are selected, including ties, correlated features, missing values, and automatic-denial conditions.
4. Test normal, boundary, and failure cases, and retest after model, feature, explanation, mapping, or template changes.
5. Version the model, inputs, explanation method, mapping, and notice template. Require documented compliance and counsel review before launch; the supplied authority does not itself mandate counsel approval.
6. Stop automated notices and route failures for review when validation does not pass.
7. Preserve the application, information used in evaluation, decision, notice, and reasons. For a consumer application, § 1002.12(b)(1) generally requires retention for 25 months after notice.