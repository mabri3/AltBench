### 1. Application Status & Adverse Action Determination
* **Completed Application:** Yes. Under 12 C.F.R. § 1002.2(f) and Official Interpretation comments 2(f)-2 and 2(f)-3, whether an interaction is an application depends on the creditor’s actual decisioning procedures rather than consumer phrasing or UI labels (such as "credit range" or "not a formal application"). Because the consumer requested a specific loan amount ($12,000) and submitted all information the creditor regularly obtains and considers for the decision (income, obligations, credit report authorization), the creditor received a completed application under § 1002.2(f).
* **Adverse Action:** Yes. Under 12 C.F.R. § 1002.2(c)(1)(i) and comment 9-5, evaluating an applicant’s creditworthiness and communicating a refusal to extend credit constitutes an adverse action.

### 2. Required Notice & Timing
* **Timing:** Under 12 C.F.R. § 1002.9(a)(1)(i), written notice of action taken must be provided within **30 days after receiving the completed application**.
* **Notice Content (§ 1002.9(a)(2)):** The notice must be in writing and include:
  1. A statement of the action taken (credit denied);
  2. The creditor’s name and address;
  3. The ECOA nondiscrimination notice specified in 12 C.F.R. § 1002.9(b)(1);
  4. The name and address of the federal agency that administers compliance for this creditor (under Appendix A); and
  5. Either:
     * A **statement of specific principal reasons** for the action (§ 1002.9(a)(2)(i)); or
     * A **disclosure of the right to request reasons** (§ 1002.9(a)(2)(ii)), stating that the applicant may request reasons within 60 days of notification, identifying the contact details of the office/person from whom reasons can be obtained, and stating that the creditor will provide them within 30 days of a timely request (including written confirmation within 30 days if provided orally).
* **FCRA Notice Interplay:** Under comment 9(b)(2)-9, if the decision was based in whole or in part on information from a consumer report, separate FCRA adverse action disclosures are required, but they do not substitute for ECOA specific reasons.

### 3. Stating the Specific Reason
* **Standard:** Under 12 C.F.R. § 1002.9(b)(2), the statement must be specific and indicate the actual principal reason(s) considered or scored. Vague statements (e.g., "internal policy") are insufficient.
* **Formulation:** Under comment 9(b)(2)-3, the creditor need not describe how or why the factor adversely affected the applicant. Compliant phrasing includes **"Length of employment"** or **"Insufficient time at current employment"**.

### 4. Concrete Next Steps
* **Product & Engineering:**
  * Configure an automated adverse action notice workflow triggered when the evaluation fails.
  * Review the "credit range" copy to ensure front-end descriptions accurately reflect that an underwriting evaluation is occurring.
* **Counsel Review:**
  * Confirm whether consumer report data influenced the employment-tenure rule to ensure all required FCRA disclosures are appended.
  * Verify that electronic delivery of the written notice satisfies applicable consumer consent requirements (e.g., E-SIGN).