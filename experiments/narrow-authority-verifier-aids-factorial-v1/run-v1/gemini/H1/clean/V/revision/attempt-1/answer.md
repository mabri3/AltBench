### 1. Legal Classification: Completed Application & Adverse Action
* **Completed Application:** Yes. Under 12 CFR § 1002.2(f), an application is completed once the creditor receives all information it regularly obtains and considers to evaluate the request (here: requested amount of $12,000, income, obligations, and credit report authorization). 
  * Creditor practices govern over interface labels (12 CFR Part 1002, Supp. I, Comment 2(f)-2). Under Comments 2(f)-3 and 9-5, when a creditor evaluates consumer data against credit criteria, decides to decline, and communicates that decision, the interaction is legally an application regardless of UI disclaimers (e.g., “credit range” or “not a formal application”).
* **Adverse Action:** Yes. The refusal to extend credit in the amount requested constitutes an adverse action under 12 CFR § 1002.2(c)(1)(i).

### 2. Notice Requirements & Timing
* **Timing:** Written notification of action taken must be provided within **30 days** of receiving the completed application (12 CFR § 1002.9(a)(1)(i)).
* **Form and Content (12 CFR § 1002.9(a)(2), (b)(1)):** The notice must be in writing and contain:
  1. A statement of the action taken.
  2. The creditor's name and address.
  3. The ECOA anti-discrimination notice (§ 1002.9(b)(1)) including the name and address of the creditor's specific federal enforcement agency.
  4. Either:
     * **Specific Reasons:** A statement of specific principal reasons for the action (§ 1002.9(a)(2)(i)); **or**
     * **Right to Request Reasons:** A disclosure of the applicant’s right to receive a statement of reasons within 30 days if requested within 60 days of notification, listing the relevant contact information (§ 1002.9(a)(2)(ii)). (If provided orally, the notice must disclose the right to written confirmation within 30 days of a written request.)
  * *FCRA Distinction:* Comment 9(b)(2)-9 clarifies that while FCRA disclosures may be combined where a consumer report is obtained, FCRA disclosures do not satisfy the ECOA requirement to state specific substantive reasons.

### 3. Stating the Reason for Denial
* **Standard:** Under 12 CFR § 1002.9(b)(2), the statement must be specific and indicate the principal factor(s) actually considered. General statements that the applicant failed internal standards or policies are impermissible.
* **Format:** Under Comment 9(b)(2)-3, the creditor need not describe *how* or *why* the factor caused denial. Stating **"Length of employment"** or **"Time at current job"** is legally sufficient and compliant.

### 4. Concrete Next Steps
* **Product & Engineering:**
  * Configure automated generation and delivery of written adverse action notices immediately upon automated denial.
  * Map decision-engine denial codes directly to specific ECOA reason descriptions.
  * Update intake UI to remove misleading “not a formal application” labels where full underwriting information is collected.
* **Notice Operations:**
  * Implement standard adverse action notices containing the required ECOA text, proper supervisory agency address, and the specific principal reason ("Length of employment").
* **Counsel Review:**
  * Confirm the correct federal supervisory agency to list in the § 1002.9(b)(1) notice.
  * Verify that the electronic delivery mechanism satisfies applicable electronic disclosure standards.