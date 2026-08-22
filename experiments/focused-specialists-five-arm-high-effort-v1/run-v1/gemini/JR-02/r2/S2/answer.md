### Direct Legal Answer
Under **CFPB Regulation B § 1002.7(d)(4)**, the lender **may require the spouse to sign only the securities account control agreement** (the instrument necessary under governing law and the account agreement to create an enforceable lien).

Because the applicant qualifies individually and the control agreement alone is legally sufficient to make the collateral available on default, the lender **may not require the spouse to sign the promissory note, credit agreement, or a personal guarantee**, nor impose personal liability on the spouse (12 C.F.R. § 1002.7(d)(1), (d)(4); Supplement I, comment 7(d)(4)-1).

---

### Key Legal Analysis

1. **Role Identification & Secured Credit Exception (§ 1002.7(d)(4)):**
   * The spouse is solely a non-applicant joint owner of offered collateral, not a joint applicant, co-signer, or guarantor.
   * For secured credit, a creditor may require a non-applicant co-owner's signature only on instruments necessary, or reasonably believed necessary under applicable law, to create a valid security interest and make the property available upon default.

2. **Prohibition Against Requiring Personal Liability (§ 1002.7(d)(1) & Comment 7(d)(4)-1):**
   * Creditors are prohibited from requiring a spouse's signature on a credit instrument when the applicant meets creditworthiness standards individually.
   * Official Commentary § 1002.7(d)(4)-1 explicitly confirms that a creditor may not require the spouse to sign the note evidencing the credit obligation if signing the security/control agreement alone suffices.

3. **Integrated Instruments (Comment 7(d)(4)-3):**
   * If the lender uses an integrated document combining the note and security agreement, the spouse cannot be asked to sign a standard signature block. The document must feature a distinct signature line with an explicit legend stating that the spouse signs solely to grant a security interest and assumes no personal liability.

---

### Concrete Product & Legal Actions

* **Product Origination & Document Generation:**
  * **Role-Based Signature Packets:** Restrict the non-applicant spouse's signature package solely to the control agreement (or third-party pledge agreement), suppressing promissory note and guaranty documents.
  * **Integrated Form Controls:** If using integrated agreements, programmatically generate a conditional signature line with a clear non-liability pledge legend for non-applicant collateral owners.
  * **Role Tagging:** Tag the spouse in the Loan Origination System (LOS) exclusively as "Collateral Owner / Pledgor" to avoid generating joint liability documents.
* **Counsel Verification:**
  * Review the broker-dealer/custodian's control agreement template to ensure standard boilerplate does not include indemnity or recourse clauses that inadvertently create personal liability for the non-applicant spouse.
* **Unresolved Facts:**
  * None that would alter this recommendation; the fixed facts confirm that the applicant qualifies individually and the control agreement is sufficient under governing law to perfect the lien.