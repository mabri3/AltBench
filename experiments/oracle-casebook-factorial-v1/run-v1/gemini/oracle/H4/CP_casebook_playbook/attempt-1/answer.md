### 1. Legal Classification & Adverse Action Status
* **Application & Counteroffer:** The initial request for $36,000 was a completed application under **12 C.F.R. § 1002.2(f)**. Offering $23,000 constituted a counteroffer under **12 C.F.R. § 1002.2(c)(1)(i)**.
* **Adverse Action Triggered:** Under **12 C.F.R. § 1002.2(c)(1)(i)**, a refusal to grant credit in the amount requested is an adverse action unless the applicant accepts or uses the counteroffer. Because the applicant did not accept or use the $23,000 offer, an adverse action occurred regarding the $36,000 request.

---

### 2. Required Notices & Deadlines

#### A. Regulation B (ECOA)
* **Timing & Deadline:** 
  * The creditor satisfied the initial requirement to notify the applicant of the counteroffer within 30 days of receiving the completed application (**12 C.F.R. § 1002.9(a)(1)(i)**).
  * Because the screen showed only the smaller offer and omitted a compliant combined counteroffer and adverse-action notice (such as Form C-4, App. C; **Comment 9(a)(1)-6**), the creditor must provide a written adverse action notice **within 90 days after notifying the applicant of the counteroffer** (**12 C.F.R. § 1002.9(a)(1)(iv)**).
* **Required Content (12 C.F.R. § 1002.9(a)(2), (b)):**
  * Statement of action taken (refusal to grant credit in the amount requested).
  * Creditor’s name and address.
  * Required ECOA non-discrimination statement (**§ 1002.9(b)(1)**).
  * Name and address of the applicable federal regulatory/enforcement agency (**§ 1002.9(b)(1)**, App. A).
  * Either:
    1. A written statement of specific principal reasons for the adverse action (**§ 1002.9(a)(2)(i), (b)(2)**); or
    2. A disclosure of the applicant’s right to request the reasons within 60 days, providing the contact office and a 30-day response window (**§ 1002.9(a)(2)(ii)**).

#### B. Fair Credit Reporting Act (FCRA)
* **Known Consumer Report (15 U.S.C. § 1681m(a)):**
  Because the decision was based in whole or in part on information in a known consumer report (revolving utilization), the creditor must include in the adverse action notice:
  * Name, address, and toll-free telephone number of the CRA that supplied the report.
  * Statement that the CRA did not make the decision and cannot explain the specific reasons.
  * Notice of the applicant's right to obtain a free report from the CRA within 60 days.
  * Notice of the right to dispute the accuracy or completeness of report items with the CRA.
* **Credit Score Disclosures (15 U.S.C. § 1681m(a)(1)(B), § 1681g(f)):**
  * Not required, as confirmed facts state no numerical credit score was used.

---

### 3. Statement of Specific Reasons
Under **12 C.F.R. § 1002.9(b)(2)** and **Comment 9(b)(2)-9**, reasons must describe the actual substantive factors considered, not merely reference reports or scores:
1. **Revolving Credit:** e.g., "High utilization of revolving credit lines" / "Proportion of balances to credit limits on revolving accounts."
2. **Bank-Data / NSF Activity:** e.g., "History of repeated nonsufficient-funds (NSF) or overdraft transactions."
* *Pitfalls to avoid:* Do not use generic terms like "internal standards" or merely state "consumer report obtained" or "failed bank vendor screening."

---

### 4. Unresolved Facts & Statutory Source-Status Branches
* **Bank-Data Vendor Classification:**
  * **Branch A (Vendor is a CRA / Data is a consumer report):** If the vendor compiles/evaluates consumer information under the FCRA, the creditor must provide a full **15 U.S.C. § 1681m(a)** notice for this vendor as well (contact info, CRA disclaimer, 60-day free report, dispute rights).
  * **Branch B (Vendor is a third-party non-CRA):** If the vendor is not a CRA, but provided third-party information bearing on creditworthiness for personal/consumer credit under **15 U.S.C. § 1681m(b)(1)**, the creditor must disclose at the time of adverse action the applicant’s right to submit a written request within 60 days to learn the nature of the information relied upon.
* **Electronic Notice Compliance:** Counsel must confirm whether the applicant consented under the E-SIGN Act for electronic delivery, or if paper mail delivery is required.

---

### 5. Recommended Next Steps

#### Immediate Operational Action
1. **Dispatch Adverse Action Notice:** Ensure the written adverse action notice is delivered within the 90-day window from the counteroffer notification date.
2. **Draft Notice Content:** Include required ECOA disclosures, principal reasons (revolving utilization, NSF history), and § 1681m(a) CRA disclosures for the known credit bureau.

#### Product & Systems Roadmap
1. **Implement Combined Counteroffer/Adverse Action Notices:** Update the counteroffer UI/email flow to present a compliant combined notice (Regulation B, App. C, Form C-4). This eliminates the need to track unaccepted offers and send a separate follow-up notice at 90 days.
2. **Counteroffer Expiration Tracking:** If combined notices are not adopted, build an automated queue to dispatch adverse action notices upon offer expiration or within the 90-day statutory window.

#### Legal Review
1. **Vendor Review:** Review the bank-data vendor agreement and data ingestion pipeline to determine whether the vendor operates as a CRA (§ 1681m(a)) or a third party (§ 1681m(b)(1)).
2. **Agency Schedule Check:** Confirm the appropriate federal supervisory agency address for the creditor’s entity type under Regulation B Appendix A.