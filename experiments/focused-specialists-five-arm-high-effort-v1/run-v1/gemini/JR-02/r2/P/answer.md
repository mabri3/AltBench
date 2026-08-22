### Direct Answer
Under **CFPB Regulation B § 1002.7(d)(4)**, the lender **may require the non-applicant spouse to sign only the control agreement** (and any ancillary security instruments necessary under governing law and the account agreement to create and perfect an enforceable lien on the securities account).

Because the applicant qualifies individually for the requested credit and the control agreement alone is legally sufficient to make the collateral available upon default, the lender **may not require the spouse to sign the promissory note, loan agreement, or a personal guarantee**, nor impose any personal liability (§ 1002.7(d)(1); § 1002.7(d)(4) Official Interpretation 1).

---

### Legal Analysis & Governing Authority

1. **Permissible Property Instrument (§ 1002.7(d)(4)):**
   * When an applicant requests secured credit and offers jointly owned property as collateral, the creditor may require the non-applicant co-owner’s signature solely on instruments necessary (or reasonably believed necessary under applicable law) to make the property available to satisfy the debt upon default.
   * Under governing law and the account agreement, executing the control agreement creates an enforceable lien. Requiring the spouse to sign the control agreement is fully permitted.

2. **Prohibition on Requiring Personal Liability (§ 1002.7(d)(1) & Official Interpretation 7(d)(4)-1):**
   * Where an applicant qualifies individually under the creditor's standards, the creditor cannot require the signature of the applicant's spouse on any credit instrument (§ 1002.7(d)(1)).
   * Offering jointly owned collateral does not constitute an application for joint credit (§ 1002.7(d)(1)).
   * Under Official Interpretation § 1002.7(d)(4)-1, because signing the control agreement alone is sufficient to make the collateral available, the creditor is prohibited from requiring the spouse to sign the note or assume personal liability.

3. **Integrated Instruments (§ 1002.7(d)(4) Official Interpretation 3):**
   * If the credit obligation and security agreement are combined into an single integrated instrument, the spouse cannot be asked to sign a general signature block. The document must include a clear, conspicuous legend next to the spouse’s signature line specifying that the signature is provided solely to grant a security interest and imposes no personal liability.

---

### Concrete Product & Operational Next Steps

* **Signature Routing & Document Generation:**
  * Configure the loan origination workflow to split document packages: deliver the note and security agreement to the borrower, but route only the control agreement (or a standalone third-party pledge agreement) to the non-applicant spouse.
  * Ensure promissory note and guarantee signature lines are strictly suppressed for the non-applicant spouse. If an integrated agreement is used, automatically apply the required non-liability pledge legend.
* **LOS Role Configuration & Recordkeeping:**
  * Tag the spouse in the loan origination system (LOS) exclusively as a "Collateral Co-Owner / Pledgor," and not as a co-applicant, co-borrower, or guarantor.
  * Retain underwriting documentation evidencing the applicant’s independent credit qualification alongside the executed control agreement.
* **Counsel Verification:**
  * Counsel should verify that the specific securities intermediary/broker-dealer control agreement template contains no indemnity, repurchase, or secondary personal liability covenants that would obligate the spouse beyond the pledged account assets.