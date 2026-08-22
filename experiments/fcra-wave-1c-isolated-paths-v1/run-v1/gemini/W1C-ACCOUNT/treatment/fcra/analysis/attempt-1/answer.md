# FCRA Legal-Path Analysis: Account Review Credit Line Decrease

### 1. Result
- **Permissible Purpose**: The issuer had a valid permissible purpose to obtain and use the consumer report and credit score during account review to determine continued compliance with account terms under 15 U.S.C. § 1681b(a)(3)(A) and § 1681b(a)(3)(F)(ii).
- **Adverse Action & Notice Duties**: Reducing the credit limit from $5,000 to $500 based on a credit score below 580 constitutes an adverse action under 15 U.S.C. § 1681a(k)(1)(B)(iv). The issuer is subject to mandatory FCRA § 615(a) adverse action notice and credit score disclosure obligations under 15 U.S.C. § 1681m(a).

### 2. Controlling Facts
- The account is an individual, active, open-end consumer credit-card account; the consumer was current and not in default.
- The issuer obtained a consumer report and one numerical credit score during a routine account review.
- The score (< 580) caused a credit line reduction from $5,000 to $500 yesterday.
- The decision was based in whole or in part on information in the consumer report.
- No adverse action notice has been sent to date.

### 3. Trigger
- Taking an action in connection with an account review under § 1681b(a)(3)(F)(ii) that is adverse to the consumer's interests (15 U.S.C. § 1681a(k)(1)(B)(iv)), based in whole or in part on information contained in a consumer report or numerical credit score used in the decision (15 U.S.C. § 1681m(a)).

### 4. Required Action and Timing
- **Required Action**: Provide oral, written, or electronic notice of the adverse action (15 U.S.C. § 1681m(a)(1)) and written or electronic disclosure of the numerical credit score and related score data (15 U.S.C. § 1681m(a)(2)).
- **Timing**: The selected FCRA statutory provisions mandate the notice upon taking adverse action but do not specify a numeric calendar day deadline. Integration with separate legal regimes (e.g., Regulation B) dictates outer delivery timeframes.

### 5. Required Notice Content
Under 15 U.S.C. § 1681m(a) and § 1681g(f), the notice must include:
1. **Adverse Action**: Notice of the adverse action taken (§ 1681m(a)(1)).
2. **CRA Identification**: Name, address, and telephone number of the CRA furnishing the report, including a toll-free number for nationwide CRAs (§ 1681m(a)(3)(A)).
3. **CRA Disclaimer**: A statement that the CRA did not make the decision and cannot provide the specific reasons for the adverse action (§ 1681m(a)(3)(B)).
4. **Free Report Rights**: Notice of the consumer's right under § 1681j to obtain a free copy of the consumer report within 60 days (§ 1681m(a)(4)(A)).
5. **Dispute Rights**: Notice of the right to dispute the accuracy or completeness of report information under § 1681i (§ 1681m(a)(4)(B)).
6. **Credit Score Disclosures (Written/Electronic)**:
   - The numerical credit score used in the decision (§ 1681m(a)(2)(A), § 1681g(f)(2)(A)).
   - The range of possible credit scores under the model used (§ 1681g(f)(1)(B)).
   - All key factors adversely affecting the score, listed in order of importance, not exceeding 4 factors, except that inquiry count must be included as an additional factor if it adversely affected the score (§ 1681g(f)(1)(C), § 1681g(f)(2)(B), § 1681g(f)(9)).
   - The date the score was created (§ 1681g(f)(1)(D)).
   - The name of the entity that provided the credit score or credit file (§ 1681g(f)(1)(E)).

### 6. Records and Product Controls
- **Permissible Purpose Audit Trail**: Maintain system logs linking the report pull to the specific active account, requestor, timestamp, and permissible purpose code (review of account under § 1681b(a)(3)(A) / § 1681b(a)(3)(F)(ii)).
- **Score Factor Separation**: Ensure product data pipelines maintain strict separation between credit score key factors (reasons affecting the CRA score) and the creditor's internal decision reasons.
- **Data Payload Capture**: Automatically archive the credit score, scoring model range, generation date, provider name, and ranked key factor codes from the bureau response.
- **Notice Generation & Dispatch Logging**: Record notice generation, transmission method (mail or E-SIGN compliant electronic delivery), recipient, and delivery timestamps.

### 7. Exact Authority
- **15 U.S.C. § 1681a(k)(1)(A)–(B)**: Adverse action definitions (Authority units A1, A2).
- **15 U.S.C. § 1681m(a)(1)–(4)**: Adverse action and credit score notice duties (Authority units A3, A4, A5, A6).
- **15 U.S.C. § 1681g(f)(1)(B)–(E), (f)(2)(A)–(B), (f)(9)**: Credit score disclosures, definitions, key factor rankings, and inquiry exceptions (Authority units A7, A8, A9, A10).
- **15 U.S.C. § 1681b(a), (a)(3)(A), (a)(3)(F)(ii)**: Permissible purpose for account review (Authority units A24, A25, A26).

### 8. Boundary Issues for Final Integration
- **Regulation B Integration**: FCRA authorities do not specify a numeric delivery deadline (e.g., Reg B's 30-day rule) or govern ECOA principal-reason disclosures; notice combination and delivery timing must be harmonized across regimes during final integration.
- **Regulation V & Notice Combination**: Determination of whether Reg V risk-based pricing rules apply to line decreases and whether combining notices satisfies all statutory headers/layouts must be finalized during full cross-regime assembly.