### Summary Conclusion
Under **CFPB Regulation B § 1002.7(d)(4)**, the lender **may require the spouse to sign the control agreement** (and any ancillary security instruments necessary under governing law and the account agreement to create and perfect an enforceable lien). 

Because the applicant qualifies individually and a signed control agreement alone is legally sufficient to make the collateral available upon default, the lender **may not require the spouse to sign the promissory note, loan agreement, or personal guarantee**, nor impose any personal liability (§ 1002.7(d)(1) & Official Interpretation 7(d)(4)-1).

---

### Legal Authority & Material Issues

1. **Permissible Spousal Signature for Collateral Access (§ 1002.7(d)(4)):**
   * A creditor may require the signature of a non-applicant spouse or co-owner on any instrument necessary, or reasonably believed necessary, under applicable state law to create a valid lien and make offered collateral available upon default. 
   * Requiring the spouse to sign the control agreement is permissible because it is legally required to establish control and an enforceable security interest.

2. **Prohibition on Requiring Personal Liability (§ 1002.7(d)(1) & Official Interpretation 7(d)(4)-1):**
   * When an applicant individually satisfies the creditor’s creditworthiness standards, the creditor cannot require a spouse's signature on a credit instrument.
   * Official Interpretation 7(d)(4)-1 explicitly bars requiring the spouse to sign the note when executing the security/control instrument alone is sufficient to make the property available upon default.

3. **Integrated Instruments (Official Interpretation 7(d)(4)-3):**
   * If the credit agreement and security agreement are combined into a single integrated document, the spouse cannot be asked to sign a general signature line. 
   * The instrument must include a separate signature line with a clear, conspicuous legend specifying that the spouse signs solely to grant a security interest and assumes no personal liability.

4. **FCRA Permissible Purpose Limits (15 U.S.C. §§ 1681b, 1681e):**
   * The spouse is purely a collateral pledgor, not an applicant, co-borrower, or guarantor. Individual credit requested by one spouse does not provide a permissible purpose under § 1681b(a)(3)(A) to pull the non-applicant spouse's consumer report.

---

### Concrete Next Steps

* **Product & Workflow:**
  * Configure loan generation workflows to present the note solely to the primary applicant.
  * Route only the control agreement (or a dedicated third-party pledge agreement) to the non-applicant spouse.
  * If integrated instruments are used, automate inclusion of the mandatory non-liability pledge legend beside the spouse's signature block.
* **LOS Role Tagging & Controls:**
  * Tag the spouse strictly as "Collateral Owner / Pledgor" in the Loan Origination System (LOS). Hard-code systematic blocks to prevent joint-intent flags and automated credit pulls against the spouse.
* **Counsel & Document Review:**
  * Review the broker-dealer/custodian control agreement template to ensure boilerplate terms do not include broad indemnity or recourse clauses that would backdoor personal liability onto the spouse.