# Source-Grounded Claim Check Ledger

### Topic 1: Completed-Application Denial, Timing, and Written Notice Path
- **claim**: A creditor denying a completed application must provide written notice of adverse action within 30 days of receiving the completed application.
  - **source**: 12 C.F.R. § 1002.9(a)(1)(i) ("30 days after receiving a completed application concerning the creditor's approval of, counteroffer to, or adverse action on the application") and 12 C.F.R. § 1002.9(a)(2) ("A notification given to an applicant when adverse action is taken shall be in writing").
  - **status**: `supported`
  - **correction**: None; retain the 30-day written notice requirement for completed application denials in the final answer.

- **claim**: The written adverse action notice must contain a statement of action taken, creditor name and address, ECOA notice with administering agency name and address, and either specific principal reasons or disclosure of the right to request reasons within 60 days.
  - **source**: 12 C.F.R. § 1002.9(a)(2), § 1002.9(a)(2)(i)-(ii), and § 1002.9(b)(1) ("shall contain a statement of the action taken; the name and address of the creditor; a statement of the provisions of section 701(a) of the Act; the name and address of the Federal agency that administers compliance with respect to the creditor; and either: (i) A statement of specific reasons... or (ii) A disclosure of the applicant's right to a statement of specific reasons within 30 days, if the statement is requested within 60 days").
  - **status**: `supported`
  - **correction**: Ensure the right-to-request alternative explicitly notes the requirement to include the name, address, and telephone number of the contact office under § 1002.9(a)(2)(ii).

---

### Topic 2: Actual Specific Principal Reasons from a Scoring System
- **claim**: The proposed automated process cannot be used in its current untested state because adverse action reasons must reflect factors actually scored and considered by the model, not unverified approximations.
  - **source**: Official Interpretation Paragraph 9(b)(2)-2 ("The specific reasons disclosed under §§ 1002.9(a)(2) and (b)(2) must relate to and accurately describe the factors actually considered or scored by a creditor") and Official Interpretation Paragraph 9(b)(2)-4 ("If a creditor bases the denial or other adverse action on a credit scoring system, the reasons disclosed must relate only to those factors actually scored in the system. Moreover, no factor that was a principal reason for adverse action may be excluded from disclosure").
  - **status**: `supported`
  - **correction**: None; maintain the negative recommendation barring deployment until TreeSHAP outputs and reason mappings are verified against actual model scoring factors.

- **claim**: Disclosing up to four principal reasons is standard, and the creditor is not required to explain "how or why" a factor adversely affected the applicant.
  - **source**: Official Interpretation Paragraph 9(b)(2)-1 ("The regulation does not mandate that a specific number of reasons be disclosed, but disclosure of more than four reasons is not likely to be helpful to the applicant") and Official Interpretation Paragraph 9(b)(2)-3 ("A creditor need not describe how or why a factor adversely affected an applicant. For example, the notice may say 'length of residence' rather than 'too short a period of residence'").
  - **status**: `supported`
  - **correction**: Explicitly clarify in the final guidance that reason labels need only name the factor (e.g., "length of residence") rather than the directional impact.

- **claim**: Stating that the applicant failed an internal scoring threshold or model policy is insufficient.
  - **source**: 12 C.F.R. § 1002.9(b)(2) ("Statements that the adverse action was based on the creditor's internal standards or policies or that the applicant... failed to achieve a qualifying score on the creditor's credit scoring system are insufficient").
  - **status**: `missing` (omitted from the draft's core findings).
  - **correction**: Add an explicit note in the final answer cautioning the team that generic statements such as "failed credit score model" violate § 1002.9(b)(2).

---

### Topic 3: Reason-Selection Method, Principal-Factor Coverage, and Sample-Form Limits
- **claim**: The creditor must use an approved method for selecting principal reasons from a scoring system (e.g., comparing applicant factor scores against passing/average scores or a substantially similar method).
  - **source**: Official Interpretation Paragraph 9(b)(2)-5 ("The regulation does not require that any one method be used for selecting reasons... One method is to identify the factors for which the applicant's score fell furthest below the average score... Any other method that produces results substantially similar to either of these methods is also acceptable under the regulation").
  - **status**: `missing` (omitted from the draft's legal assessment).
  - **correction**: Incorporate Official Interpretation Paragraph 9(b)(2)-5 into the validation criteria, requiring the engineering team to confirm that TreeSHAP attribution ranking produces results substantially similar to established regulatory benchmark methods.

- **claim**: Broadly mapping model features to generic reasons or sample form categories without ensuring exact correspondence satisfies Regulation B.
  - **source**: Appendix C General Comment 4 ("If the reasons listed on the forms are not the factors actually used, a creditor will not satisfy the notice requirement by simply checking the closest identifiable factor listed... The creditor should either add such other factors to the form or check 'other' and include the appropriate explanation").
  - **status**: `contradicted`
  - **correction**: Correct the draft to emphasize that mapping technical features to "broader consumer-facing reason codes" cannot merely select the nearest broad category from Appendix C sample forms if it obscures or misstates the factor actually scored.

---

### Topic 4: Explanation-to-Wording Controls and Pre-Automation Requirements
- **claim**: Pre-automation controls must include explainability validation (testing correlations/interactions), feature mapping QA, fallback routing, and counsel sign-off on the taxonomy.
  - **source**: Official Interpretation Paragraph 9(b)(2)-2, Paragraph 9(b)(2)-4, and Appendix C General Comments 3–4 (requiring accurate factor identification and proper customization of reason checklists).
  - **status**: `supported`
  - **correction**: Retain these technical, product, and legal controls as prerequisite steps before enabling automated dispatch.

- **claim**: Regulation B requires retaining all completed applications, model inputs, and SHAP logs for a minimum of 25 months.
  - **source**: None in the supplied authority (12 C.F.R. § 1002.12 is not included in the provided excerpts of RB-01.txt).
  - **status**: `unresolved` / `missing` from supplied official text.
  - **correction**: Remove reference to a specific "25-month" statutory retention mandate under supplied authority; frame record retention and audit trail logging as operational best-practice controls rather than an explicit rule from the provided text.