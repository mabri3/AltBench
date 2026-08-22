### 1. Material Legal & Regulatory Issues

* **Adverse Action Triggered Under Regulation B (ECOA):**
  Under 12 C.F.R. § 1002.2(c)(1)(i), offering $23,000 on a $36,000 application is a counteroffer (refusal to grant credit in substantially the amount requested). Because the applicant did not expressly accept or use the counteroffer, and the lender did not provide a combined counteroffer and adverse action notice at the time of the offer (Comment 9(a)(1)-6), an adverse action has occurred requiring written notification under 12 C.F.R. § 1002.9(a)(1)(iv).

* **Adverse Action Triggered Under FCRA:**
  Under 15 U.S.C. § 1681a(k)(1)(A) and § 1681m(a), taking adverse action based in whole or in part on information in a consumer report triggers mandatory FCRA user disclosures.

* **Credit Score Disclosures:**
  Because the lender confirmed that **no numerical credit score was used** in taking adverse action, credit score disclosures and key factor score disclosures under 15 U.S.C. § 1681m(a)(2) and § 1681g(f) are **not** required.

* **Electronic Delivery (E-SIGN Act):**
  Regulation B notices must be in writing (12 C.F.R. § 1002.9(a)(2)). Under 15 U.S.C. § 7001(c), electronic delivery is valid only if the applicant provided compliant affirmative consent with proper hardware/software disclosures. If E-SIGN consent was not obtained, notice must be delivered via mail.

---

### 2. Required Notices & Content

1. **Regulation B Content (12 C.F.R. § 1002.9(a)(2), (b)):**
   * Statement of action taken (denial of the requested $36,000 loan / unaccepted counteroffer).
   * Name and address of the creditor.
   * ECOA anti-discrimination notice (§ 1002.9(b)(1)).
   * Name and address of the creditor's federal regulatory oversight agency (e.g., CFPB, FDIC, OCC, FTC).
   * **Specific Principal Reasons:** Must state the actual factors considered (Comment 9(b)(2)-2):
     - High revolving-credit utilization.
     - Insufficient funds / repeated nonsufficient funds (NSF) history in deposit records.
     *(Alternatively, provide disclosure of the right to request reasons within 60 days under § 1002.9(a)(2)(ii)).*

2. **FCRA § 615(a) Disclosures for Known Consumer Report (15 U.S.C. § 1681m(a)):**
   * Identification of the CRA that supplied the credit report (name, physical address, and toll-free telephone number).
   * Statement that the CRA did not make the credit decision and cannot provide reasons for the denial.
   * Notice of the applicant's right to obtain a free copy of the consumer report from the CRA within 60 days (15 U.S.C. § 1681j).
   * Notice of the applicant's right to dispute the accuracy or completeness of the report with the CRA (15 U.S.C. § 1681i).

3. **FCRA Disclosures for Bank-Data Vendor:**
   * **If the vendor is a CRA (15 U.S.C. § 1681a(f)):** Provide standard § 615(a) CRA disclosures (contact info, free report within 60 days, dispute rights) for this vendor alongside the credit bureau.
   * **If the vendor is NOT a CRA (15 U.S.C. § 1681m(b)(1)):** Disclose the applicant's right to submit a written request within 60 days to learn the nature of the information obtained from third parties other than CRAs.

---

### 3. Statutory & Regulatory Deadlines

* **Regulation B Adverse Action Notice:** Must be sent within **90 days** after notifying the applicant of the counteroffer (12 C.F.R. § 1002.9(a)(1)(iv)).
* **Right-to-Request Response (if applicable):** If the creditor provides the right to request reasons rather than direct reasons, reasons must be provided within **30 days** of receiving a timely written request (12 C.F.R. § 1002.9(a)(2)(ii)).
* **FCRA § 615(b)(1) Response (if vendor is non-CRA):** Disclose nature of third-party information within a **reasonable period of time** following receipt of consumer's written request received within 60 days.

---

### 4. Unresolved Facts & Assumptions

* **Vendor Legal Classification:** Whether the bank-data vendor constitutes a CRA under 15 U.S.C. § 1681a(f) (regularly assembling/evaluating consumer data for fees to furnish consumer reports) vs. a direct data connector/aggregator.
* **Date Counteroffer Communicated:** Exact calendar date the $23,000 offer was presented on screen to determine the 90-day deadline.
* **E-SIGN Status:** Whether the applicant completed a valid E-SIGN consent workflow during application onboarding.
* *Assumption:* The loan is for personal, family, or household purposes (consumer credit under 12 C.F.R. § 1002.2(h)), and the applicant has not subsequently accepted or drawn down the $23,000 offer.

---

### 5. Concrete Next Steps

1. **Immediate Notice Dispatch:** Issue a combined ECOA/FCRA adverse action notice prior to the 90-day deadline from the counteroffer date (using CFPB Regulation B Appendix C Model Form C-1/C-4 as guidance). If E-SIGN consent is unverified, send via physical mail.
2. **Vendor Assessment:** Review the contract and operational model of the bank-data vendor to determine whether to include § 615(a) CRA disclosures or § 615(b)(1) third-party disclosures.
3. **Product Workflow Redesign:** Update the UI/workflow to include a **combined counteroffer and adverse action notice** (12 C.F.R. § 1002.9(a)(1), Comment 9(a)(1)-6) immediately when counteroffers are rendered, eliminating secondary tracking and 90-day follow-up notices.