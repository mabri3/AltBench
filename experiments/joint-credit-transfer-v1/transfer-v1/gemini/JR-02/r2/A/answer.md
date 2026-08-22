### Summary Conclusion
Under **CFPB Regulation B § 1002.7(d)(4)**, the lender **may require the spouse to sign the control agreement** (and any ancillary security instruments necessary under governing law and the account agreement to create and perfect an enforceable lien on the securities account). 

However, because the applicant qualifies individually and the control agreement alone is legally sufficient to make the collateral available upon default, the lender **may not require the spouse to sign the promissory note, loan agreement, or personal guarantee**, nor impose any personal liability on the spouse.

---

### Legal Authority & Material Issues

1. **Permissible Spousal Signature for Collateral Access (§ 1002.7(d)(4)):**
   * When an applicant requests secured credit and offers jointly held property as collateral, the creditor may require the non-applicant spouse's signature on any instrument necessary, or reasonably believed necessary, under applicable law to create a valid security interest and make the asset available upon default.
   * Under the fixed facts, governing law and the account agreement require both joint owners to sign a control agreement to create an enforceable lien. Requiring the spouse to execute the control agreement falls squarely within § 1002.7(d)(4).

2. **Prohibition on Requiring Personal Liability (§ 1002.7(d)(1) & § 1002.7(d)(4) Official Interpretation 1):**
   * Under § 1002.7(d)(1), a creditor shall not require the signature of an applicant's spouse on any credit instrument if the applicant individually qualifies under the creditor's standards of creditworthiness.
   * Official Staff Commentary § 1002.7(d)(4)-1 specifically clarifies that a creditor *may not* require the spouse to sign the note evidencing the credit obligation if signing only the security agreement / control agreement is sufficient to make the property available upon default.

3. **Integrated Instruments (§ 1002.7(d)(4) Official Interpretation 3):**
   * If the lending platform uses an integrated closing instrument combining the credit obligation and security agreement, the spouse cannot be asked to sign a general signature block. 
   * Instead, the document must include a distinct signature line and a clear, conspicuous legend next to the spouse's signature specifying that the spouse is signing solely to grant a security interest in the collateral and assumes no personal liability for repayment.

4. **FCRA / Credit Reporting Alignment (15 U.S.C. § 1681b):**
   * Consistent with the fixed facts, the spouse is acting solely as a non-applicant co-owner/pledgor of collateral and is not an applicant or guarantor. The lender has no permissible purpose under § 1681b(a)(3)(A) to pull a consumer report on the spouse without independent authorization.

---

### Concrete Product & Operational Next Steps

* **Product & Document Generation:**
  * Configure the loan generation workflow to split signature packages: the applicant signs the note and security/control agreement, while the non-applicant spouse is presented only with the control agreement (or a separate third-party pledge agreement).
  * If integrated documents are used, ensure an automated conditional signature block is generated for the spouse with an explicit non-liability pledge legend.
* **Role & Data Model Configuration:**
  * Tag the spouse in the loan origination system (LOS) strictly as an "Owner of Collateral / Pledgor" rather than a "Co-Applicant," "Co-Borrower," or "Guarantor" to prevent accidental joint intent flags or credit report pulls.
* **Legal Counsel Verification:**
  * Confirm that the specific securities intermediary/broker-dealer's control agreement template does not embed indemnity or personal liability clauses that would inadvertently bind the spouse beyond the pledged account value.