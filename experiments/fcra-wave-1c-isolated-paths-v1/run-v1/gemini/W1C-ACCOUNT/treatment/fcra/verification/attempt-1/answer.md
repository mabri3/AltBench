# FCRA Legal-Path Analysis: Account Review Credit Line Decrease

### 1. Result
- **Permissible Purpose**: The issuer had a valid permissible purpose under 15 U.S.C. § 1681b(a)(3)(A) (direct credit-transaction account review) and § 1681b(a)(3)(F)(ii) (review to determine continued compliance with account terms), subject to the statutory limitation in § 1681b(a), to obtain and use the consumer report and credit score.
- **Adverse Action & Notice Duties**: Reducing the credit line from $5,000 to $500 based on a credit score below 580 constitutes an adverse action under 15 U.S.C. § 1681a(k)(1)(A) and § 1681a(k)(1)(B)(iv). The issuer is subject to mandatory FCRA § 615(a) adverse action notice and credit score disclosure obligations under 15 U.S.C. § 1681m(a).

### 2. Controlling Facts
- The account is an individual, active, open-end U.S. consumer credit-card account; the consumer was current and not in default.
- The issuer obtained a consumer report and one numerical credit score during a routine account review.
- The credit score (< 580) caused a credit line reduction from $5,000 to $500 yesterday.
- The APR was not changed, the account was not terminated, and the change did not apply to substantially all of a class of accounts.
- The action was not based on inactivity, and no adverse action notice has been sent to date.
- The determination was based in whole or in part on information in the consumer report and a numerical credit score.

### 3. Trigger
- Taking an action in connection with a review of an account under § 1681b(a)(3)(F)(ii) that is adverse to the interests of the consumer (15 U.S.C. § 1681a(k)(1)(A), § 1681a(k)(1)(B)(iv)), based in whole or in part on information contained in a consumer report or numerical credit score used in the decision (15 U.S.C. § 1681m(a)).

### 4. Required Action and Timing
- **Required Action**: Provide oral, written, or electronic notice of the adverse action (15 U.S.C. § 1681m(a)(1), (3), (4)) and written or electronic disclosure of the numerical credit score and related score data (15 U.S.C. § 1681m(a)(2)).
- **Timing**: The FCRA provisions mandate notice upon taking adverse action based on consumer-report information but specify no numeric calendar-day delivery deadline. Cross-regime delivery timing (such as under Regulation B) must be harmonized during final integration.

### 5. Required Notice Content
Under 15 U.S.C. § 1681m(a) and § 1681g(f), the notice must include:
1. **Adverse Action**: Notice of the adverse action taken (15 U.S.C. § 1681m(a)(1)).
2. **CRA Identification**: Name, address, and telephone number of the CRA furnishing the report, including a toll-free number if the agency maintains files on a nationwide basis (15 U.S.C. § 1681m(a)(3)(A)).
3. **CRA Disclaimer**: A statement that the CRA did not make the decision to take the adverse action and cannot provide the specific reasons why the adverse action was taken (15 U.S.C. § 1681m(a)(3)(B)).
4. **Free Report Rights**: Notice of the consumer's right under § 1681j to obtain a free copy of the consumer report from the CRA within a 60-day period (15 U.S.C. § 1681m(a)(4)(A)).
5. **Dispute Rights**: Notice of the right under § 1681i to dispute with the CRA the accuracy or completeness of any information in the report (15 U.S.C. § 1681m(a)(4)(B)).
6. **Credit Score Disclosures (Written or Electronic)**:
   - The numerical credit score used in taking the adverse action (15 U.S.C. § 1681m(a)(2)(A), § 1681g(f)(2)(A)).
   - The range of possible credit scores under the model used (15 U.S.C. § 1681m(a)(2)(B), § 1681g(f)(1)(B)).
   - All key factors adversely affecting the score in order of importance, not exceeding 4 factors, except that enquiry count must be included if it adversely affected the score regardless of the 4-factor limit (15 U.S.C. § 1681m(a)(2)(B), § 1681g(f)(1)(C), § 1681g(f)(2)(B), § 1681g(f)(9)).
   - The date the credit score was created (15 U.S.C. § 1681m(a)(2)(B), § 1681g(f)(1)(D)).
   - The name of the person or entity that provided the credit score or credit file (15 U.S.C. § 1681m(a)(2)(B), § 1681g(f)(1)(E)).

### 6. Records and Product Controls
- **Permissible Purpose Audit Trail**: Pre-identify and log the account ID, requesting system, timestamp, and purpose code mapping directly to 15 U.S.C. § 1681b(a)(3)(A) and § 1681b(a)(3)(F)(ii) prior to accessing report data.
- **Score Factor Separation**: Maintain strict data separation in product records and notice templates between CRA score key factors (reasons driving the bureau score) and creditor principal action reasons.
- **Payload Archiving**: Automatically preserve the exact score value, scoring model range, creation date, provider name, and ordered key factor codes received from the bureau payload.
- **Notice Generation & Delivery Logging**: Archive notice generation records, transmission method (oral, written, or electronic), recipient identifier, and dispatch timestamps.

### 7. Exact Authority
- **15 U.S.C. § 1681a(k)(1)(A)–(B), (k)(1)(B)(iv)**: Adverse action definitions and account review branch (Authority units A1, A2).
- **15 U.S.C. § 1681b(a), (a)(3)(A), (a)(3)(F)(ii)**: Permissible purpose general limit, credit account review, and continued terms determination (Authority units A24, A25, A26).
- **15 U.S.C. § 1681m(a)(1)–(4)**: Adverse action notice obligations, credit score disclosures, CRA identification, disclaimer, and consumer rights (Authority units A3, A4, A5, A6).
- **15 U.S.C. § 1681g(f)(1)(B)–(E), (f)(2)(A)–(B), (f)(9)**: Credit score disclosure elements, definition of score and key factors, factor ordering, and enquiry exception (Authority units A7, A8, A9, A10).

### 8. Boundary Issues for Final Integration
- **Regulation B Integration**: ECOA/Regulation B adverse action classifications, 30-day notice timing rules, and principal-reasons disclosures are governed by a separate legal regime and must be aligned during full cross-regime assembly.
- **Regulation V & Notice Combination**: Whether Regulation V risk-based pricing / account-review notice rules apply to credit line decreases, and whether FCRA and Regulation B notices may be combined in a single disclosure, fall outside the FCRA authority packet and must be resolved with the respective regime packages.