### Legal Assessment & Classification

**1. Completed Application & Adverse Action Status**
* **Application:** Yes. Under **12 C.F.R. § 1002.2(f)** and **Official Interpretation 2(f)-3** (see also **Comment 9-5**), whether an interaction is an inquiry or an application depends on the creditor’s actual procedures and response, not on UI labels or disclaimers (e.g., “credit range” or “not a formal application”). Because the consumer requested a specific credit amount ($12,000), submitted standard decisioning information, and the system evaluated their creditworthiness to issue a decline, the interaction is an application.
* **Completed Application:** Yes. Under **§ 1002.2(f)**, the application is complete because the creditor received all information it regularly obtains and considers for evaluating this type and amount of credit (income, obligations, consumer report authorization).
* **Adverse Action:** Yes. Under **12 C.F.R. § 1002.2(c)(1)(i)**, a refusal to grant credit in substantially the amount or terms requested constitutes an adverse action.

---

### Required Notice & Timing

**1. Required Content (12 C.F.R. § 1002.9(a)(2), (b)(1))**
A written adverse action notice must be provided containing:
* A statement of the action taken (credit denied).
* The creditor’s name and address.
* The standard ECOA nondiscrimination statement (**§ 1002.9(b)(1)**).
* The name and address of the applicable federal agency administering compliance for the creditor.
* **Either**:
  * A statement of the specific principal reason(s) for the action taken (**§ 1002.9(a)(2)(i)**); **or**
  * A disclosure of the applicant’s right to receive a statement of specific reasons within 30 days of a request made within 60 days of notification, including the contact details of the office from which reasons can be requested (**§ 1002.9(a)(2)(ii)**).

**2. Timing (12 C.F.R. § 1002.9(a)(1)(i))**
* The adverse action notice is due **within 30 days** after receiving the completed application.

**3. Fair Credit Reporting Act (FCRA) Intersection *(Assumption/Unresolved Fact)***
* *Assumption:* If the creditor pulled a consumer report or used a credit score as part of this evaluation (as authorized), the notice must also include required FCRA disclosures under **15 U.S.C. § 1681m(a)** (CRA contact details, right to a free report within 60 days, and right to dispute) and credit score disclosures under **15 U.S.C. § 1681g(f)**.
* *Note:* Under **Comment 9(b)(2)-9**, disclosing FCRA score key factors or that a report was pulled does not substitute for the ECOA statement of specific principal reasons.

---

### How the Reason Must Be Stated

Under **12 C.F.R. § 1002.9(b)(2)** and **Official Interpretations 9(b)(2)-2, 9(b)(2)-3, and 9(b)(2)-8**:
* **Specificity Requirement:** The reason must specifically and accurately describe the actual principal factor considered or scored. Blanket statements such as "did not meet internal standards" or "failed credit policy" are strictly prohibited.
* **Format/Description:** The creditor does not need to explain *how* or *why* the factor caused the denial. Stating the factor substantively (e.g., **“Length of employment”** or **“Temporary or irregular employment”** / **“Time at current job”**) satisfies § 1002.9(b)(2).
* If this rule operates as an automatic knockout / denial factor, the notice must disclose that specific factor (**Comment 9(b)(2)-8**).

---

### Concrete Next Steps

1. **Product & UX Flow:**
   * Audit the “credit range” screen and remove deceptive or ineffective disclaimers stating that the step is not an application if the product continues to execute underwriting decisions and communicate declinations.
   * Ensure any workflow terminating in a decline routes the consumer directly into the formal notice pipeline.
2. **Adverse Action Notice Engine:**
   * Validate that the adverse action delivery pipeline automatically triggers a written notice within the 30-day statutory window.
   * Map system decline reason codes directly to compliant ECOA reason categories (e.g., “Length of employment”) rather than generic policy messages.
   * Combine ECOA and FCRA disclosures (e.g., leveraging Regulation B Appendix C model forms such as Form C-1) if credit bureau data or scores were pulled.
3. **Legal & Compliance Review:**
   * Counsel should review the credit decision tree (judgmental, credit scoring, or automatic knockout) to confirm reason code mapping aligns with the actual decision factors.
   * Confirm the correct federal regulator name and address are configured in the notice templates.

*(This analysis is provided for internal product and compliance review and does not constitute formal legal advice.)*