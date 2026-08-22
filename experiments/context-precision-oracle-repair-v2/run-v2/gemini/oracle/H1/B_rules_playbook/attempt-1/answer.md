### 1. Classification: Completed Application and Adverse Action

* **Completed Application:** **Yes.** Under **12 C.F.R. § 1002.2(f)** and Official Interpretation **Comment 2(f)-2**, "procedures" refers to actual decision-making practices rather than marketing or product labels. Even if the screen is labeled a "credit range" and disclaims being a formal application, collecting all standard decisioning information (requested amount, income, obligations, credit report authorization) and evaluating creditworthiness converts the interaction into an application (**Comment 2(f)-3**, **Comment 9-5**). Because the creditor obtained all information it normally considers to make this determination, it is a completed application under **§ 1002.2(f)**.
* **Adverse Action:** **Yes.** Under **12 C.F.R. § 1002.2(c)(1)(i)**, refusing to grant credit in substantially the amount or terms requested constitutes adverse action. Communicating a decline because the consumer spent too little time at their current job is an adverse action trigger.

---

### 2. Notice Requirements and Timing

* **Notice Content:** Under **12 C.F.R. § 1002.9(a)(2)**, the creditor must provide a written notice containing:
  1. A statement of action taken (credit denied/declined).
  2. The name and address of the creditor.
  3. The standard ECOA anti-discrimination disclosure under **§ 1002.9(b)(1)**.
  4. The name and address of the appropriate federal enforcement agency overseeing the creditor (Appendix A).
  5. **Either** the specific principal reasons for adverse action (**§ 1002.9(a)(2)(i)**) **or** a disclosure of the applicant's right to request the specific reasons within 60 days, including contact details and the 30-day response timeline (**§ 1002.9(a)(2)(ii)**).
* **Timing:** Under **12 C.F.R. § 1002.9(a)(1)(i)**, the written notification must be provided within **30 days** after receiving the completed application. A brief real-time on-screen denial message alone does not satisfy the written notice requirement unless it meets full statutory content requirements and applicable electronic delivery rules (e.g., E-SIGN compliance).

---

### 3. How the Reason Must Be Stated

* **Specific Principal Reason:** Under **12 C.F.R. § 1002.9(b)(2)** and **Comment 9(b)(2)-2**, reasons must be specific and accurately describe the factors actually considered or scored. Vague formulations such as "failed internal underwriting standards" or "credit policy" are prohibited.
* **Formulation:** Describing the substantive factor as **"Length of employment"** or **"Temporary or irregular employment / time on job"** complies with **Comment 9(b)(2)-3** (the creditor need not explain *why* the factor was negative, but must clearly identify the factor).

---

### 4. Confirmed Authority vs. Unresolved Facts

* **Confirmed Authority:**
  * Product labels/disclaimers do not prevent inquiry/prequalification flows from becoming applications once individual credit evaluation and decline occur (**Comments 2(f)-3, 9-5**).
  * Direct denial based on employment duration requires Regulation B written adverse action notification within 30 days (**§§ 1002.2(c)(1)(i), 1002.9(a)(1)(i), 1002.9(b)(2)**).
* **Unresolved Facts / Assumptions:**
  * *Consumer Report & Score Use (FCRA):* The facts state permission to pull a report was gathered. If a consumer report or credit score was actually obtained and used in whole or in part in this decision, companion FCRA adverse action disclosures under **15 U.S.C. § 1681m(a)** (and score disclosures under **§ 1681g(f)**) must be included on the notice. Disclosing credit report factors under the FCRA does not substitute for ECOA principal reasons (**Comment 9(b)(2)-9**).
  * *Electronic Delivery:* It is assumed the product intends to deliver notices digitally. Compliance with E-SIGN consent or appropriate postal mail fallback must be confirmed.

---

### 5. Concrete Next Steps

1. **Product & UX Flow:**
   * Remove any assumption that labeling the first step a "credit range" exempts the flow from Regulation B adverse action rules when a negative decision is rendered.
   * Configure the decisioning engine to trigger a compliant adverse action notice whenever an applicant is rejected at this screen.
2. **Notice Implementation:**
   * Build the adverse action notice template incorporating the mandatory ECOA statement (§ 1002.9(b)(1)), federal regulator details, creditor contact info, and specific reason code mapping ("Length of employment").
   * Integrate companion FCRA notices if consumer reports/credit scores are retrieved during this step.
3. **Legal Review:**
   * Review reason code taxonomy across automated underwriting rules to ensure every decline rule maps to a compliant, substantive ECOA reason.
   * Verify electronic delivery and consent mechanics (E-SIGN) for digital notice delivery.