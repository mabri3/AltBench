### Executive Summary & Core Legal Conclusions
When you offered $23,000 on a $36,000 application and the consumer did not accept or use the offer, the transaction became an **adverse action** under Regulation B (12 C.F.R. § 1002.2(c)(1)(i)). Because the initial screen showed only the counteroffer without a combined counteroffer and adverse-action notice, the creditor must now deliver a standalone written adverse action notice complying with Regulation B and the FCRA.

---

### 1. Regulation B Requirements & Deadlines
* **Adverse Action Trigger**: Under 12 C.F.R. § 1002.2(c)(1)(i), refusing to grant credit in the amount requested is an adverse action unless the applicant expressly accepts or uses the counteroffer.
* **Timing & Deadline**:
  * The initial counteroffer was timely conveyed within 30 days of receiving the completed application (12 C.F.R. § 1002.9(a)(1)(i)).
  * Because a compliant combined notice (per 12 C.F.R. § 1002.9(a)(1), comment 9(a)(1)-6 / Appendix C Form C-4) was not provided at the time of the counteroffer, the creditor must provide a written adverse-action notice **no later than 90 days after notifying the applicant of the counteroffer** (12 C.F.R. § 1002.9(a)(1)(iv)).
* **Required Notice Contents (12 C.F.R. § 1002.9(a)(2), (b))**:
  1. A statement of the action taken (denial of requested loan amount / unaccepted counteroffer).
  2. Creditor's name and address.
  3. The standard ECOA nondiscrimination notice (§ 1002.9(b)(1)).
  4. Name and address of the creditor’s primary federal enforcement agency (Regulation B Appendix A).
  5. **Specific Principal Reasons** (§ 1002.9(a)(2)(i), (b)(2)) or the right-to-request procedure (§ 1002.9(a)(2)(ii)):
     * Must describe the substantive factors actually considered: e.g., *"Proportion of revolving credit balances to credit limits / High revolving credit utilization"* and *"Repeated nonsufficient funds (NSF) / negative transaction history"*.
     * Reasons must describe the underlying factor rather than referencing vendor names, internal scoring models, or generic "credit report" labels (12 C.F.R. § 1002.9(b)(2), comments 9(b)(2)-2 & 9(b)(2)-9).

---

### 2. FCRA Requirements & Disclosures
* **Known Consumer Report (15 U.S.C. § 1681m(a))**:
  * Because the decision was based in part on a known consumer report, the notice must disclose:
    * The name, address, and toll-free telephone number of the consumer reporting agency (CRA) that furnished the report.
    * A statement that the CRA did not make the credit decision and cannot explain the specific reasons for the decision.
    * The applicant’s right to obtain a free copy of the consumer report from the CRA within 60 days.
    * The applicant’s right to dispute the accuracy or completeness of any information in the report directly with the CRA.
* **No Numerical Credit Score Used**:
  * Because no numerical credit score was used, credit score disclosures under 15 U.S.C. § 1681m(a)(2) and § 1681g(f) (e.g., score value, score range, score date, and key adverse factors) should **not** be included. Note that FCRA key-factor limits do not restrict Regulation B's principal reasons (comment 9(b)(2)-9).
* **Bank-Data Vendor (Two Alternative Branches)**:
  * **Branch A (Vendor is a CRA)**: If the vendor is a CRA and the data constitutes a consumer report, provide the standard § 1681m(a) disclosure for this vendor as well (contact information, 60-day free report right, dispute rights).
  * **Branch B (Vendor is not a CRA)**: If the vendor is not a CRA, because the decision involved personal/consumer credit and was based in part on third-party non-CRA information, 15 U.S.C. § 1681m(b)(1) applies. The notice must include a disclosure of the applicant’s right to submit a written request within 60 days of learning of the adverse action for the nature of the information relied upon, which the creditor must provide within a reasonable time.

---

### 3. Unresolved Facts for Counsel Review
1. **CRA Status of Bank-Data Vendor**: Counsel must examine the vendor contract and data delivery model to confirm whether the vendor is acting as a CRA under 15 U.S.C. § 1681a(f) or providing non-CRA third-party data.
2. **Exact Counteroffer Timestamp**: Verify the exact date the $23,000 offer was communicated to calculate the 90-day deadline under § 1002.9(a)(1)(iv).
3. **Electronic Delivery / E-SIGN Compliance**: If delivering the adverse action notice electronically (e.g., email or applicant portal), confirm valid E-SIGN consent is in place; otherwise, mail a paper notice.
4. **Federal Supervisory Agency**: Identify the correct federal regulator and address for the Appendix A ECOA statement.

---

### 4. Concrete Next Steps
* **Immediate Notice Generation**: Issue a written adverse action notice prior to the 90-day deadline containing all § 1002.9(a)(2) items, the substantive principal reasons, the § 1681m(a) CRA disclosures for the credit bureau, and the appropriate § 1681m(a) or § 1681m(b)(1) disclosure for the bank-data vendor.
* **Product Workflow Optimization**: For future counteroffers, update the UI/decision engine to present a **combined counteroffer and adverse-action notice** (Model Form C-4) at the time of the offer. This satisfies notification requirements upfront and eliminates the need for an unaccepted-counteroffer tracking queue and secondary 90-day notices.