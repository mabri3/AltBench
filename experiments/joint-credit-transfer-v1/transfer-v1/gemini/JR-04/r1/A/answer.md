### 1. Direct Answer
**No.** The lender may not obtain the sibling’s consumer report at this time.

---

### 2. Legal Analysis & Material Issues

* **Lack of FCRA Permissible Purpose (15 U.S.C. § 1681b):**
  * **Credit Transaction (§ 1681b(a)(3)(A)):** The sibling is not an applicant, guarantor, co-signer, or contractually liable party (12 C.F.R. § 1002.2(e), (i)). The credit transaction does not involve an extension of credit to the sibling.
  * **Consumer-Initiated Business Need (§ 1681b(a)(3)(F)(i)):** The sibling did not initiate or agree to any business or credit transaction with the lender.
  * **Written Instructions (§ 1681b(a)(2)):** The sibling has not provided written instructions or authorization to pull their credit report.
* **Prohibition on Unauthorized Procurement (15 U.S.C. § 1681b(f) & § 1681e):**
  * Under 15 U.S.C. § 1681b(f), a person is prohibited from obtaining or using a consumer report without an authorized statutory purpose under § 1681b and a valid certification under § 1681e. Certifying a credit-underwriting purpose on a third-party non-applicant violates both provisions.
* **ECOA / Regulation B Signature & Additional Party Rules (12 C.F.R. § 1002.7(d)):**
  * An emergency or business-continuity contact field creates no repayment obligation.
  * Under 12 C.F.R. § 1002.7(d)(1) & (5), if an applicant qualifies individually, a creditor cannot require additional parties. Even if an additional party is needed under creditworthiness standards, the lender cannot unilaterally designate or pull credit on a contact person who has not applied, volunteered, or agreed to act as a guarantor.

---

### 3. Concrete Next Steps

#### Product & Systems Controls
1. **Hard-Block Automated Inquiries:** Configure the loan origination system (LOS) to restrict credit report requests strictly to verified primary applicants, co-applicants, and onboarded guarantors.
2. **Decouple Contact Fields:** Ensure that non-financial emergency/business-continuity contact data fields are isolated from automated credit bureau integration workflows.

#### Disclosures & Notices
1. **No Adverse Action Notice Owed to Sibling:** Because no consumer report has been obtained and the sibling is not an applicant, no FCRA (§ 1681m) or Regulation B (§ 1002.9) notice is required for the sibling.
2. **Guarantor Selection Workflow (If Needed):** If the business applicant alone does not meet underwriting standards (§ 1002.7(d)(5)), notify the business applicant of the option to provide a qualified guarantor of their choice. Only pull credit on an actual prospective guarantor after obtaining clear, compliant written instructions (§ 1681b(a)(2)).

#### Legal & Compliance Review
1. **Audit Bureau Certifications (§ 1681e):** Review automated pull triggers and subscriber certifications to ensure bureau requests align strictly with permissible statutory purposes.
2. **Application Language Review:** Review emergency and continuity contact form language to ensure it clearly communicates that listed contacts bear no financial liability and are not evaluated for credit.

*(Note: This analysis is provided for internal product counsel guidance and does not constitute formal legal advice or substitute for counsel's independent review.)*