### Direct Answer
No. The lender may not obtain the sibling's consumer report now.

---

### Legal Analysis & Permissible Purpose

1. **No Statutory Permissible Purpose (15 U.S.C. § 1681b):**
   * **Credit Transaction (§ 1681b(a)(3)(A)):** The transaction does not involve an extension of credit to the sibling. Under 12 C.F.R. § 1002.2(e) and (i), the sibling is not an applicant, guarantor, or contractually liable party. A familial relationship or emergency contact listing does not create credit liability or a permissible purpose.
   * **Consumer-Initiated Business Need (§ 1681b(a)(3)(F)(i)):** The sibling did not initiate or participate in a business transaction with the lender.
   * **Written Instructions (§ 1681b(a)(2)):** The sibling has given no written instructions authorizing the lender to procure the report.

2. **Statutory Prohibition & Certification Limits (15 U.S.C. § 1681b(f), § 1681e(a)):**
   * Section 1681b(f) prohibits obtaining or using a consumer report without an authorized purpose certified under § 1681e. 
   * Under § 1681e(a), a user must certify the specific permissible purpose for which the report is sought and certify it will be used for no other purpose. Obtaining a consumer report on a non-applicant emergency contact to evaluate hypothetical backup repayment violates both provisions.

3. **Regulation B Additional Party Rules (12 C.F.R. § 1002.7(d)):**
   * An emergency or continuity contact field creates no legal obligation to repay.
   * Under § 1002.7(d)(1) and (d)(5), the lender must first evaluate the applicant under its creditworthiness standards. If an additional party is required to support the credit, the creditor may request a guarantor or co-signer, but the creditor cannot unilaterally draft a listed contact into a guarantor role or pull their credit without their voluntary agreement and written instructions.

---

### Concrete Next Steps

* **Product & Systems Controls:**
  * Configure the loan origination workflow to strictly prohibit and technically block credit report pulls on contact fields (e.g., emergency, continuity, or reference contacts).
  * Gate consumer credit pull requests so they can only execute for individuals verified as primary applicants, joint applicants, or onboarded guarantors who have provided written authorization.
* **Workflow & Documentation:**
  * If the primary applicant does not qualify individually, follow the § 1002.7(d)(5) process by requesting an additional party. 
  * If the sibling is proposed and voluntarily agrees to act as a guarantor, obtain the sibling's written instructions under § 1681b(a)(2) prior to pulling their report.
* **Compliance & Legal Review:**
  * Audit consumer reporting agency subscriber certifications (§ 1681e(a)) to ensure system-generated inquiries align with verified permissible roles.

---

### Unresolved Facts
* **Potential Changes:** None on the current record. The outcome would change only if the sibling voluntarily agrees to serve as a guarantor and provides compliant written instructions under § 1681b(a)(2).