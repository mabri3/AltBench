**Conclusion: No.** The lender may not lawfully obtain the sibling’s consumer report now.

### Material Legal & Regulatory Issues

1. **Lack of Permissible Purpose under the FCRA (15 U.S.C. § 1681b, § 1681e, § 1681b(f)):**
   - **Credit Transaction (§ 1681b(a)(3)(A)):** Applies only to credit transactions involving the consumer on whom the report is sought. Because the sibling is not an applicant, co-signer, or guarantor, no credit transaction involves the sibling.
   - **Business Transaction (§ 1681b(a)(3)(F)(i)):** Applies only to a legitimate business need in connection with a transaction *initiated by the consumer*. The sibling did not initiate or agree to any transaction.
   - **Written Instructions (§ 1681b(a)(2)):** The sibling gave no written authorization or instructions.
   - **Statutory Bar (§ 1681b(f)):** Obtaining or using a report without an authorized purpose under § 1681b and a valid certification under § 1681e is a direct statutory violation. A lender's desire to assess prospective backup repayment does not create a permissible purpose.

2. **ECOA / Regulation B Role Boundaries (12 C.F.R. § 1002.2, § 1002.7(d)):**
   - Under § 1002.7(d)(1) and (5), a creditor cannot require an additional party or guarantor unless the applicant fails to qualify independently under the creditor’s creditworthiness standards.
   - The sibling is strictly an emergency/business-continuity contact, not an applicant or person contractually liable (§ 1002.2(e), (i)). Unilaterally pulling a report to vet the contact as an obligor improperly conflates informational contact roles with credit applicants.

---

### Concrete Next Steps

* **Product & Engineering:**
  - **Enforce UI/Pipeline Hard Gates:** Ensure form fields designated for emergency contacts, references, or continuity personnel cannot trigger credit bureau API calls or soft/hard credit pulls.
  - **Role Segregation:** Maintain strict architectural separation between applicant/guarantor profiles (with verified permissible purpose) and secondary informational contacts.

* **Underwriting & Operations:**
  - If underwriting standards require a business-continuity guarantor for this credit facility, evaluate the primary applicant first under § 1002.7(d)(1). 
  - If an additional party is necessary (§ 1002.7(d)(5)), request a guarantor through proper application channels. The sibling may only be evaluated if they voluntarily agree to become a guarantor and provide signed written instructions/consent (§ 1681b(a)(2)).

* **Notices:**
  - No adverse action notices under FCRA or Regulation B (§ 1002.9) are required or permitted regarding the sibling at this stage, as no report was pulled and the sibling made no application.

* **Counsel Review:**
  - Audit bureau user agreements and end-user certifications (15 U.S.C. § 1681e) to ensure commercial intake workflows do not generate improper inquiries on listed non-borrower individuals.

*(Note: For internal product counsel discussion; not a substitute for formal legal review.)*