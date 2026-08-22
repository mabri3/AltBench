### Conclusion
Under **CFPB Regulation B § 1002.7(d)(4)**, the lender **may require the non-applicant spouse to sign the control agreement** (the security instrument necessary under governing law and the account agreement to create an enforceable lien). 

Because the applicant qualifies independently and the control agreement is sufficient to make the collateral available upon default, the lender **may not require the spouse to sign the promissory note, loan agreement, guarantee, or any instrument imposing personal liability** (§ 1002.7(d)(1), (d)(4)).

---

### Legal Analysis

1. **Permissible Security Instrument Signature (§ 1002.7(d)(4)):**
   * When an applicant offers jointly owned property as security for credit, the creditor may require the non-applicant spouse’s signature on any instrument necessary, or reasonably believed necessary under applicable law, to create an enforceable lien and make the collateral available on default.
   * Under the fixed facts, governing law and the account agreement require both joint owners to sign a control agreement to encumber the securities account. Requiring the spouse to execute the control agreement is permissible under § 1002.7(d)(4).

2. **Prohibition on Requiring Personal Liability (§ 1002.7(d)(1) & Official Interpretation 7(d)(4)-1):**
   * Under § 1002.7(d)(1), a creditor cannot require the signature of an applicant's spouse on a credit instrument if the applicant independently qualifies under the creditor's standards of creditworthiness.
   * Official Interpretation 7(d)(4)-1 explicitly provides that a creditor may not require the non-applicant spouse to sign the note when signing only the security agreement is sufficient to make the property available upon default.

3. **Integrated Instruments (Official Interpretation 7(d)(4)-3):**
   * If the lender uses an integrated document combining the debt obligation and security agreement, the spouse cannot be asked to sign a general signature line.
   * The instrument must include a distinct signature block with a clear, conspicuous legend specifying that the spouse signs solely to grant a security interest and assumes no personal liability.

---

### Concrete Product & Legal Next Steps

* **Product Workflow & Signature Routing:**
  * Configure the loan generation workflow to separate signature packages: route the promissory note exclusively to the applicant, and route only the control agreement (or a separate third-party pledge agreement) to the non-applicant spouse.
  * If integrated instruments are used, automate the inclusion of a collateral-only signature line accompanied by a non-liability legend for the spouse.
* **Systemic Role Configuration:**
  * Tag the spouse strictly as a "Collateral Owner / Pledgor" in the loan origination system—never as a "Co-Borrower," "Joint Applicant," or "Guarantor"—to prevent automated generation of liability instruments.
* **Counsel Review & Unresolved Terms:**
  * **Unresolved Term to Verify:** Counsel must review the specific broker-dealer / intermediary control agreement template to confirm it does not contain standard indemnity, warranty, or reimbursement provisions that would inadvertently impose personal liability on the non-applicant spouse beyond pledging the account.