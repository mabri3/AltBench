Here is an analysis and draft guidance for the product team regarding the required adverse action disclosures, timing, factor separation, and recordkeeping requirements.

### 1. Required Notices
Because the creditor denied a completed consumer loan application after reviewing internal data and an Experian credit report/score, the creditor must provide adverse action disclosures under both **Regulation B (ECOA)** and the **Fair Credit Reporting Act (FCRA)**:

* **Regulation B Adverse Action Notice (12 CFR Part 1002):**
  * A statement of the action taken (denial).
  * The creditor's actual principal and specific reasons for taking adverse action (or a notice of the right to request those reasons within 60 days, if utilizing that approach).
  * The standard ECOA statement regarding non-discrimination and the identity of the creditor's primary federal regulator (e.g., CFPB).
* **FCRA Adverse Action Disclosures (FCRA § 615(a) / 15 U.S.C. § 1681m(a)):**
  * A statement that adverse action was based in whole or in part on information in a consumer report from Experian.
  * Experian’s contact information (name, address, toll-free telephone number).
  * A notice that Experian did not make the lending decision and cannot provide the specific reasons for denial.
  * Notice of the consumer's right to obtain a free copy of their consumer report from Experian within 60 days and the right to dispute the accuracy or completeness of any information with the bureau.
  * **Credit Score Disclosure (FCRA § 615(a)(2)):** The numerical Experian score used, the score date, the score range, the score provider/model name, and the key factors that adversely affected the score (top 4 key factors, plus the number of inquiries as the 5th factor).

### 2. Timing and Deadlines
* **Regulation B Deadline:** The notice must be sent within **30 days of receiving the completed application** (July 1), meaning the deadline is **July 31**.
* **FCRA Timing:** FCRA requires notice when adverse action is taken; in practice, sending the combined notice on or before July 31 satisfies both requirements.

### 3. Separation of Denial Reasons vs. Score Factors
* **Do not conflate the two:** The actual principal denial reasons required by Regulation B must remain distinct from the Experian score key factors.
* **Regulation B Reasons:** Must reflect the creditor's true decisioning criteria—here, the internal deposit history (four overdrafts in six months) and the verified debt-to-income ratio (48%).
* **Score Factors:** The bureau score key factors explain what pulled down the numerical score, not necessarily why the creditor rejected the loan. The top 4 factors from the score model must be listed, followed explicitly by the number of inquiries as the fifth factor (FCRA requires inquiries to be listed if they adversely affected the score, even if ranked after the top 4).

### 4. Combined / Single Document
* **Yes:** The Regulation B notice and FCRA disclosures (including the credit score notice) may be combined into a single integrated adverse action document. The CFPB’s Regulation B Appendix C model forms (e.g., Form C-1) provide standard templates for combining ECOA and FCRA disclosures.

### 5. Product Team Next Steps & Pre-Release Records
* **Log & Record Retention:**
  * Under Regulation B (12 CFR § 1002.12), retain the full application file, credit report/score payload, the specific reasons/score factors selected, the generated notice, and delivery timestamp/proof for at least **25 months**.
* **Template Verification:**
  * Ensure the automated notice engine populates the actual denial reasons in the ECOA section and the Experian score + 5 key factors in the FCRA score section without cross-contamination.
  * Ensure Experian's current toll-free phone number and address are dynamically populated.
* **Legal Verification:**
  * Have product counsel review the finalized combined template and specific reason text (e.g., mapping "four overdrafts in six months" to standard adverse action reason taxonomy) prior to deployment.