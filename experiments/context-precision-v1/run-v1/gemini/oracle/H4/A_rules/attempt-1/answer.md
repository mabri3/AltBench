### 1. Key Legal & Product Analysis

* **Regulation B Adverse Action & Notice Requirement:**
  Offering $23,000 on a $36,000 application is a counteroffer (a refusal of credit in the amount requested under 12 C.F.R. § 1002.2(c)(1)(i)). Because the applicant did not accept or use the $23,000 offer and the product did not present a combined counteroffer and adverse-action notice (§ 1002.9(a)(2); Comment 9(a)(1)-6; App. C, Form C-4), the creditor must provide a standalone written adverse-action notice for the original $36,000 request.

* **Deadlines (§ 1002.9(a)(1)(iv)):**
  The initial counteroffer was timely delivered within 30 days of the completed application. Because the counteroffer was not accepted/used, the final written adverse-action notice must be delivered or mailed no later than **90 days after notifying the applicant of the counteroffer** (12 C.F.R. § 1002.9(a)(1)(iv); Comment 9(a)(1)-5).

* **Regulation B Statement of Specific Reasons (§ 1002.9(b)(2)):**
  The notice must disclose the actual principal reasons for declining the $36,000 request (or provide the 60-day right-to-request disclosure). Disclosing that a consumer report or vendor data was used does not satisfy ECOA (Comment 9(b)(2)-9). Appropriate reasons based on the facts are:
  1. *High revolving credit utilization* (or revolving debt levels).
  2. *Repeated nonsufficient funds (NSF) events* / overdraft history (describing the underlying cash-flow/banking factor, not the vendor's brand/score).
  *(Note: Disclosing up to four principal reasons complies with Comment 9(b)(2)-1).*

* **FCRA Notice Requirements:**
  * **Known Consumer Report (15 U.S.C. § 1681m(a)):** Because the decision was based in whole or in part on a consumer report, the notice must include:
    - Name, address, and toll-free telephone number of the CRA.
    - Statement that the CRA did not make the credit decision and cannot explain the reasons.
    - Notice of the applicant’s right to obtain a free consumer report from the CRA within 60 days and right to dispute report accuracy/completeness.
  * **No Credit Score Disclosure (15 U.S.C. § 1681m(a)(2), § 1681g(f)):** Because no numerical credit score was used, no credit score, score range, date, or score key factors should be disclosed.
  * **Bank-Data Vendor Branching:**
    - *If the bank-data vendor IS a CRA:* Provide a second § 1681m(a) disclosure with that vendor's contact information and 60-day free report/dispute rights.
    - *If the bank-data vendor is NOT a CRA:* Under 15 U.S.C. § 1681m(b)(1), because personal/consumer credit was denied/counteroffered based on third-party non-CRA information, the adverse-action communication must disclose the consumer's right to make a written request within 60 days to learn the nature of the information used, which the creditor must disclose within a reasonable time upon request.

---

### 2. Confirmed Authority vs. Unresolved Facts & Inferences

* **Confirmed Authority:**
  - 12 C.F.R. § 1002.2(c), § 1002.9(a)(1)(iv), § 1002.9(b)(1)–(2), and Official Staff Interpretations (Comments 9(a)(1)-5, 9(a)(1)-6, 9(b)(2)-1, 9(b)(2)-9).
  - 15 U.S.C. § 1681m(a), § 1681m(b)(1), and § 1681g(f).
* **Unresolved Facts / Inferences:**
  - **Vendor Classification:** The legal status of the bank-data provider (CRA under § 1681a(f) vs. non-CRA data supplier) is unconfirmed.
  - **Notice Timing & Method:** The exact date the $23,000 offer was communicated must be verified to calculate the 90-day deadline, and E-SIGN compliance must be verified if delivering electronically.

---

### 3. Concrete Next Steps

1. **Notices & Operations:**
   - Immediately calendar the 90-day deadline from the date the counteroffer was presented.
   - Issue a written Adverse Action Notice containing the ECOA statement (§ 1002.9(b)(1)), federal regulator address, specific reasons (revolving utilization, NSF/overdraft history), and CRA § 1681m(a) disclosures.
   - Ensure credit score disclosure boxes are omitted.
2. **Product Design / Roadmap:**
   - Update the counteroffer UI/workflow to provide a **combined counteroffer and adverse-action notice** (Model Form C-4). Providing the combined notice up-front eliminates the need to track 90-day fallouts and send second notices for unaccepted counteroffers.
3. **Counsel Review:**
   - Review the bank-data vendor contract and data pipeline to determine whether § 1681m(a) (CRA) or § 1681m(b)(1) (non-CRA third-party information) disclosures apply to that source.
   - Confirm delivery channels satisfy E-SIGN consent requirements or trigger postal mailing.