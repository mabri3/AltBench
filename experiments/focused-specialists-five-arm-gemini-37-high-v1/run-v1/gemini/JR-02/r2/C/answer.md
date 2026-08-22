### Summary & Direct Answer
Under **CFPB Regulation B § 1002.7(d)(4)**, the lender **may require the spouse to sign the control agreement** because both co-owners' signatures are legally required under governing law and the account agreement to create an enforceable lien and make the collateral available upon default.

Because the applicant qualifies individually and the control agreement is sufficient to pledge the collateral, the lender **may not require the spouse to sign the promissory note, loan agreement, or personal guarantee** (§ 1002.7(d)(1) and Official Interpretation § 1002.7(d)(4)-1).

---

### Legal Authority & Material Issues

1. **Permissible Property Instrument Signature (§ 1002.7(d)(4)):**
   * In a secured credit transaction where an applicant offers jointly owned collateral, a creditor may require a non-applicant co-owner's signature on any instrument necessary (or reasonably believed necessary) under applicable law to create a valid security interest and make the asset available on default.
   * Here, the spouse acts solely as a non-applicant joint property owner. Because the control agreement is necessary to establish an enforceable lien, requiring the spouse to execute it is permitted.

2. **Prohibition Against Requiring Personal Liability (§ 1002.7(d)(1) & § 1002.7(d)(4) Comment 1):**
   * A creditor cannot require the signature of a spouse or additional party if the applicant qualifies individually under the creditor's standards. Submitting evidence of jointly held assets does not constitute an application for joint credit (§ 1002.7(d)(1)).
   * Official Interpretation § 1002.7(d)(4)-1 explicitly prohibits requiring a spouse to sign the note evidencing the obligation when signing the security agreement/control agreement alone suffices to make the property available.

3. **Integrated Instruments (§ 1002.7(d)(4) Comment 3):**
   * If the lender uses an integrated document combining the note and security agreement, the spouse cannot sign a general signature block. The document must place a clear legend next to the spouse’s signature stating that the signature is solely to grant a security interest and imposes no personal liability.

---

### Concrete Product & Operational Next Steps

* **Signature Routing:** Configure the document generation system to route the promissory note solely to the primary applicant, and present the non-applicant spouse only with the standalone control agreement (or a third-party pledge agreement).
* **Integrated Document Guardrail:** If an integrated closing instrument is used, implement a conditional signature block with explicit non-liability language for the spouse.
* **LOS Role Configuration:** Tag the spouse strictly as a "Non-Applicant Joint Owner / Pledgor" in the loan origination system to ensure automated workflows do not treat the spouse as a co-borrower or guarantor.
* **Counsel Review & Unresolved Terms:** Legal counsel should review the broker-dealer/intermediary’s control agreement template to confirm that it contains no embedded indemnity or debt assumption provisions that would impose personal liability on the spouse.