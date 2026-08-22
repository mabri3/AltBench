### Legal & Product Analysis

#### 1. Completed Application and Adverse Action Status
* **Application Status:** Yes. Under **12 C.F.R. § 1002.2(f)** and **Official Interpretation 2(f)-3 / Comment 9-5**, product labels (e.g., calling a screen a “credit range”) and disclaimers stating that an inquiry is “not a formal application” do not control. Because the creditor collected consumer data, evaluated creditworthiness, and communicated a denial, the interaction is legally treated as an application.
* **Completed Application:** Yes. Under **12 C.F.R. § 1002.2(f)** and **Comment 9(a)(1)-1**, an application is completed once the creditor has received all information it regularly obtains and considers for evaluating applications for that type and amount of credit ($12,000 requested, income, obligations, and credit report authorization received).
* **Adverse Action:** Yes. Under **12 C.F.R. § 1002.2(c)(1)(i)**, a refusal to extend credit in substantially the amount or terms requested constitutes an adverse action.

---

#### 2. Notice Requirements
Under **12 C.F.R. § 1002.9(a)(2)**, the creditor must provide a formal written adverse action notice containing:
1. **Statement of Action Taken:** A clear statement that credit was denied.
2. **Creditor Information:** The name and address of the creditor.
3. **ECOA Statement:** The statutory Equal Credit Opportunity Act non-discrimination notice under **§ 1002.9(b)(1)**.
4. **Regulatory Agency:** Name and address of the federal agency that administers ECOA compliance for this creditor.
5. **Statement of Specific Reasons:** Either:
   * A statement of the specific principal reasons for the adverse action (**§ 1002.9(a)(2)(i)**); or
   * A disclosure of the applicant’s right to request the specific reasons within 60 days of notification, including the contact office and instructions (**§ 1002.9(a)(2)(ii)**).

*(Note on FCRA: If a consumer report or credit score was pulled and factored into the decision in whole or in part, FCRA disclosures—including CRA contact details, free report/dispute rights, and score disclosures—must also be included under 15 U.S.C. § 1681m / Comment 9(b)(2)-9.)*

---

#### 3. Timing / Due Date
* Under **12 C.F.R. § 1002.9(a)(1)(i)**, written notification of adverse action must be provided within **30 days** of receiving the completed application.

---

#### 4. Stating the Specific Reason
* **Standard:** Under **12 C.F.R. § 1002.9(b)(2)**, the reason must be specific and indicate the actual principal reason considered. Generalized statements such as “internal policy,” “internal standards,” or “did not meet criteria” are legally insufficient.
* **Format:** Under **Official Interpretation 9(b)(2)-3**, the creditor does not need to elaborate on *how* or *why* the factor caused the denial (e.g., no need to say “too little time at current job”). Standard, concise formulations such as **“Length of employment”** or **“Temporary or irregular employment”** satisfy the requirement.

---

### Concrete Next Steps

1. **Product & Engineering:**
   * Audit the onboarding flow to ensure disclaimers do not give false compliance assurance; re-architect the backend so that any automated denial triggers the adverse action notice engine immediately.
   * Ensure electronic delivery of notices complies with E-SIGN or mail delivery workflows where applicable.
2. **Notice Implementation:**
   * Implement standardized adverse action reason codes mapping tenure-related denials to clear terms (e.g., “Length of employment”).
   * Incorporate the mandatory ECOA notice and the creditor’s designated federal regulator address.
3. **Counsel Review:**
   * Confirm whether a credit report or score was retrieved/scored during the workflow to determine if FCRA adverse action/score disclosures must be combined with the Regulation B notice.
   * Review the exact reason-selection logic to confirm accuracy across underwriting models (scoring vs. judgmental vs. automatic rules under Comment 9(b)(2)-7 & 9(b)(2)-8).