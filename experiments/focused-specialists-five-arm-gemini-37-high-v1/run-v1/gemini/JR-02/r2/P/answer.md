### Summary Conclusion
Under **CFPB Regulation B § 1002.7(d)(4)**, the lender **may require the spouse to sign the securities account control agreement** to create an enforceable security interest and make the pledged collateral available upon default.

Because the applicant qualifies individually and the control agreement is legally sufficient to encumber the account, the lender **may not require the spouse to sign the promissory note, credit agreement, or personal guarantee**, nor impose any personal liability on the spouse (§ 1002.7(d)(1), (d)(4)).

---

### Controlling Legal Analysis

1. **Role Identification & Applicant Status:**
   * The applicant is an individually qualified borrower seeking secured credit.
   * The spouse is solely a non-applicant joint property owner. Joint asset ownership or marriage does not make the spouse an applicant, joint applicant, or guarantor under 12 CFR § 1002.2(e) and § 1002.7(d)(1).

2. **Permissible Property Instrument vs. Prohibited Personal Liability (§ 1002.7(d)(4)):**
   * **Security Instrument Permitted:** Under 12 CFR § 1002.7(d)(4), when an applicant offers jointly owned property as security, a creditor may require the non-applicant spouse's signature on any instrument necessary (or reasonably believed necessary) under applicable state law to make the property available upon default. Requiring execution of the control agreement is permissible because it is required under governing law and the account agreement to create an enforceable lien.
   * **Personal Liability Impermissible:** Under § 1002.7(d)(1) and Official Interpretation § 1002.7(d)(4)-1, a creditor cannot require the spouse to sign the note evidencing the debt if executing only the security agreement/control agreement is sufficient to make the collateral available.

3. **Integrated Instruments (Official Interpretation § 1002.7(d)(4)-3):**
   * If the lender uses an integrated document combining the note and security agreement, the spouse cannot be asked to sign a general signature block. The document must include a distinct signature line and a clear, conspicuous legend specifying that the spouse signs solely to grant a security interest and assumes no personal liability for repayment.

---

### Concrete Product & Operational Next Steps

* **Workflow Routing & Document Packages:** Configure the loan origination workflow to split signature packages. Route the promissory note solely to the primary applicant, and present only the control agreement (or a separate third-party pledge agreement) to the non-applicant spouse.
* **Integrated Form Controls:** If integrated loan documents are used, automate the placement of a non-liability pledge legend adjacent to the spouse’s signature block.
* **LOS Role Configuration:** Tag the spouse strictly as a "Non-Applicant Collateral Owner / Pledgor" in the Loan Origination System (LOS) to prevent automated personal liability demands or unintended credit pulls.

---

### Lawyer Review & Unresolved Facts

* **Control Agreement Recourse Review:** Counsel must verify that the specific broker-dealer's control agreement template does not include indemnity, warranty, or recourse clauses that would inadvertently impose personal liability on the spouse beyond the pledged account assets.
* **Governing Law Confirmation:** Confirm under applicable state commercial law (UCC Articles 8 and 9) that no additional property-access filings or instruments are required.

*(Note: This analysis is provided for internal product counsel guidance and does not constitute formal legal advice or substitute for counsel's independent review.)*