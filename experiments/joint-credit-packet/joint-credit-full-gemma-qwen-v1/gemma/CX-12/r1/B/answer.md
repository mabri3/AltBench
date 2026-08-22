No. Based on the provided facts and authority, you may not automatically treat the spouse as a guarantor, pull their consumer report, or decline the application based on that report.

### Material Legal and Product Issues

1.  **Prohibited Mandatory Spousal Signature:** Under Regulation B, when an applicant requests individual credit and qualifies under the creditor's standards, the creditor generally may not require the signature of another person [Source A2: § 1002.7(d)(1)]. Specifically, you cannot automatically require a spouse to guarantee a loan simply because the applicant is married [Source A2: Official Interpretation 7(d)(6)(2); Matched Rule 4].
2.  **Lack of Permissible Purpose (FCRA):** To pull a consumer report, you must identify a statutory permissible purpose under 15 U.S.C. § 1681b [Source A5]. In this case, the spouse did not apply for credit, did not agree to guarantee, and did not provide written instructions. Marital status alone does not establish a permissible purpose to pull a spouse's report [Matched Rule 6].
3.  **Unauthorized Adverse Action:** Since the spouse is not a legal applicant or guarantor and no permissible purpose for the report exists, using the spouse's credit data to decline the loan would be an unauthorized use of a consumer report and a violation of the signature rules under Regulation B.

### Confirmed Authority vs. Inference
*   **Confirmed:** Regulation B § 1002.7(d) and its interpretations prohibit requiring a spouse's signature if the primary applicant is qualified. 15 U.S.C. § 1681b defines the strict limits on when a consumer report may be obtained.
*   **Inference:** I have assumed this is not a community property state transaction requiring a spouse's signature for property access, as those facts were not provided; however, even in such cases, a signature for property access does not justify requiring personal liability (a guarantee) [Source A2: Official Interpretation 7(d)(2)(1)].

### Concrete Next Steps

**Product Changes:**
*   **Stop the Workflow:** Immediately disable any automated logic that treats a spouse as a guarantor or triggers a credit pull for a spouse based solely on the primary applicant's marital status.
*   **Update Application Logic:** Ensure the system only pulls reports for the requesting individual until they are found unqualified, at which point the product may *request* (but not *require* to be a spouse) an additional party.

**Notices:**
*   No notices to the spouse are currently required or permitted because no lawful credit transaction with the spouse has been initiated.

**Lawyer Review:**
*   Review the current “certifications” provided to consumer reporting agencies to ensure they are not claiming a permissible purpose (e.g., "credit transaction involving the consumer") for spouses who have not actually applied or been established as guarantors [Source A6: § 1681e].
*   Verify if any state-specific community property laws apply to this product's footprint that might require limited property-access signatures (though not full guarantees).

**Clarification:**
Does the loan rely on any collateral jointly owned by the spouse? (If yes, this may allow for a limited signature for property access, but still does not permit an automatic guarantee or a report pull without a distinct permissible purpose).