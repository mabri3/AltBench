# Source-Grounded Claim Check Ledger

### Topic 1: Completed-Application Denial, Timing, and Complete Notice Path
- **claim**: A creditor taking adverse action on a completed consumer credit application must deliver a written notice within 30 days of receiving the completed application.
  - **source**: 12 C.F.R. § 1002.9(a)(1)(i) ("A creditor shall notify an applicant of action taken within ... 30 days after receiving a completed application concerning the creditor's approval of, counteroffer to, or adverse action on the application"); Comment 9(a)(1)-1.
  - **status**: `supported`
  - **correction**: Maintain 30-day post-receipt deadline in the final response.

- **claim**: The adverse action notice must contain a statement of action taken, creditor name/address, ECOA nondiscrimination notice with federal enforcement agency info, and either specific principal reasons or the right to request reasons.
  - **source**: 12 C.F.R. § 1002.9(a)(2), § 1002.9(b)(1).
  - **status**: `supported`
  - **correction**: Ensure the final answer sets forth the full two-prong option under § 1002.9(a)(2): direct written disclosure of specific principal reasons under § 1002.9(a)(2)(i), or the full right-to-request disclosure under § 1002.9(a)(2)(ii) (including 60-day request window, 30-day response duty, contact info, and right to written confirmation if given orally).

---

### Topic 2: Actual Specific Principal Reasons from a Credit Scoring System
- **claim**: Adverse action reasons must be specific and accurately describe the factors actually scored and considered by the credit scoring system; failure to achieve a qualifying score or internal policies is insufficient.
  - **source**: 12 C.F.R. § 1002.9(b)(2) ("The statement of reasons ... must be specific and indicate the principal reason(s) ... Statements that the adverse action was based on the creditor's internal standards or policies or that the applicant ... failed to achieve a qualifying score ... are insufficient"); Comment 9(b)(2)-2; Comment 9(b)(2)-4 ("reasons disclosed must relate only to those factors actually scored in the system. Moreover, no factor that was a principal reason for adverse action may be excluded from disclosure").
  - **status**: `supported`
  - **correction**: State clearly that the XGBoost model's actual scored features driving the negative decision must form the basis of the disclosed reasons.

- **claim**: The creditor cannot currently automate notices because TreeSHAP and the mapping dictionary have not been tested/validated to confirm they identify the actual principal scoring factors.
  - **source**: 12 C.F.R. § 1002.9(b)(2); Official Interpretation 9(b)(2)-2 ("The specific reasons disclosed ... must relate to and accurately describe the factors actually considered or scored by a creditor"); Appendix C, Paragraph 4.
  - **status**: `supported`
  - **correction**: Affirm the negative recommendation: do not automate until empirical validation proves the post-hoc TreeSHAP output and reason mappings accurately reflect the actual scoring factors.

---

### Topic 3: Reason-Selection Method, Principal-Factor Coverage, and Sample-Form Limits
- **claim**: Disclosing up to four principal reasons is typical/recommended under Regulation B.
  - **source**: 12 C.F.R. Supplement I, Comment 9(b)(2)-1 ("The regulation does not mandate that a specific number of reasons be disclosed, but disclosure of more than four reasons is not likely to be helpful to the applicant").
  - **status**: `supported`
  - **correction**: Clarify that while four reasons is an established regulatory benchmark for consumer utility, Regulation B does not strictly mandate a specific number, but requires all true principal factors to be covered without exclusion (Comment 9(b)(2)-4).

- **claim**: Reason selection for scoring models can use any statistically sound method that identifies factors falling furthest below benchmark averages, and mapping to broad sample reasons cannot substitute for actual factors.
  - **source**: 12 C.F.R. Supplement I, Comment 9(b)(2)-5; Appendix C, Paragraph 4 ("If the reasons listed on the forms are not the factors actually used, a creditor will not satisfy the notice requirement by simply checking the closest identifiable factor listed").
  - **status**: `supported`
  - **correction**: Emphasize in the final answer that broad reason-code mappings must not distort or obscure the actual scored factors.

---

### Topic 4: Technical Controls and Record Retention Before Automation
- **claim**: The creditor must preserve completed applications, scoring inputs, reasons, and notices for a minimum of 25 months.
  - **source**: 12 C.F.R. § 1002.12(b)(1) ("For 25 months ... after the date that a creditor notifies an applicant of action taken ... the creditor shall retain ... Any application ... written or recorded information used in evaluating the application ... A copy of ... The notification of action taken; and The statement of specific reasons"); Comment 12(b)-1, Comment 12(b)-2.
  - **status**: `supported`
  - **correction**: Include the 25-month record retention requirement and regeneration capabilities for computerized decisions under § 1002.12(b) as mandatory operational controls before going live.