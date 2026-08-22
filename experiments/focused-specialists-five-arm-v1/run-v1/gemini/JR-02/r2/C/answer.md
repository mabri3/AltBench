### Legal Analysis & Direct Answer

Under **CFPB Regulation B § 1002.7(d)(4)**, the lender **may require the spouse to sign the control agreement** because it is necessary under governing law and the account agreement to create an enforceable lien and make the pledged collateral available upon default.

However, under **§ 1002.7(d)(1)** and **Official Interpretation 7(d)(4)-1**, because the applicant qualifies individually for the credit requested and the control agreement is sufficient to make the collateral available, the lender **may not require the spouse to sign the promissory note, loan agreement, or personal guarantee**, nor impose personal liability for repayment.

#### Key Regulatory Principles:
1. **Separation of Property Access and Personal Liability:** The spouse is a non-applicant joint collateral owner, not a co-applicant or guarantor. When an applicant qualifies independently for secured credit, a creditor may require a non-applicant joint owner's signature only on instruments necessary (or reasonably believed necessary) to make the security available on default (§ 1002.7(d)(4)).
2. **Integrated Instruments:** If the platform uses an integrated document combining the promissory note and security agreement, the spouse may not be required to sign a general signature block. The document must include a distinct signature line for the spouse with a clear, conspicuous legend specifying that the signature is solely to grant a security interest and does not impose personal liability (Official Interpretation 7(d)(4)-3).

---

### Concrete Product & Operational Actions

* **Role & System Tagging:** Classify the spouse in the Loan Origination System (LOS) exclusively as a "Non-Applicant Collateral Owner / Pledgor." Prevent automated workflows from categorizing the spouse as a co-borrower or guarantor.
* **Document Routing:** Configure the document generation and e-sign workflows to route only the control agreement (or third-party pledge instrument) to the non-applicant spouse. Ensure the promissory note and any personal guarantee are restricted to the applicant.
* **Integrated Document Safeguards:** If integrated loan/security documents are used, automate the inclusion of the non-liability pledge legend adjacent to the spouse’s signature line.

---

### Legal Follow-Up & Review

* **Intermediary Control Agreement Terms:** Have legal counsel verify that the third-party account control agreement enforceably perfects the security interest under applicable law without containing ancillary indemnity, warranty, or default covenants that could inadvertently create personal liability for the spouse.