### Direct Legal Answer
Under **CFPB Regulation B § 1002.7(d)(4)**, the lender **may require the spouse to sign the control agreement** (the instrument necessary under applicable governing law and the account agreement to create and perfect an enforceable lien making the securities account available upon default).

Because the applicant qualifies individually for the requested credit and the control agreement alone is legally sufficient to secure the collateral, the lender **may not require the spouse to sign the promissory note, loan agreement, or personal guarantee**, nor impose any personal liability on the spouse (§ 1002.7(d)(1) and Official Interpretation 7(d)(4)-1).

---

### Legal Authority & Material Issues

1. **Role Identification & Qualified Applicant Rule (§ 1002.2(e), § 1002.7(d)(1)):**
   * The applicant is the sole borrower and qualifies independently without relying on the spouse's creditworthiness or income.
   * The spouse is strictly a joint collateral owner/pledgor—not a joint applicant, co-borrower, or guarantor.
   * Under § 1002.7(d)(1), a creditor cannot require the signature of an applicant's spouse on any credit instrument if the applicant qualifies individually under the creditor's standards of creditworthiness.

2. **Permissible Scope of Secured Collateral Signatures (§ 1002.7(d)(4)):**
   * When an applicant requests secured credit and offers jointly held collateral, a creditor may require the non-applicant spouse's signature *only* on the instrument necessary, or reasonably believed necessary under applicable law, to make the property available to satisfy the debt on default.
   * Official Interpretation 7(d)(4)-1 expressly bars requiring the spouse to sign the note evidencing the credit obligation when signing only the security instrument is sufficient to make the collateral available.

3. **Handling of Integrated Instruments (Official Interpretation 7(d)(4)-3):**
   * If the transaction utilizes an integrated closing document that combines the note and security agreement, the spouse cannot be asked to sign a general borrower signature block.
   * The document must contain a distinct signature block with a clear, conspicuous legend next to the spouse's signature confirming that the signature is given solely to grant a security interest and creates no personal liability for repayment.

4. **FCRA Permissible Purpose Restrictions (15 U.S.C. § 1681b(a)(3)(A), § 1681b(f)):**
   * Because the spouse is solely a third-party pledgor and not an applicant or liable party, the credit transaction does not involve the extension of credit to the spouse.
   * Under 15 U.S.C. § 1681b(a)(3)(A) and § 1681b(f), the lender has no permissible purpose to pull a consumer report on the spouse under the credit-extension branch.

---

### Concrete Product & Operational Actions

* **Document Packaging & Signature Workflow:**
  * Configure the loan origination workflow to generate the note for the applicant's signature alone.
  * Deliver only the control agreement (and related security/pledge instruments) to the non-applicant spouse.
  * If integrated loan and security instruments are used, implement automated logic ensuring the spouse is presented solely with a segregated pledge signature line containing an explicit non-liability legend.
* **System Role Mapping:**
  * Record the spouse in the Loan Origination System (LOS) solely under the role of "Collateral Co-Owner / Third-Party Pledgor."
  * Ensure system safeguards block automated consumer report ordering on parties mapped to non-liable collateral owner roles.

---

### Unresolved Facts for Counsel Review

* **Intermediary Control Agreement Terms:** Confirm that the standard form control agreement required by the broker-dealer/custodian does not embed ancillary indemnity covenants or broad representations that could inadvertently impose independent personal liability on the spouse.