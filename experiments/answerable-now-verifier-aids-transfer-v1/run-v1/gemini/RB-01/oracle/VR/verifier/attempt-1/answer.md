## Source-Grounded Claim Check & Verification Ledger

### 1. Process Assessment: Inability to Automate in Current Untested State
- **claim:** The proposed process cannot be used in its current untested state because adverse action notices must state the specific principal reasons actually scored/considered, and unverified TreeSHAP attribution and mapping risk generating inaccurate or misleading reasons.
- **source:** 12 C.F.R. § 1002.9(b)(2) ("must be specific and indicate the principal reason(s) for the adverse action"); Official Interpretation Paragraph 9(b)(2)-2 ("must relate to and accurately describe the factors actually considered or scored"); Official Interpretation Paragraph 9(b)(2)-4 ("reasons disclosed must relate only to those factors actually scored in the system. Moreover, no factor that was a principal reason for adverse action may be excluded from disclosure").
- **status:** supported
- **correction:** Retain the negative determination. Ground the prohibition directly in 12 C.F.R. § 1002.9(b)(2) and Official Interpretations 9(b)(2)-2 and 9(b)(2)-4, emphasizing that post-hoc explainability tools cannot be deployed for automatic adverse action notices until tested to ensure they accurately identify the actual principal scored factors.

---

### 2. Notice Timing & Trigger for Completed Applications
- **claim:** Adverse action notice must be delivered within 30 days of receiving a completed application.
- **source:** 12 C.F.R. § 1002.9(a)(1)(i) ("30 days after receiving a completed application concerning the creditor's approval of, counteroffer to, or adverse action on the application"); Official Interpretation Paragraph 9(a)(1)-1 ("Once a creditor has obtained all the information it normally considers in making a credit decision, the application is complete and the creditor has 30 days in which to notify the applicant of the credit decision").
- **status:** supported
- **correction:** Maintain the 30-day statutory notice timeline under § 1002.9(a)(1)(i) and Comment 9(a)(1)-1 based on the fixed fact that the application is complete.

---

### 3. Required Notice Content: Core Written Elements & Statement of Action Taken
- **claim:** The notice must be in writing and include a statement of action taken (denial) and the name and address of the creditor.
- **source:** 12 C.F.R. § 1002.9(a)(2) ("A notification given to an applicant when adverse action is taken shall be in writing and shall contain a statement of the action taken; the name and address of the creditor...").
- **status:** supported
- **correction:** Retain as mandatory baseline notice elements under 12 C.F.R. § 1002.9(a)(2).

---

### 4. Required Notice Content: ECOA Notice and Administering Agency
- **claim:** The notice must contain the prescribed statutory ECOA non-discrimination statement and the contact details of the administering federal agency.
- **source:** 12 C.F.R. § 1002.9(a)(2) ("a statement of the provisions of section 701(a) of the Act; the name and address of the Federal agency that administers compliance with respect to the creditor"); 12 C.F.R. § 1002.9(b)(1) & Official Interpretation Paragraph 9(b)(1)-1 (requiring "substantially similar" statutory text and appropriate agency details).
- **status:** supported
- **correction:** Maintain as mandatory content under 12 C.F.R. § 1002.9(a)(2) and § 1002.9(b)(1).

---

### 5. Specific Reasons vs. Complete Right-to-Request Path
- **claim:** The notice must provide specific principal reasons (typically up to four) or disclose the right to request reasons within 60 days.
- **source:** 12 C.F.R. § 1002.9(a)(2)(i)–(ii); Official Interpretation Paragraph 9(b)(2)-1 ("The regulation does not mandate that a specific number of reasons be disclosed, but disclosure of more than four reasons is not likely to be helpful to the applicant"); Official Interpretation Paragraph 9(b)(2)-4 ("no factor that was a principal reason for adverse action may be excluded from disclosure").
- **status:** unresolved
- **correction:** Fully specify the two alternate paths under § 1002.9(a)(2). If providing reasons directly under (a)(2)(i), note that while the regulation does not mandate an exact number, more than four is not likely helpful (Comment 9(b)(2)-1), but all true principal factors must be captured (Comment 9(b)(2)-4). If using the right-to-request path under (a)(2)(ii), include the full statutory requirements: the applicant's right to request within 60 days, the creditor's 30-day response requirement, the contact details (name, address, telephone number) of the responsible office, and the right to written confirmation within 30 days if reasons are provided orally.

---

### 6. Reason Selection Methodology & Scoring Systems
- **claim:** Technical validation must verify that TreeSHAP negative attributions accurately and consistently identify the true primary denial drivers.
- **source:** Official Interpretation Paragraph 9(b)(2)-5 ("The regulation does not require that any one method be used for selecting reasons... Various methods will meet the requirements of the regulation... Any other method that produces results substantially similar to either of these methods is also acceptable under the regulation"); Official Interpretation Paragraph 9(b)(2)-4 ("reasons disclosed must relate only to those factors actually scored in the system").
- **status:** supported
- **correction:** Align validation controls with Comment 9(b)(2)-5. Test whether the TreeSHAP selection algorithm produces results substantially similar to recognized regulatory benchmark methods (such as factors falling furthest below benchmark applicant averages) and strictly derives reasons from factors actually scored by the XGBoost model.

---

### 7. Feature Mapping and Sample Form Limits
- **claim:** Reason-mapping dictionary must be reviewed to ensure consumer-facing descriptions are specific and directly descriptive of the underlying factors.
- **source:** Appendix C, Comment 4 ("If the reasons listed on the forms are not the factors actually used, a creditor will not satisfy the notice requirement by simply checking the closest identifiable factor listed... The creditor should either add such other factors to the form or check 'other' and include the appropriate explanation"); Official Interpretation Paragraph 9(b)(2)-2; Official Interpretation Paragraph 9(b)(2)-3 ("A creditor need not describe how or why a factor adversely affected an applicant").
- **status:** supported
- **correction:** Strengthen by citing Appendix C, Comment 4. Clarify that mapping technical feature names to generalized or broader standard categories is non-compliant if it obscures the factor actually considered or merely selects the "closest identifiable factor." However, note per Comment 9(b)(2)-3 and Appendix C, Comment 4 that the notice need only describe the factor itself (e.g., "length of residence") rather than the directional mechanic (e.g., "too short a period of residence").

---

### 8. 25-Month Record Retention Mandate
- **claim:** Preserve completed applications, model inputs, scores, TreeSHAP outputs, mapping tables, and notices for a minimum of 25 months.
- **source:** Missing from supplied official authority (12 C.F.R. § 1002.12 appears only in the non-authority teaching aid; the supplied official authority packet RB-01 contains only 12 C.F.R. § 1002.9(a), (b) and Appendix C general comments).
- **status:** missing
- **correction:** Remove regulatory citations to a 25-month retention rule from legal authority claims. Frame pipeline logging, model version tracking, and attribution capture strictly as internal operational validation, model governance, and compliance audit-trail controls rather than an express statutory requirement from the provided text.