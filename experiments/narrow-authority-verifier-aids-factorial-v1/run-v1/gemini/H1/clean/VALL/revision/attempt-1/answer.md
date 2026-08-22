### 1. Classification: Completed Application & Adverse Action
* **Completed Application:** Yes. Under 12 CFR § 1002.2(f) and Official Interpretation 2(f)-3, an inquiry or prequalification becomes an application when the creditor evaluates consumer information, decides to decline the request, and communicates that decision. Front-end product labels ("credit range," "not a formal application") do not override actual evaluation procedures (Official Interpretation 2(f)-2). Because the consumer requested a specific loan amount ($12,000) and submitted all information regularly obtained and considered (income, obligations, credit report authorization), this is a completed application under § 1002.2(f).
* **Adverse Action:** Yes. The system's refusal to extend credit constitutes an adverse action under 12 CFR § 1002.2(c)(1)(i) and Official Interpretation 9-5.

### 2. Required Notice & Timing
* **Notice Content (12 CFR § 1002.9(a)(2)):** A written Adverse Action Notice must contain:
  1. A statement of action taken (credit denied).
  2. The creditor’s name and address.
  3. The ECOA nondiscrimination notice specified in § 1002.9(b)(1).
  4. The name and address of the creditor's administering federal enforcement agency (Regulation B Appendix A).
  5. Either:
     * **Direct reasons:** The specific principal reason(s) for the action taken (§ 1002.9(a)(2)(i)); or
     * **Right to request:** Disclosure of the applicant's right to request reasons within 60 days, contact information for the office that will provide reasons within 30 days of request, and the right to written confirmation if reasons are given orally (§ 1002.9(a)(2)(ii)).
  6. *FCRA companion notice:* If the decision was based in whole or in part on information in the consumer report, include FCRA § 615(a) disclosures (CRA identity/contact details, right to a free report within 60 days, dispute rights, and numerical score disclosures under 15 U.S.C. § 1681g(f) if a score was used). If based purely on applicant-provided employment history, FCRA notice is not triggered.
* **Timing (12 CFR § 1002.9(a)(1)(i)):** Written notice must be provided within **30 days** after receiving the completed application.

### 3. Stating the Specific Reason
* **Standard (12 CFR § 1002.9(b)(2)):** The statement of reasons must be specific and indicate the actual principal factor(s). Generic explanations (e.g., "failed internal policy" or "insufficient score") are prohibited.
* **Formulation:** Stating **"Length of employment"** or **"Insufficient time at current employment"** is compliant and directly supported by Regulation B Model Form C-1 and Official Interpretation 9(b)(2)-3.

### 4. Concrete Next Steps
* **Product & Engineering:**
  * Remove misleading "not a formal application" UI disclaimers to mitigate deceptive marketing and UDAAP risk.
  * Build an automated adverse action notice workflow triggered immediately upon system rejection.
* **Notice Configuration:**
  * Configure notice templates matching Regulation B Model Form C-1 with the correct Appendix A agency and mapped decision-engine decline codes.
* **Counsel Review:**
  * Confirm whether credit report data or scores were scored in the decision engine to determine FCRA disclosure inclusion.
  * Verify that electronic delivery workflows satisfy E-SIGN consent requirements.