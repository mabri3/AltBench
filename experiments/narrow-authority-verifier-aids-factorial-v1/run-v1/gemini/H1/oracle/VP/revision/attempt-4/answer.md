### 1. Legal Classification: Completed Application & Adverse Action
* **Completed Application:** Yes. Under 12 CFR § 1002.2(f), an application is completed once the creditor receives all the information it regularly obtains and considers in evaluating credit requests (income, obligations, credit report authorization). UI disclaimers (e.g., “credit range,” “not a formal application”) are legally ineffective; under Official Staff Commentary 2(f)-2 and 2(f)-3, actual evaluation practices and credit decisions control over product labels.
* **Adverse Action:** Yes. Under 12 CFR § 1002.2(c)(1)(i), refusing credit on requested terms constitutes an adverse action. Under Comments 2(f)-3 and 9-5, evaluating applicant data against underwriting criteria, deciding to decline, and communicating that refusal to the consumer legally treats the interaction as an application and triggers § 1002.9 notice obligations.

### 2. Required Notice & Timing
* **Notice Contents (12 CFR § 1002.9(a)(2)):** The creditor must provide a written Adverse Action Notice containing:
  1. A statement of action taken (denial).
  2. The creditor's name and address.
  3. The required ECOA notice (§ 1002.9(b)(1)).
  4. The name and address of the creditor’s specific federal enforcement agency (under Appendix A).
  5. Either:
     * Specific principal reasons for the adverse action (§ 1002.9(a)(2)(i)); or
     * Disclosure of the right to request reasons within 60 days of notification, contact details of the office providing them, 30-day fulfillment timing, and the right to have oral reasons confirmed in writing upon written request (§ 1002.9(a)(2)(ii)).
  * *Companion FCRA Notice:* If the consumer report or credit score was used in whole or in part in the credit evaluation, include required FCRA disclosures (CRA identity, free report rights, dispute rights, and score factors per Comment 9(b)(2)-9).
* **Timing (12 CFR § 1002.9(a)(1)(i)):** The notice must be delivered or mailed within **30 days** after receiving the completed application.

### 3. Formulating the Denial Reason
* **Legal Standard:** Under 12 CFR § 1002.9(b)(2) and Comment 9(b)(2)-2, reasons must be specific and accurately describe the principal factors actually evaluated or scored. Stating that the applicant failed internal standards or policies is insufficient.
* **Compliant Description:** State **"Length of employment"** (or "Insufficient time at current employment"). Comment 9(b)(2)-3 clarifies that the creditor need only name the substantive factor, not explain why it caused the refusal. Under Comment 9(b)(2)-8, automatic-denial factors must be specifically disclosed.

### 4. Concrete Next Steps
* **Product & Engineering:** Remove the “not a formal application” disclaimer to eliminate UDAAP/deception risk. Build automated adverse-action notice generation and delivery into the immediate denial flow.
* **Notice Mapping:** Configure Model Form C-1 templates (combining ECOA and FCRA disclosures where applicable) and map decision-engine decline rules directly to compliant, plain-language ECOA reason descriptions.
* **Counsel Review:** Verify that electronic delivery meets E-SIGN consent standards and audit all top-of-funnel prequalification flows across products for ECOA/FCRA trigger compliance.