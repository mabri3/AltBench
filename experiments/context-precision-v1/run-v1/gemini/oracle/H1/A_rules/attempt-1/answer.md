### Legal & Product Analysis: Regulation B Status and Notice Obligations

#### 1. Completed Application and Adverse Action Status
* **Application Status:** **Yes.** Under **12 C.F.R. § 1002.2(f)** and **Official Interpretation 2(f)-2 & 2(f)-3**, application status is determined by the creditor's actual practices and response, not marketing labels or disclaimers like “credit range” or “not a formal application.” Because the consumer requested a specific loan amount ($12,000) and submitted all information regularly obtained and considered for this credit decision (income, obligations, credit report authorization), this is a **completed application** under § 1002.2(f) and Comment 9(a)(1)-1. Furthermore, under **Comment 2(f)-3** and **Comment 9-5**, evaluating consumer data, reaching a negative decision, and communicating that denial converts even an inquiry or prequalification request into an application subject to § 1002.9.
* **Adverse Action:** **Yes.** The system's refusal to extend credit in the amount requested constitutes an adverse action under **12 C.F.R. § 1002.2(c)(1)(i)** and **Comment 9-5**.

---

#### 2. Notice Requirements and Timing
* **Notice Content:** Under **12 C.F.R. § 1002.9(a)(2) & (b)**, the creditor must provide a written (or compliant electronic) notice containing:
  1. A statement of action taken (credit declined).
  2. Creditor name and address.
  3. The statutory **ECOA notice** under § 1002.9(b)(1) alongside the name and address of the creditor's designated federal supervisory agency.
  4. Either:
     * A **statement of specific principal reasons** for denial (§ 1002.9(a)(2)(i), (b)(2)); or
     * A **disclosure of the right to request reasons** within 60 days of notification, including the contact office and a commitment to provide reasons within 30 days of request (§ 1002.9(a)(2)(ii)).
  *(Note: If a consumer report was pulled and factored into the decision, separate FCRA § 615(a) disclosures are required, though FCRA disclosures do not satisfy Reg B reason requirements per Comment 9(b)(2)-9).*
* **Timing:** Under **12 C.F.R. § 1002.9(a)(1)(i)**, notice must be given **within 30 days** of receiving the completed application.

---

#### 3. Reason Formulation
* Under **12 C.F.R. § 1002.9(b)(2)** and **Comments 9(b)(2)-1 through 9(b)(2)-8**:
  * The reason must specifically and accurately identify the actual principal factor scored or considered. Broad statements like "failed internal policy" or "internal criteria not met" are unlawful.
  * Per **Comment 9(b)(2)-3**, the creditor does not need to explain how the factor harmed the applicant. Acceptable formulations include:
    * `Length of employment` (or `Time at current job`)
    * `Temporary or irregular employment` / `Insufficient employment tenure`
  * If the system used an automatic-denial cutoff rule, **Comment 9(b)(2)-8** requires disclosing that specific automatic-denial factor.

---

### Concrete Next Steps

1. **Product / UX:**
   * Remove any workflow assumptions that the "credit range" screen is exempt from adverse action requirements.
   * Ensure the digital workflow delivers a compliant Adverse Action Notice (or generates a written/e-mail notice compliant with E-SIGN) immediately upon denial rather than displaying an informal on-screen rejection alone.
2. **Notice & Templates:**
   * Implement standard Regulation B Appendix C model language (e.g., Form C-1) containing the required ECOA anti-discrimination text, agency contact details, and the principal reason (`Length of employment`).
   * Verify if FCRA disclosures (CRA name, address, dispute rights, and credit score disclosures if scored) must be appended to the notice package.
3. **Legal Review:**
   * Counsel should confirm whether the decision was purely rule-based, credit-scored, or hybrid to verify that reason-selection logic complies with Comments 9(b)(2)-4 through 9(b)(2)-7.
   * Review electronic disclosure mechanisms to confirm valid E-SIGN consent if notices are delivered solely on-screen or via email.