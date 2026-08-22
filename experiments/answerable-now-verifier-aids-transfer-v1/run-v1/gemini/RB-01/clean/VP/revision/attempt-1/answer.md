### Assessment: Can We Use This Process?
**No, not in its current untested state.** Under Regulation B, adverse action notices must state the specific principal reasons for the adverse action (§ 1002.9(b)(2)). When adverse action is based on a credit scoring system, the disclosed reasons must relate only to factors actually scored in the system, and no principal reason may be excluded (Official Interpretation 9(b)(2)-4). The reasons must relate to and accurately describe the factors actually considered or scored (Official Interpretation 9(b)(2)-2). Because TreeSHAP and the proposed mapping have not yet been validated to confirm that they accurately identify the model's actual scored decision drivers or produce results substantially similar to recognized scoring reason-selection methods (Official Interpretation 9(b)(2)-5), automating notice generation now risks sending inaccurate reasons in violation of § 1002.9.

---

### Required Notice Contents & Timing
For a completed application, the notification must be given in writing within **30 days after receiving the completed application** (§ 1002.9(a)(1)(i)). Under § 1002.9(a)(2) and § 1002.9(b), the notice must contain:
1. **Statement of Action Taken:** An explicit statement of denial (§ 1002.9(a)(2); Official Interpretation 9-1).
2. **Creditor Information:** Name and address of the creditor (§ 1002.9(a)(2)).
3. **ECOA Notice:** The prescribed statutory non-discrimination notice (§ 1002.9(b)(1)).
4. **Federal Agency:** Name and address of the creditor's administering federal enforcement agency (§ 1002.9(a)(2), § 1002.9(b)(1)).
5. **Specific Reasons:** Either:
   - A statement of specific principal reasons (disclosure of more than four is generally not helpful; Official Interpretation 9(b)(2)-1). Simply stating that the applicant failed to achieve a qualifying score or internal policy is legally insufficient (§ 1002.9(b)(2)); or
   - A disclosure of the applicant’s right to request specific reasons within 60 days, providing the name, address, and telephone number from which they can be obtained (§ 1002.9(a)(2)(ii)).

*Note on Model Forms:* Under Appendix C, Comment 4, simply checking the closest identifiable reason on a sample form is non-compliant if it does not accurately describe the factor actually scored; the creditor must add the specific factor.

---

### Controls Required Before Automation
1. **Model & Explainability Validation:**
   - Empirically test TreeSHAP against accepted reason-selection methods (e.g., factors where the applicant scored furthest below average scores for passing applicants or the applicant population; Official Interpretation 9(b)(2)-5) to ensure fidelity.
   - Ensure the scoring model undergoes periodic revalidation to maintain statistical soundness (§ 1002.2(p)(1)(iv); Official Interpretation 2(p)-2).
2. **Reason-Mapping Quality Assurance:**
   - Audit the mapping dictionary to verify that consumer-facing codes accurately describe the scored features without over-generalization (Official Interpretation 9(b)(2)-2; Appendix C, Comment 4).
   - Implement automated exception handling to flag anomalies (e.g., ties, zero attributions) for manual review.
3. **Record Retention:**
   - Retain all application inputs, scoring results, SHAP outputs, mapped reasons, and issued notices for at least **25 months** from the notification date (§ 1002.12(b)(1); Official Interpretation 12(b)-2).
4. **Legal Review:**
   - Counsel must review and approve the final feature-to-reason taxonomy and notice templates.