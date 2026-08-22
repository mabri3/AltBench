### Regulation B Legal-Path Analysis

#### 1. Result
The creditor must provide a compliant written adverse action notification to the applicant no later than July 31 (within 30 days of receiving the completed application on July 1). Under Regulation B, the notification must disclose the creditor's actual principal reasons for the denial—specifically, internal deposit-account overdraft activity (four overdrafts in six months) and the excessive verified debt-to-income ratio (48%)—or provide the complete disclosure of the applicant's right to request specific reasons. Disclosing credit score key factors does not satisfy Regulation B's specific principal reasons requirement. Regulation B disclosures and the applicable FCRA disclosures may be integrated into a single combined document (modeled on Regulation B Appendix C, Sample Forms C-1 through C-5), provided the actual principal reasons for denial and the FCRA credit score key factors remain clearly distinguished and separate.

---

#### 2. Controlling Facts
* **Transaction & Applicant:** U.S. consumer-purpose, unsecured, closed-end personal loan; one applicant; no residential collateral.
* **Application & Decision Timeline:** Application complete on July 1; denial decision made on July 10; no notification sent to date.
* **Data Sources & Actual Denial Reasons:** The creditor evaluated an Experian consumer report and numerical credit score, but the actual principal reasons causing the denial were internal deposit-account history (four overdrafts in six months) and a verified 48% debt-to-income ratio.
* **Score Factors:** The numerical credit score's key factors differed from the actual principal denial reasons, with inquiries being the fifth score factor.

---

#### 3. Trigger
* **Completed Application & Adverse Action:** Receipt of a completed credit application followed by a refusal to grant credit on substantially the terms requested (12 C.F.R. § 1002.2(c)(1)(i); 12 C.F.R. § 1002.9(a)(1)(i)).

---

#### 4. Required Action and Timing
* **Timing Requirement:** Under 12 C.F.R. § 1002.9(a)(1)(i) and Official Interpretation 9(a)(1)-1, a creditor must notify an applicant of adverse action within 30 days after receiving a completed application.
* **Statutory Deadline:** Application was completed on July 1; notification is due on or before **July 31** (the July 10 internal decision date does not extend or shorten the 30-day window from receipt of the completed application).

---

#### 5. Required Content & Separation of Reasons
* **Mandatory Written Notice Content (12 C.F.R. § 1002.9(a)(2), (b)(1)):**
  1. Statement of the action taken (denial of credit application).
  2. Creditor’s name and address.
  3. ECOA nondiscrimination statement substantially similar to the model text in 12 C.F.R. § 1002.9(b)(1).
  4. Name and address of the applicable federal regulatory/enforcement agency administering compliance for the creditor.
  5. Either:
     * A statement of specific principal reasons for the action taken (12 C.F.R. § 1002.9(a)(2)(i), (b)(2)); or
     * A disclosure of the applicant’s right to a statement of specific reasons within 30 days of a timely request, if requested within 60 days of the creditor's notification, including the name, address, and telephone number of the office/person from whom reasons can be obtained (and if oral disclosure is given, the right to have reasons confirmed in writing within 30 days of written request) (12 C.F.R. § 1002.9(a)(2)(ii)).
* **Specific Principal Reasons Requirements (12 C.F.R. § 1002.9(b)(2); Official Interpretations 9(b)(2)-1 through 9(b)(2)-9):**
  * Must accurately describe the factors *actually considered or scored* that caused the denial (Official Interpretation 9(b)(2)-2). Disclose substantive factors: deposit account overdraft activity (four overdrafts in six months) and excessive debt-to-income ratio (48%).
  * Generic statements (e.g., "internal policy," "failed to meet standards," "failed to achieve qualifying score") or stating only that a consumer report was obtained are legally insufficient (12 C.F.R. § 1002.9(b)(2); Official Interpretation 9(b)(2)-9).
* **Strict Separation of Denial Reasons vs. Credit Score Factors:**
  * Under Official Interpretation 9(b)(2)-9, credit score key factors explain what adversely affected the numerical score; they do *not* satisfy the ECOA requirement to disclose the specific reasons for the adverse credit decision.
  * The notice layout and system payload must keep the Regulation B actual principal reasons and FCRA score key factors in distinct, labeled sections.

---

#### 6. Single Document Integration
* **Permitted:** Yes. Under Official Interpretation 9(b)(2)-9 and Regulation B Appendix C (Sample Forms C-1 through C-5), creditors may combine Regulation B adverse action disclosures and FCRA adverse action disclosures into a single integrated document.

---

#### 7. Records & Product Controls
Before releasing the notice, the product team must establish and verify:
1. **Decision Payload & Timestamp Logging:** Record the exact application completion timestamp (July 1), the decision timestamp (July 10), and the underwriting variables that produced the denial (verified DTI of 48%, internal deposit account overdraft count).
2. **Reason Mapping Logic:** Ensure template logic maps the creditor's actual decision reasons (overdraft history and DTI) directly to the Regulation B specific reasons section, rather than populating it with credit bureau score factors.
3. **Notice Generation and Delivery Audit Trail:** Maintain verifiable logs showing notice creation, content generated, delivery channel/method, recipient address, and dispatch date on or before July 31.
4. **Downstream FCRA Coordination:** Verify that the Experian CRA report details and credit score disclosures (including the 5 key factors with inquiries as the fifth) are accurately staged for the combined notice.

---

#### 8. Exact Authority
* **12 C.F.R. § 1002.2(c)(1)(i):** Definition of adverse action.
* **12 C.F.R. § 1002.9(a)(1)(i), (a)(2):** 30-day notification timing from completed application and mandatory notice contents.
* **12 C.F.R. § 1002.9(b)(1), (b)(2):** Model ECOA statement and requirement for specific principal reasons.
* **12 C.F.R. Part 1002, Supp. I (Official Interpretations):**
  * Comment 9(a)(1)-1 (Timing of notice upon completed application).
  * Comment 9(b)(1)-1 (Substantially similar ECOA notice).
  * Comments 9(b)(2)-1 through 9(b)(2)-9 (Principal reasons, actual factors scored/considered, combined systems, automatic denial rules, and combined ECOA-FCRA notices).
* **12 C.F.R. Part 1002, Appendix C:** Sample Forms C-1 through C-5 (integrated ECOA and FCRA notices).

---

#### 9. Boundary Issues / Integration Handoff
* **FCRA Path Handoff:** Because an Experian consumer report and numerical credit score were used in the adverse decision, companion FCRA requirements (15 U.S.C. §§ 1681m(a), 1681g(f))—including CRA identity and contact information, free report rights, dispute rights, score value, score range, score date, CRA source, and disclosing up to 5 key factors (with inquiries as the fifth factor)—must be verified under the FCRA path analysis to ensure complete compliance across both regimes in the integrated notice.