### Regulation B Legal-Path Analysis

#### 1. Result
The creditor must provide a written adverse action notice to the applicant no later than July 31. Under Regulation B, the notice must state the creditor's actual principal reasons for denial (deposit account overdraft history / four overdrafts in six months, and a 48% debt-to-income ratio). Disclosing credit score key factors does not satisfy Regulation B's specific reasons requirement. The Regulation B disclosures and the required FCRA disclosures may be combined into a single integrated document (modeled on Regulation B Appendix C, e.g., Sample Forms C-1 through C-5), provided the actual denial reasons and the credit score key factors remain clearly distinct.

---

#### 2. Controlling Facts
* **Transaction Type:** U.S. consumer-purpose, unsecured, closed-end personal loan (one applicant, no residential collateral).
* **Application & Decision Dates:** Completed application received on July 1; adverse action decision made on July 10; no notice sent to date.
* **Decision Basis & Data Sources:** The creditor used an Experian consumer report and one numerical credit score, but the actual principal denial reasons were internal deposit account data (four overdrafts in six months) and a verified 48% debt-to-income (DTI) ratio.
* **Score Factors:** The numerical score's key factors differed from the actual denial reasons, and inquiries was the fifth score factor.

---

#### 3. Trigger
* **Completed Application & Adverse Action:** Receipt of a completed credit application followed by a refusal to grant credit on substantially the terms requested (12 C.F.R. §§ 1002.2(c)(1)(i), 1002.9(a)(1)(i)).

---

#### 4. Required Action and Timing
* **Timing:** Under 12 C.F.R. § 1002.9(a)(1)(i) and Official Interpretation 9(a)(1)-1, notification of adverse action must be provided within 30 days after receiving a completed application.
* **Deadline:** Because the application was completed on July 1, the notice must be sent on or before **July 31**.

---

#### 5. Required Content & Separation of Reasons
* **Mandatory Written Content (12 C.F.R. § 1002.9(a)(2), (b)(1)):**
  1. Statement of action taken (denial of credit application).
  2. Creditor's name and address.
  3. Equal Credit Opportunity Act (ECOA) nondiscrimination statement (substantially similar to the model text in § 1002.9(b)(1)).
  4. Name and address of the applicable federal regulatory/enforcement agency administering compliance for the creditor.
  5. Either the statement of specific principal reasons for the adverse action or a compliant disclosure of the right to request reasons within 60 days.
* **Specific Principal Reasons (12 C.F.R. § 1002.9(b)(2) & Official Interpretation 9(b)(2)-1 through 9(b)(2)-9):**
  * Must disclose the factors *actually considered or scored* that caused the denial: (1) internal deposit account overdraft history / repeated overdrafts (4 in 6 months), and (2) excessive debt-to-income ratio (48%).
  * Generic statements (e.g., "internal policy" or "failed to meet qualifying score") are legally insufficient.
* **Separation of Denial Reasons vs. Score Factors:**
  * Under Official Interpretation 9(b)(2)-9, credit score key factors from a consumer reporting agency explain what pulled down the score; they do *not* satisfy the ECOA requirement to disclose the creditor's actual principal reasons for denial.
  * The product UI/notice template must present the Reg B actual reasons and the FCRA credit score key factors in distinct, labeled sections.

---

#### 6. Single Document Integration
* **Permitted:** Yes. Under Official Interpretation 9(b)(2)-9 and Appendix C to 12 C.F.R. Part 1002 (Sample Forms C-1 through C-5), creditors may combine Regulation B and FCRA adverse action disclosures into a single integrated notice.

---

#### 7. Records & Product Controls
Before release, the product team must verify and log:
1. **Decision Payload Snapshot:** The specific underwriting variables evaluated (verified DTI of 48%, internal deposit overdraft count) and the decision timestamp (July 10).
2. **Template Mapping:** Ensure the adverse action notice template dynamically maps the actual underwriting denial reasons to the primary reasons section, separate from the bureau score factor payload.
3. **Delivery & Audit Trail:** Generation timestamp, delivery method (electronic compliant with E-SIGN or written mail), and recipient address.
4. **Record Retention:** Ensure system retention of the completed application, underwriting inputs/outputs, and adverse action notice for at least 25 months (12 C.F.R. § 1002.12).

---

#### 8. Exact Authority
* **12 C.F.R. § 1002.2(c)(1)(i):** Definition of adverse action.
* **12 C.F.R. § 1002.9(a)(1)(i), (a)(2):** 30-day notification timing and mandatory notice content.
* **12 C.F.R. § 1002.9(b)(1), (b)(2):** ECOA notice language and specific principal reasons requirement.
* **12 C.F.R. Part 1002, Supp. I (Official Interpretations):**
  * Comment 9(a)(1)-1 (Timing from completed application).
  * Comments 9(b)(2)-1, 9(b)(2)-2, 9(b)(2)-6, 9(b)(2)-8 (Number, source, and actual basis of reasons).
  * Comment 9(b)(2)-9 (Combined ECOA-FCRA disclosures; score key factors do not substitute for actual denial reasons; Appendix C sample forms C-1 through C-5).
* **Regulation B Appendix C:** Model and sample forms for combined ECOA/FCRA adverse action notices.

---

#### 9. Boundary Issues / Integration Handoff
* **FCRA Regime Handoff:** The specific disclosure requirements triggered by obtaining an Experian consumer report and numerical score (including Experian CRA contact details, 60-day free report notice, dispute rights, score value, score range, score model/date, and disclosing 5 key factors due to inquiries) must be resolved and confirmed under the companion FCRA path analysis before final notice deployment.