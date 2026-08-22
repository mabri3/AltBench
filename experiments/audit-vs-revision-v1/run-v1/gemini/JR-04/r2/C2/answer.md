### 1. Direct Current Answer
**No.** The lender may not obtain the sibling’s consumer report at this time. 

Under 15 U.S.C. § 1681b(f), a person cannot obtain or use a consumer report without an authorized permissible purpose certified under 15 U.S.C. § 1681e. Pulling the report under these facts would violate the FCRA and expose the lender to statutory liability.

---

### 2. Legal Analysis & Grounded Authority

* **Role Classification (12 C.F.R. § 1002.2(e)):** The sibling is neither an applicant nor a guarantor, surety, or endorser, and has incurred no contractual liability. Listing an individual as an emergency or business-continuity contact does not establish applicant or guarantor status, nor does a family relationship create credit liability.
* **Absence of Permissible Purpose (15 U.S.C. § 1681b(a)):**
  * *No Written Instructions (§ 1681b(a)(2)):* The sibling gave no written instructions or consent.
  * *No Credit Transaction Involving the Consumer (§ 1681b(a)(3)(A)):* The credit transaction is with the business applicant. The sibling is not an applicant or obligor; a lender's unilateral interest in evaluating a third party for hypothetical backup support does not create a credit transaction involving that consumer.
  * *No Consumer-Initiated Business Transaction (§ 1681b(a)(3)(F)(i)):* The sibling initiated no transaction with the lender.
* **Improper Purpose & Certification (15 U.S.C. §§ 1681b(f), 1681e(a)):** Certifying a credit-underwriting purpose to a consumer reporting agency for a non-applicant contact violates user certification requirements.
* **Sequence for Additional Parties (12 C.F.R. § 1002.7(d)(1), (d)(5)):** If the applicant alone does not qualify, the lender may request an additional party. However, an additional party must affirmatively agree to assume liability. A contact cannot be converted into a guarantor or subjected to credit evaluation without formal application and consent.

---

### 3. Concrete Product & Compliance Actions

1. **System Guardrails:** Configure the loan origination system to disable credit report triggers from emergency or continuity contact fields. Restrict bureau inquiries strictly to verified primary applicants, co-applicants with documented joint intent, and confirmed guarantors.
2. **Form Copy:** Ensure application UI text explicitly states that emergency/continuity contacts are collected solely for operational reachability and are not credit applicants or evaluators.
3. **Notices:** No adverse action or FCRA notice is required for the sibling because the sibling never applied for credit and no report was obtained.
4. **Certification Alignment:** Verify that bureau integration credentials and certified use cases under § 1681e strictly mirror validated customer roles.

---

### 4. Unresolved Facts

* **None that alter the present answer.** If the business applicant fails individual qualification and the lender requires an additional party under § 1002.7(d)(5), the sibling could only be evaluated if formally designated, agreed to become a guarantor, and provided written instruction/authorization under § 1681b(a)(2).

*(For internal product counsel guidance; not legal advice to an end user.)*