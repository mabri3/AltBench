### 1. Direct Answer
**No.** The lender may not obtain the sibling’s consumer report now.

---

### 2. Legal Analysis & Authority

* **Lack of FCRA Permissible Purpose (15 U.S.C. § 1681b):**
  * **Credit Transaction (§ 1681b(a)(3)(A)):** The sibling is not an applicant, guarantor, surety, or contractually liable party (12 C.F.R. § 1002.2(e), (i)). The transaction does not involve extending credit to, or reviewing an account of, the sibling.
  * **Consumer-Initiated Business Transaction (§ 1681b(a)(3)(F)(i)):** The sibling initiated no business transaction with the lender.
  * **Written Instructions (§ 1681b(a)(2)):** The sibling has provided no written instructions authorizing the pull.
  * **Relationship Irrelevance:** A familial relationship or emergency contact listing does not establish a statutory permissible purpose.
* **Prohibition on Unauthorized Procurement (15 U.S.C. § 1681b(f) & § 1681e):**
  * Section 1681b(f) prohibits obtaining or using a consumer report without an authorized § 1681b purpose and user certification under § 1681e. Pulling the sibling’s report would violate § 1681b(f) and false certification controls.
* **ECOA / Regulation B Limits (12 C.F.R. § 1002.7(d)):**
  * If the business applicant qualifies independently, the lender cannot require an additional party (§ 1002.7(d)(1)).
  * Even if an additional party is required under creditworthiness standards (§ 1002.7(d)(5)), the lender cannot unilaterally designate a non-applicant contact or evaluate them without their contemporaneous application, guarantee agreement, or consent.

---

### 3. Concrete Product Actions

1. **System Ingestion & LOS Controls:** Configure the Loan Origination System (LOS) to hard-block credit report pulls for emergency, continuity, or reference contacts. Restrict bureau integrations exclusively to designated applicants and onboarded guarantors.
2. **Certification Compliance (§ 1681e):** Verify that automated bureau inquiry workflows cannot submit certifications for individuals not contractually attached to a credit transaction.

---

### 4. Unresolved Facts That Could Change the Answer

* **Guarantor Qualification:** If the business applicant does not qualify individually and chooses to propose the sibling as an additional guarantor under § 1002.7(d)(5), the lender may obtain the sibling’s consumer report only after the sibling actually applies/agrees to guarantee (§ 1681b(a)(3)(A)) or provides written instructions under § 1681b(a)(2).

*(This analysis is provided for internal product counsel guidance and does not constitute formal legal advice or substitute for counsel's independent review.)*