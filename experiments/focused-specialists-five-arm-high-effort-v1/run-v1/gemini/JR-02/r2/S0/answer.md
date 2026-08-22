### Conclusion
The lender **may require** the spouse to sign the control agreement (and any ancillary security instrument strictly necessary under governing law and the account agreement to create and perfect an enforceable lien on the securities account).

The lender **may not require** the spouse to sign the promissory note, loan agreement, or personal guarantee, nor impose any personal liability on the spouse.

---

### Legal Analysis & Authority
1. **Party Roles & Joint Credit (12 CFR § 1002.7(d)(1)):**
   * The applicant qualifies individually for secured credit. The spouse is solely a non-applicant joint property owner (pledgor), not a co-applicant or guarantor.
   * Under § 1002.7(d)(1), a creditor cannot deem the submission of jointly held assets as an application for joint credit.
2. **Permissible Signature for Collateral Enforceability (12 CFR § 1002.7(d)(4)):**
   * Under § 1002.7(d)(4), when secured credit is requested, a creditor may require the spouse's signature on any instrument necessary, or reasonably believed necessary under applicable law, to make the property available to satisfy the debt upon default (e.g., creating a valid lien).
   * Because governing law and the account agreement require both owners to execute a control agreement to create an enforceable lien, requiring the spouse's signature on that control agreement is permitted.
3. **Prohibition on Requiring Personal Liability (12 CFR § 1002.7(d)(1) & Official Interpretation 7(d)(4)-1):**
   * Because the applicant meets the creditor's creditworthiness standards individually, the lender cannot require an additional liable party or guarantor (§ 1002.7(d)(1), (d)(5)).
   * Official Interpretation 7(d)(4)-1 explicitly bars requiring the spouse to sign the note evidencing the obligation when signing the security agreement / control agreement alone is sufficient to make the collateral available on default.
4. **Integrated Documents (Official Interpretation 7(d)(4)-3):**
   * If the platform uses an integrated note and security agreement, the spouse cannot be asked to sign a general signature block. The document must feature a distinct signature line accompanied by a clear, conspicuous legend stating that the spouse signs solely to grant a security interest and assumes no personal liability.
5. **Consumer Reporting Alignment (15 U.S.C. § 1681b):**
   * Because the spouse is solely a non-applicant collateral owner and not a debtor or guarantor, the lender has no permissible purpose under 15 U.S.C. § 1681b(a)(3)(A) to obtain a consumer report on the spouse.

---

### Concrete Product & Operational Next Steps
* **Document Packaging:** Configure document generation to present the spouse only with the control agreement (or third-party pledge agreement). If an integrated document is used, automatically render a signature block with an express non-liability pledge legend.
* **LOS Role Classification:** Tag the spouse strictly as "Collateral Owner / Pledgor" (not "Co-Borrower" or "Guarantor") to avoid triggering joint intent disclosures or automated credit pulls.
* **Counsel Review:** Have legal counsel verify that the intermediary's standard control agreement contains no underlying indemnity or cross-default personal liability clauses.

*(Internal analysis for product counsel review; not legal advice to an end user.)*