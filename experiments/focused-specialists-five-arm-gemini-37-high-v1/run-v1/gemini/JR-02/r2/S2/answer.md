### Summary Conclusion
Under **CFPB Regulation B § 1002.7(d)(4)**, the lender **may require the non-applicant spouse to sign the control agreement** (and any security instruments necessary under applicable law and the account agreement to create an enforceable lien on the securities account).

Because the applicant qualifies individually and the control agreement alone suffices to make the collateral available upon default, the lender **may not require the spouse to sign the promissory note, loan agreement, or personal guarantee**, nor impose personal liability (§ 1002.7(d)(1); § 1002.7(d)(4) cmt. 1).

---

### Legal Authority & Analysis

1. **Permissible Security Signature (§ 1002.7(d)(4)):**
   * When an applicant requests secured credit and offers jointly owned property as collateral, a creditor may require the signature of a non-applicant spouse or co-owner on any instrument necessary (or reasonably believed necessary) under governing law to create a valid lien and make the asset available on default.
   * Under the fixed facts, governing law and the account agreement require both owners to sign a control agreement to encumber the account. Requiring the spouse's signature on the control agreement is therefore permissible.

2. **Prohibition on Requiring Personal Liability (§ 1002.7(d)(1) & § 1002.7(d)(4) cmt. 1):**
   * A creditor cannot require a spouse's signature on a credit instrument if the applicant qualifies individually.
   * Commentary § 1002.7(d)(4)-1 specifically prohibits requiring the spouse to sign the note when signing only the security instrument (the control agreement) is sufficient to make the collateral available.

3. **Integrated Instruments (§ 1002.7(d)(4) cmt. 3):**
   * If an integrated document combines the credit obligation and security agreement, the spouse cannot sign a general signature line. The instrument must provide a separate signature line with a clear, conspicuous legend stating that the spouse signs solely to grant a security interest and assumes no personal liability.

---

### Concrete Product & Legal Next Steps

* **Product & Document Configuration:**
  * Configure loan origination workflows to route only the control agreement (or a separate third-party pledge agreement) to the spouse.
  * Suppress promissory note and personal guaranty signature lines for the spouse. If an integrated agreement is used, ensure the conditional non-liability pledge legend is automatically applied.
* **Role & System Tagging:**
  * Tag the spouse in the loan origination system strictly as a "Non-Applicant Collateral Owner / Pledgor," preventing inadvertent classification as a co-borrower or guarantor.
* **Counsel Follow-Up & Unresolved Terms:**
  * Review the custodian’s third-party control agreement form to verify that it creates an enforceable lien without embedding indemnity or personal liability provisions that would bind the spouse beyond the pledged account.