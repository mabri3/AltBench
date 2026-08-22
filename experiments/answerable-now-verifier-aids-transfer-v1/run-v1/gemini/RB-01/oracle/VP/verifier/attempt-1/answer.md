# Source-Grounded Claim Check: RB-01 Claim Ledger

### 1. Process Usability & Untested State
- **claim**: The proposed process cannot be used in its current untested state because TreeSHAP outputs and feature-to-reason mappings have not been validated to confirm they accurately reflect the model's actual decision drivers.
- **source**: 12 C.F.R. § 1002.9(b)(2) ("The statement of reasons for adverse action... must be specific and indicate the principal reason(s) for the adverse action."); Supplement I to Part 1002, Comment 9(b)(2)-2 ("The specific reasons disclosed under §§ 1002.9(a)(2) and (b)(2) must relate to and accurately describe the factors actually considered or scored by a creditor."); Supplement I to Part 1002, Comment 9(b)(2)-4 ("If a creditor bases the denial or other adverse action on a credit scoring system, the reasons disclosed must relate only to those factors actually scored in the system. Moreover, no factor that was a principal reason for adverse action may be excluded from disclosure.").
- **status**: `supported`
- **correction**: Retain negative conclusion in the final answer; ground strictly in 12 C.F.R. § 1002.9(b)(2) and Comments 9(b)(2)-2 and 9(b)(2)-4.

---

### 2. Completed Application Timing
- **claim**: The adverse action notice must be delivered within 30 days of receiving the completed application.
- **source**: 12 C.F.R. § 1002.9(a)(1)(i) ("A creditor shall notify an applicant of action taken within: (i) 30 days after receiving a completed application concerning the creditor's approval of, counteroffer to, or adverse action on the application;"); Supplement I to Part 1002, Comment 9(a)(1)-1 ("Once a creditor has obtained all the information it normally considers in making a credit decision, the application is complete and the creditor has 30 days in which to notify the applicant of the credit decision.").
- **status**: `supported`
- **correction**: Retain the 30-day requirement anchored to receipt of the completed application under § 1002.9(a)(1)(i) and Comment 9(a)(1)-1.

---

### 3. Mandatory Written Notice Disclosures (Action, Creditor Info, ECOA Notice, Agency Info)
- **claim**: The adverse action notice must be in writing and contain a statement of action taken, the creditor's name and address, the statutory ECOA non-discrimination notice, and the name and address of the administering federal regulatory agency.
- **source**: 12 C.F.R. § 1002.9(a)(2) ("A notification given to an applicant when adverse action is taken shall be in writing and shall contain a statement of the action taken; the name and address of the creditor; a statement of the provisions of section 701(a) of the Act; the name and address of the Federal agency that administers compliance with respect to the creditor;"); 12 C.F.R. § 1002.9(b)(1) ("provide a notice that is substantially similar to the following: The Federal Equal Credit Opportunity Act prohibits creditors from discriminating...").
- **status**: `supported`
- **correction**: Retain all four required notice components under § 1002.9(a)(2) and § 1002.9(b)(1).

---

### 4. Statement of Specific Principal Reasons and Reason Count
- **claim**: The notice must state specific principal reasons (typically up to four), or disclose the applicant's right to request reasons within 60 days.
- **source**: 12 C.F.R. § 1002.9(a)(2)(i)–(ii) ("either: (i) A statement of specific reasons for the action taken; or (ii) A disclosure of the applicant's right to a statement of specific reasons within 30 days, if the statement is requested within 60 days of the creditor's notification."); Supplement I to Part 1002, Comment 9(b)(2)-1 ("A creditor must disclose the principal reasons for denying an application or taking other adverse action. The regulation does not mandate that a specific number of reasons be disclosed, but disclosure of more than four reasons is not likely to be helpful to the applicant.").
- **status**: `supported`
- **correction**: Retain the direct reason disclosure requirements and up-to-four reason guideline; ensure the right-to-request alternative notes the required office contact information and 30-day response requirement under § 1002.9(a)(2)(ii).

---

### 5. Scoring Explanation Method & TreeSHAP Validation
- **claim**: TreeSHAP attribution outputs must be empirically tested against the scoring system to verify that negative attributions accurately and consistently identify the principal scored factors.
- **source**: Supplement I to Part 1002, Comment 9(b)(2)-4 ("the reasons disclosed must relate only to those factors actually scored in the system. Moreover, no factor that was a principal reason for adverse action may be excluded from disclosure."); Supplement I to Part 1002, Comment 9(b)(2)-5 ("The regulation does not require that any one method be used for selecting reasons... Any other method that produces results substantially similar to either of these methods is also acceptable under the regulation.").
- **status**: `supported`
- **correction**: Retain validation requirement; cite Comment 9(b)(2)-4 (prohibiting exclusion of principal scored factors) and Comment 9(b)(2)-5 (requiring the reason-selection method to produce substantially similar results to established benchmark methods).

---

### 6. Feature-to-Reason Mapping Specificity & Sample Form Limits
- **claim**: The feature-to-reason mapping dictionary must ensure disclosures are specific, intelligible, and directly descriptive of the underlying factors without substituting broad approximations.
- **source**: Supplement I to Part 1002, Comment 9(b)(2)-2 ("The specific reasons disclosed... must relate to and accurately describe the factors actually considered or scored by a creditor."); Supplement I to Part 1002, Comment 9(b)(2)-3 ("A creditor need not describe how or why a factor adversely affected an applicant. For example, the notice may say 'length of residence' rather than 'too short a period of residence.'"); Appendix C, General Comment 4 ("If the reasons listed on the forms are not the factors actually used, a creditor will not satisfy the notice requirement by simply checking the closest identifiable factor listed.").
- **status**: `supported`
- **correction**: Retain; emphasize that under Appendix C Comment 4 and Comment 9(b)(2)-2, mapping to broader categories cannot distort the specific scored factor, though per Comment 9(b)(2)-3 the notice need not state "how or why" the factor caused denial.

---

### 7. Record Retention Period (25-Month Requirement)
- **claim**: Preserve all completed applications, model inputs, scores, TreeSHAP outputs, mapped reason codes, and issued notices for a minimum of 25 months.
- **source**: None in supplied authority (RB-01.txt excerpt contains only 12 C.F.R. § 1002.9(a), (b), Supplement I to § 1002.9, and Appendix C general comments; § 1002.12 is omitted).
- **status**: `missing`
- **correction**: Remove the specific 25-month statutory citation/claim from the final answer. Retain the recommendation for pipeline audit logging and record tracking as a practical evidentiary control to demonstrate compliance with § 1002.9, but expressly note that specific retention duration rules are outside the supplied authority.

---

### 8. Governance, Anomaly Fallbacks, and Ongoing Monitoring
- **claim**: Implement pipeline anomaly detection with routing to human review, legal/compliance sign-off on the mapping dictionary, and recurring production audits.
- **source**: Supplement I to Part 1002, Comments 9(b)(2)-2, 9(b)(2)-4, and 9(b)(2)-5.
- **status**: `supported`
- **correction**: Retain as recommended operational and compliance controls necessary to maintain compliance with § 1002.9(b)(2) across automated production batches.