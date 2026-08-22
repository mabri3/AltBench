### Direct Answer
No. The lender may not obtain the sibling’s consumer report now.

### Legal Analysis & Material Issues
- **Role Identification:** Under 12 C.F.R. § 1002.2(e) and (i), the sibling is strictly an emergency and continuity contact—not an applicant, guarantor, co-signer, or contractually liable party. Listing an individual in an informational contact field creates no legal or financial liability.
- **Lack of FCRA Permissible Purpose (15 U.S.C. § 1681b):**
  - *Credit Transaction (§ 1681b(a)(3)(A)):* The credit transaction is with the business applicant, not the sibling. Because the sibling is not liable for the debt, the transaction does not involve the sibling.
  - *Written Instructions (§ 1681b(a)(2)):* The sibling has provided no written instructions authorizing the procurement of a consumer report.
  - *Business Transaction (§ 1681b(a)(3)(F)(i)):* The sibling did not initiate or participate in a business transaction with the lender.
  - A lender's unilateral desire to evaluate contingent backup repayment and a family relationship do not establish a statutory permissible purpose.
- **Procurement & Certification Limits (15 U.S.C. § 1681b(f), § 1681e):**
  - Section 1681b(f) prohibits obtaining or using a consumer report without an authorized purpose under § 1681b and a valid purpose certification under § 1681e. Pulling a consumer report on a non-obligated third party violates these statutory requirements.
- **ECOA / Regulation B Signature Rules (12 C.F.R. § 1002.7(d)):**
  - Under § 1002.7(d)(1) and (5), a creditor must first assess the applicant’s individual creditworthiness before seeking additional parties. If an additional party is required, the applicant selects the party; the creditor cannot unilaterally draft a listed contact or pull their credit.

### Concrete Product & Operational Next Steps
1. **System & Workflow Controls:** Implement hard technical blocks in the loan origination system (LOS) to isolate emergency, reference, and continuity contact fields from automated credit pull integrations. Restrict credit bureau pulls strictly to validated primary applicants, joint applicants, and confirmed guarantors.
2. **Additional Party Workflow:** If the applicant does not qualify individually and personal liability of an additional party is necessary under creditworthiness standards (§ 1002.7(d)(5)), permit the applicant to propose a qualified guarantor. Do not initiate a report pull until the prospective guarantor agrees to serve and submits written instructions (§ 1681b(a)(2)) or an application.
3. **Compliance Review:** Audit bureau integration endpoints and user certification procedures under § 1681e to verify that reports are requested solely for certified, lawful purposes.

### Unresolved Facts
- None under the fixed facts. Unless the sibling affirmatively agrees to become an applicant/guarantor or provides valid written instructions under 15 U.S.C. § 1681b(a)(2), no permissible purpose exists.

*(This response provides internal product counsel analysis and is not formal legal advice or a substitute for counsel's review.)*