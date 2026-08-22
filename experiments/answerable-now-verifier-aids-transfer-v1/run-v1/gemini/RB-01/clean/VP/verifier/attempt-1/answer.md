# Source-Grounded Claim Check Ledger

### 1. Assessment & Negative Recommendation
- **claim**: The creditor cannot use the proposed automated adverse action notice process in its current untested state because TreeSHAP outputs and reason-code mappings have not been validated to confirm they accurately reflect the specific principal factors actually scored or considered by the XGBoost model.
- **source**: 12 CFR § 1002.9(a)(2)(i), § 1002.9(b)(2); Official Interpretation 9(b)(2)-2 ("The specific reasons disclosed under §§ 1002.9(a)(2) and (b)(2) must relate to and accurately describe the factors actually considered or scored by a creditor."); Official Interpretation 9(b)(2)-4 ("If a creditor bases the denial or other adverse action on a credit scoring system, the reasons disclosed must relate only to those factors actually scored in the system. Moreover, no factor that was a principal reason for adverse action may be excluded from disclosure. The creditor must disclose the actual reasons for denial...").
- **status**: supported
- **correction**: Retain the negative recommendation. Base the prohibition directly on § 1002.9(b)(2) and Comments 9(b)(2)-2 and 9(b)(2)-4 requiring that reasons accurately describe factors actually scored in the system.

---

### 2. Notice Timing and Trigger for Completed Application
- **claim**: The adverse action notice must be provided in writing within 30 days of receiving the completed consumer loan application.
- **source**: 12 CFR § 1002.9(a)(1)(i) (requiring notification within "30 days after receiving a completed application concerning the creditor's approval of, counteroffer to, or adverse action on the application"); Official Interpretation 9(a)(1)-1 ("Once a creditor has obtained all the information it normally considers in making a credit decision, the application is complete and the creditor has 30 days in which to notify the applicant of the credit decision.").
- **status**: supported
- **correction**: Retain 30-day timeline anchored to the receipt of the completed application under § 1002.9(a)(1)(i).

---

### 3. Core Written Notice Content Requirements
- **claim**: The adverse action notification must be in writing and contain: (1) a statement of the action taken; (2) the name and address of the creditor; (3) the statutory ECOA notice (§ 701(a) statement); (4) the name and address of the administering federal enforcement agency; and (5) either a statement of specific principal reasons or a disclosure of the applicant's right to request those reasons.
- **source**: 12 CFR § 1002.9(a)(2), § 1002.9(b)(1); Appendix C (Sample Forms C-1 through C-5).
- **status**: supported
- **correction**: Retain all mandatory elements of § 1002.9(a)(2) and § 1002.9(b)(1).

---

### 4. Statement of Specific Reasons and Scoring System Selection Methods
- **claim**: Statements that the applicant failed to achieve a qualifying score or internal policies are insufficient; reasons must be specific, typically not exceeding four principal reasons, and selected via acceptable statistical methods.
- **source**: 12 CFR § 1002.9(b)(2) ("Statements that the adverse action was based on the creditor's internal standards or policies or that the applicant... failed to achieve a qualifying score... are insufficient."); Official Interpretation 9(b)(2)-1 ("...disclosure of more than four reasons is not likely to be helpful to the applicant."); Official Interpretation 9(b)(2)-5 (approving methods comparing applicant's factor score to the average score of passing applicants or all applicants, or any substantially similar method).
- **status**: supported
- **correction**: Ground the specific reason requirement in § 1002.9(b)(2), Comment 9(b)(2)-1, and Comment 9(b)(2)-5. Ensure testing validates whether TreeSHAP produces results substantially similar to authorized scoring reason-selection methods.

---

### 5. Reason Mapping Quality Assurance & Sample Form Boundaries
- **claim**: Mapping technical feature names to broader consumer-facing reason codes must not result in generalized or inaccurate labels; simply checking the closest identifiable factor on a sample form is non-compliant if it obscures the actual scored factor.
- **source**: Official Interpretation 9(b)(2)-2; Official Interpretation 9(b)(2)-4; Appendix C, Paragraph 4 ("If the reasons listed on the forms are not the factors actually used, a creditor will not satisfy the notice requirement by simply checking the closest identifiable factor listed... The creditor should either add such other factors to the form or check 'other' and include the appropriate explanation.").
- **status**: supported
- **correction**: Explicitly cite Appendix C, Paragraph 4 and Comment 9(b)(2)-4 to require that feature-to-reason mapping preserves the exact factor actually scored rather than over-generalizing.

---

### 6. Record Retention Mandate
- **claim**: For completed consumer credit applications resulting in adverse action, the creditor must retain the application, written/recorded information used in evaluation (including model inputs and scores), the notice of action taken, and the statement of specific reasons for a minimum of 25 months after notification.
- **source**: 12 CFR § 1002.12(b)(1)(i)-(ii); Official Interpretation 12(b)-2 (computerized decisions require retaining information actually entered and used).
- **status**: supported
- **correction**: Ground retention controls in § 1002.12(b)(1) and Comment 12(b)-2, noting the mandatory 25-month retention period for consumer applications.

---

### 7. Model Revalidation & Governance Controls
- **claim**: The credit scoring model must be periodically revalidated and audited to ensure it maintains statistical soundness and that the reason-generation logic remains accurate over time.
- **source**: 12 CFR § 1002.2(p)(1)(iv); Official Interpretation 2(p)-2 ("The credit scoring system must be revalidated frequently enough to ensure that it continues to meet recognized professional statistical standards for statistical soundness... A creditor is responsible for ensuring its system is validated and revalidated based on the creditor's own data.").
- **status**: supported
- **correction**: Cite § 1002.2(p)(1)(iv) and Comment 2(p)-2 to support ongoing revalidation and audit controls before and during automated deployment.