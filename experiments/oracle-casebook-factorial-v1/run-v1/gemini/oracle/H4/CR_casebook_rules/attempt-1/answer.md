### Legal & Product Analysis: Unaccepted Counteroffer Notices

#### 1. Material Legal & Product Issues
* **Adverse Action Classification (Reg B):** Offering $23,000 on a $36,000 application is a counteroffer (a refusal to grant credit in the amount requested). Under **12 C.F.R. § 1002.2(c)(1)(i)**, because the applicant did not expressly accept or use the counteroffer, the refusal constitutes an **adverse action**.
* **Failure to Provide Combined Notice at Offer:** Because the initial screen showed only the counteroffer without a combined counteroffer and adverse action notice (such as Model Form C-4 under **Comment 9(a)(1)-6**), the creditor cannot dispense with a subsequent adverse action notice.
* **Dual Statutory Notice Duties:** The adverse action was based on both a known consumer report and third-party bank transaction data, triggering distinct requirements under **Equal Credit Opportunity Act (ECOA) / Regulation B** (12 C.F.R. § 1002.9) and the **Fair Credit Reporting Act (FCRA)** (15 U.S.C. § 1681m).

---

#### 2. Regulation B Notice Requirements & Deadlines
* **Deadline:** Under **12 C.F.R. § 1002.9(a)(1)(iv)**, the creditor must provide a written adverse action notice no later than **90 days after notifying the applicant of the counteroffer**.
* **Mandatory Notice Content (§ 1002.9(a)(2), (b)):**
  * A statement of the action taken (denial of the requested $36,000 loan amount / unaccepted counteroffer).
  * Name and address of the creditor.
  * The statutory ECOA nondiscrimination statement (**§ 1002.9(b)(1)**).
  * Name and address of the creditor’s primary federal enforcement agency.
  * Either:
    1. A statement of specific principal reasons for the action; or
    2. A disclosure of the applicant’s right to request specific reasons within 60 days and receive them within 30 days (**§ 1002.9(a)(2)(ii)**).

---

#### 3. FCRA Requirements & Disclosures
* **Known Consumer Report (15 U.S.C. § 1681m(a)):**
  * Because adverse action was based in whole or in part on a consumer report (revolving credit utilization), the notice must include:
    * The name, address, and toll-free telephone number of the consumer reporting agency (CRA) that supplied the report.
    * A statement that the CRA did not make the decision and cannot provide the reasons for adverse action.
    * A disclosure of the applicant's right to obtain a free copy of the consumer report within 60 days.
    * A disclosure of the right to dispute the accuracy or completeness of any information in the report with the CRA.
* **Credit Score Exception:**
  * Because **no numerical credit score was used**, the credit score disclosures (score value, range, date, source, and 4–5 key factors under 15 U.S.C. § 1681m(a)(1)–(2) and § 1681g(f)) **must be omitted**.

---

#### 4. Unresolved Facts & Bank-Data Vendor Analysis
* **Unresolved Fact:** The regulatory classification of the bank-data vendor (whether it acts as a CRA under FCRA § 1681a(d)).
* **Branch A — Vendor is a CRA:**
  * If the vendor is a CRA providing a consumer report under 15 U.S.C. § 1681a(d), include standard **§ 1681m(a)** disclosures for the vendor (vendor name, address, toll-free number, free report rights, and dispute rights).
* **Branch B — Vendor is NOT a CRA (15 U.S.C. § 1681m(b)(1)):**
  * If the vendor is a third-party non-CRA providing information bearing on creditworthiness for personal, family, or household credit, the creditor must disclose in the adverse action communication the consumer’s right to make a written request within 60 days to receive the nature of the third-party information within a reasonable time.

---

#### 5. Principal Reasons for Adverse Action (§ 1002.9(b)(2))
The notice must state the actual, substantive principal reasons considered, rather than internal policies, scoring summaries, or vendor names (**Comment 9(b)(2)-9**):
1. **High revolving credit utilization** (derived from the consumer report).
2. **Repeated nonsufficient funds (NSF) / overdraft history** (derived from the bank data).

---

#### 6. Concrete Next Steps
1. **Notices & Product Engineering:**
   * **Immediate:** Draft and send the standalone written Adverse Action Notice to the applicant prior to the expiration of the 90-day deadline from the counteroffer notification date (**§ 1002.9(a)(1)(iv)**).
   * **Content Integration:** Combine Reg B mandatory items (ECOA notice, federal regulator, substantive reasons) with the applicable FCRA disclosures (§ 1681m(a) for the credit bureau; § 1681m(a) or § 1681m(b)(1) for bank data). Ensure credit score fields are suppressed.
   * **Product Roadmap:** Update future counteroffer UI workflows to present a compliant combined counteroffer and adverse action notice (**Model Form C-4 / Comment 9(a)(1)-6**) at the time of the offer, eliminating the need to track unaccepted offers for a second notice.
2. **Counsel Review:**
   * Review vendor agreements and data ingestion flows to classify the bank-data vendor under the FCRA (CRA vs. non-CRA third party).
   * Confirm reason taxonomy maps to actual algorithmic/underwriting inputs.
   * Confirm the tracking calendar for the 90-day notice trigger.