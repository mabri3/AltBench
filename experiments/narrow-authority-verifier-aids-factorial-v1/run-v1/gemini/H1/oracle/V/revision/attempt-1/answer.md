### 1. Application Status & Adverse Action Determination
* **Completed Application:** Yes. Under Regulation B, whether a request is an application depends on the creditor's actual decision-making practices rather than UI labels (12 CFR § 1002.2(f); Comment 2(f)-2). When a consumer requests a specific loan amount ($12,000) and supplies the data normally evaluated (income, obligations, credit report authorization), and the creditor evaluates that data and determines credit cannot be granted, the inquiry/prequalification is treated as an application (Comments 2(f)-3, 9-5). Because the creditor received all information regularly obtained and considered for that credit decision, it is a completed application (§ 1002.2(f); Comment 9(a)(1)-1). UI disclaimers (e.g., "credit range," "not a formal application") are legally ineffective.
* **Adverse Action:** Yes. Denying credit in the amount requested constitutes an adverse action under 12 CFR § 1002.2(c)(1)(i).

### 2. Required Notice & Timing
* **Timing:** Written notification of adverse action must be provided within **30 days** after receiving the completed application (12 CFR § 1002.9(a)(1)(i)).
* **Notice Contents (12 CFR § 1002.9(a)(2), (b)(1)):** The written notice must include:
  1. A statement of action taken;
  2. The name and address of the creditor;
  3. The ECOA anti-discrimination notice and the name/address of the administering federal enforcement agency; and
  4. Either:
     * A statement of the specific principal reason(s) for the action taken (§ 1002.9(a)(2)(i)); or
     * A disclosure of the applicant’s right to a statement of specific reasons within 30 days if requested within 60 days of notification, including the name, address, and telephone number of the contact office, and the right to written confirmation within 30 days if reasons are given orally (§ 1002.9(a)(2)(ii)).
* **Consumer Report / FCRA Interaction:** Under Comment 9(b)(2)-9, required FCRA consumer report or score-factor disclosures do not substitute for or satisfy Regulation B’s requirement to disclose specific substantive reasons.

### 3. Stating the Denial Reason
* Under 12 CFR § 1002.9(b)(2), reasons must be specific and indicate the principal factor(s) actually evaluated or scored; stating that the applicant failed internal standards or policies is insufficient.
* Under Comment 9(b)(2)-3, the notice need not explain *how* or *why* the factor negatively affected the applicant. The reason should be stated as **"Length of employment"** (or **"Insufficient time at current employment"**).

### 4. Concrete Next Steps
* **Product & Engineering:**
  * Remove misleading "not a formal application" UI disclaimers.
  * Implement automated adverse action notice generation triggered whenever an automated evaluation results in a decline.
* **Notices & Operations:**
  * Map underwriting rule rejections directly to compliant ECOA reason statements (e.g., Regulation B Model Form C-1).
* **Counsel Review:**
  * Confirm that electronic delivery methods comply with applicable legal consent requirements.
  * Audit all prequalification and "credit range" funnels across lending products to ensure adverse action notice triggers are active wherever applicant data is evaluated.