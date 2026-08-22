### Direct Answer
Under **CFPB Regulation B, 12 C.F.R. § 1002.7(d)(4)**, the lender **may require the spouse to sign the control agreement** (and any ancillary security instruments necessary under governing law and the account agreement to create and perfect an enforceable lien).

However, under **12 C.F.R. § 1002.7(d)(1)** and **Official Interpretation § 1002.7(d)(4)-1**, the lender **may not require the spouse to sign the promissory note, loan agreement, or personal guarantee**, because the applicant qualifies individually and signing the control agreement alone is legally sufficient to make the collateral available upon default.

---

### Legal Analysis & Confirmed Authority

1. **Permissible Property Instrument Signature (§ 1002.7(d)(4)):**
   * When an applicant requests secured credit and offers jointly owned property as collateral, the creditor may require the non-applicant co-owner's signature on any instrument necessary, or reasonably believed necessary, to create a valid lien and make the property available upon default.
   * Because governing law and the account agreement require both joint owners to execute a control agreement to encumber the account, requiring the spouse's signature on that specific control agreement is permitted.

2. **Prohibition on Mandating Personal Liability (§ 1002.7(d)(1) & Comment 7(d)(4)-1):**
   * A creditor cannot require a spouse's signature on a credit instrument if the applicant individually meets creditworthiness standards. Offering joint collateral does not constitute an application for joint credit (§ 1002.7(d)(1)).
   * Official Interpretation § 1002.7(d)(4)-1 expressly bars requiring the spouse to sign the note when a security agreement alone suffices to make the property available on default.

3. **Integrated Instruments (Comment 7(d)(4)-3):**
   * If the lending platform uses an integrated document combining the note and security agreement, the spouse cannot sign a general signature block. The document must provide a distinct signature line with a clear, conspicuous legend stating that the spouse signs solely to grant a security interest and assumes no personal liability.

4. **FCRA Boundary (15 U.S.C. § 1681b & § 1681e):**
   * The spouse is solely a third-party collateral pledgor, not an applicant or guarantor. The lender has no permissible purpose under § 1681b(a)(3)(A) to pull a consumer report on the spouse, and automated credit bureau pulls must remain suppressed.

---

### Concrete Product & Legal Next Steps

* **Workflow & Document Generation:**
  * Configure the loan origination workflow to split closing packets: route the promissory note exclusively to the applicant, and route the control agreement/pledge agreement to both the applicant and spouse.
  * If integrated closing documents are used, inject an automated non-liability pledge legend beside the spouse's signature block.
* **Role Configuration:**
  * Tag the spouse in the Loan Origination System (LOS) strictly as a "Non-Borrower Collateral Owner / Pledgor" to prevent misclassification as a co-applicant or guarantor.
* **Counsel Review / Unresolved Provisions:**
  * Review the securities intermediary’s control agreement template to ensure it does not embed indemnity, fee-shifting, or personal warranty clauses that would inadvertently impose personal liability on the non-applicant spouse.