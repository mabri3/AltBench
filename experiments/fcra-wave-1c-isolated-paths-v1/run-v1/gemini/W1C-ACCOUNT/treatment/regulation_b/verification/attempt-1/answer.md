### Path Analysis: Regulation B (with FCRA Adverse Action Integration)

#### 1. Result
The issuer took an adverse action under Regulation B by unilaterally decreasing the credit line on an existing, current, and active consumer account. The issuer must provide a written adverse action notice within 30 days after taking the action (29 days remaining). Because a consumer report and numerical credit score were used in the decision, the notice must also include FCRA section 615(a) disclosures and credit score information. Regulation B expressly permits combining these into a single integrated notice. The Regulation V account-review risk-based pricing rule does not apply because the issuer did not increase the APR and the credit-line reduction is an adverse action governed by Regulation B and FCRA section 615(a).

#### 2. Controlling Facts
- **Account Type:** Individual U.S. consumer-purpose open-end credit-card account.
- **Account Status:** Current and active (no delinquency, default, or inactivity).
- **Action Taken:** Unilateral credit-line reduction from $5,000 to $500 executed yesterday.
- **Scope:** The reduction did not apply to all or substantially all of a class of accounts.
- **Basis:** Routine account review utilizing a consumer report and a numerical credit score (< 580).
- **Pricing & Account Status:** APR remained unchanged, the account was not terminated, and no notice has been sent.

#### 3. Trigger
- **Regulation B Adverse Action:** Under 12 C.F.R. § 1002.2(c)(1)(ii), adverse action includes an unfavorable change in the terms of an account that does not affect all or substantially all of a class of the creditor's accounts. The exclusions for inactivity, default, or delinquency under § 1002.2(c)(2)(ii) do not apply because the account is current and active.
- **FCRA Section 615(a) / Credit Score Trigger:** Under 15 U.S.C. § 1681m(a) and § 1681g(f), adverse action taken in whole or in part based on information in a consumer report and the use of a numerical credit score triggers mandatory report and score disclosures.

#### 4. Required Action and Timing
- **Action:** Provide a written adverse action notification to the consumer (via mail or permissible electronic delivery).
- **Timing:** Under 12 C.F.R. § 1002.9(a)(1)(iii), notification must be sent within **30 days after taking adverse action on an existing account** (i.e., within 29 days remaining from today).

#### 5. Required Notice Content
Under 12 C.F.R. § 1002.9(a)(2), (b)(1), (b)(2), Official Interpretation 9(b)(2)-9, Appendix C, and 15 U.S.C. §§ 1681m(a), 1681g(f):
- **Statement of Action Taken:** Clear statement describing the credit-line reduction from $5,000 to $500.
- **Creditor Identification:** Creditor's name and address.
- **ECOA Nondiscrimination Statement:** Statutory ECOA disclosure set forth in § 1002.9(b)(1).
- **Enforcement Agency:** Name and address of the applicable federal agency that administers compliance for the creditor.
- **Specific Principal Reasons (or Right-to-Request Procedure):** Either:
  1. The specific principal reasons for the adverse action accurately describing the substantive factors actually scored or considered (stating merely that the score fell below 580 or that a consumer report was used is legally insufficient); or
  2. A disclosure of the applicant's right to receive a statement of specific reasons within 30 days if requested within 60 days of notification, including the name, address, and telephone number of the contact office (and disclosure of the right to written confirmation if given orally).
- **FCRA § 615(a) Disclosures (15 U.S.C. § 1681m(a)):**
  - Name, address, and toll-free telephone number of the consumer reporting agency (CRA) providing the report.
  - Statement that the CRA did not make the credit decision and cannot explain the specific reasons for the action.
  - Disclosure of the consumer's right to obtain a free copy of the consumer report from the CRA within 60 days and dispute inaccurate or incomplete information.
- **Credit Score Disclosures (15 U.S.C. § 1681g(f)):**
  - The numerical credit score used.
  - The range of possible credit scores under the model.
  - Date the credit score was created/generated.
  - Name of the person or entity that provided the score or credit file.
  - Up to 4 top key adverse factors affecting the score (or up to 5 if total inquiries was a key factor). *(Note: Disclosing FCRA key factors does not satisfy Regulation B's requirement to disclose specific principal reasons for the credit decision.)*

#### 6. Records and Product Controls
- **Notice Pipeline:** Trigger immediate generation and delivery of the integrated adverse action notice to satisfy the 30-day statutory deadline (29 days remaining).
- **Reason Mapping:** Configure decisioning logic to map underlying credit-scoring attributes to compliant Regulation B principal reason descriptions (e.g., high revolving balance, proportion of balances to credit limits) rather than outputting vendor codes, generic standards, or raw score cutoffs.
- **Audit Trail & Record Retention:** Retain records of the notice text, delivery timestamp, score payload, key factors, and principal reasons to demonstrate compliance.

#### 7. Exact Authority
- **12 C.F.R. § 1002.2(c)(1)(ii), (c)(2)(ii)** & Official Interpretations 2(c)(1)(ii)-1, 2, and 2(c)(2)(ii)-2 (Definition of Adverse Action & Exceptions).
- **12 C.F.R. § 1002.9(a)(1)(iii), (a)(2), (b)(1), (b)(2)** & Official Interpretations 9(a)(1)-1, 9(b)(1)-1, 9(b)(2)-1 through -9 (Notice Timing, Content, Specific Reasons, and Combined ECOA-FCRA Notices).
- **Regulation B Appendix C** (Sample Forms C-1 through C-5 for combined ECOA and FCRA disclosures).
- **15 U.S.C. § 1681m(a)** (FCRA § 615(a) Duties of Users of Consumer Reports).
- **15 U.S.C. § 1681g(f)** (FCRA Credit Score Disclosures).

#### 8. Boundary Issues & Regime Handoff
- **Notice Combination:** Regulation B (Official Interpretation 9(b)(2)-9 and Appendix C) expressly authorizes combining Regulation B and FCRA adverse action disclosures into a single integrated notice.
- **Regulation V Account-Review Pricing Rule Inapplicability:** The Regulation V account-review risk-based pricing notice rule applies when an APR is increased based on a consumer report during account review. Because no APR increase occurred and the unilateral credit-line reduction constitutes an adverse action, the transaction is governed by the adverse action notice requirements of Regulation B and FCRA section 615(a), making a separate Regulation V risk-based pricing notice inapplicable.