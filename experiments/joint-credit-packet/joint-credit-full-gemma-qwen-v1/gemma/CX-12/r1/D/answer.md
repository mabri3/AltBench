No. Based on the provided facts and authority, you may not automatically treat the spouse as a guarantor, pull their consumer report, or decline the loan application based on that report.

### Material Legal and Product Issues

1.  **Prohibited Automatic Spousal Liability:** Regulation B prohibits a creditor from requiring the signature of a spouse when an applicant requests individual credit and qualifies under the creditor's standards [Source A2: § 1002.7(d)(1)]. Even if a neutral policy requires business guarantees from owners or officers, a creditor may not automatically require that the spouses of those individuals also sign a guarantee [Source A2: Official interpretation 7(d)(6)(2)].
2.  **Lack of Permissible Purpose (FCRA):** Under 15 U.S.C. § 1681b, a consumer report may only be obtained for a statutory permissible purpose [Source A5]. The spouse in this set of facts did not apply, did not agree to guarantee, and did not provide written instructions. Marital status alone does not provide a permissible purpose to obtain a consumer report on a spouse [Matched Rule 6].
3.  **Improper Sequence of Qualification:** Per Regulation B, a creditor may only request an additional party (such as a guarantor) after first determining that the individual applicant does not qualify for the requested credit [Source A2: Official interpretation 7(d)(1)]. In these facts, the owner has not been found unqualified.

### Confirmed Authority vs. Inference
*   **Confirmed:** Regulation B § 1002.7(d) and its interpretations bar requiring a spouse's signature for a qualified individual applicant and bar automatic spousal guarantees for business loans.
*   **Confirmed:** 15 U.S.C. § 1681b restricts the procurement of consumer reports to specific permissible purposes.
*   **Inference:** This analysis assumes the transaction does not involve a community property state or specific jointly owned collateral that would trigger a limited signature request for property access. Even in such cases, a signature to make property available does not justify imposing personal liability via a guarantee unless supported by specific state law [Source A2: Official interpretation 7(d)(2)(1)].

### Concrete Next Steps

**Product Changes:**
*   **Disable Automaticity:** Remove any logic that automatically assigns a "guarantor" role to a spouse based on marital status.
*   **Reorder Workflow:** Ensure the system completes the qualification evaluation of the individual applicant before requesting an additional party.
*   **Control Report Pulls:** Block the triggering of a spouse's credit report unless there is a recorded, contemporaneous affirmative act (such as a signed application or written instructions) establishing a permissible purpose.

**Notices:**
*   No notices are currently required for the spouse as they are not an applicant and no lawful report should be pulled.

**Lawyer Review:**
*   **Certification Audit:** Review certifications made to consumer reporting agencies under 15 U.S.C. § 1681e to ensure they accurately reflect the transaction role and purpose for every report subject [Source A6].
*   **State Law Review:** Determine if the product operates in community property states to establish if limited (non-liability) signatures are required for specific assets [Source A2: § 1002.7(d)(3)].

**Clarification:**
Does the loan rely on any collateral jointly owned by the spouse? (Answering "Yes" would allow for a specific analysis of property-access signatures under § 1002.7(d)(2) or (4), but would not justify an automatic personal guarantee or a report pull without a supported permissible purpose.)