### Legal & Compliance Assessment: Joint Application Intent

**Short Answer:** **No.** Under CFPB Regulation B, Applicant A entering Applicant B's data and providing the sole e-signature is **not sufficient** evidence of Applicant B's intent to apply for joint credit. Furthermore, Applicant B subsequently authenticating merely to upload income documents does not cure the defect if the flow records no affirmative statement of joint credit intent from B prior to the credit decision.

---

### Key Legal & Regulatory Issues

1. **Failure to Establish Joint Intent at Application (12 CFR § 1002.7(d)(1) & Official Staff Commentary)**
   - **Confirmed Authority:** 
     - 12 CFR § 1002.7(d)(1) prohibits a creditor from requiring an additional signature if an individual applicant qualifies independently, and expressly prohibits deeming the submission of joint financial information as an application for joint credit.
     - Official Interpretation 7(d)(1)-3 provides that a person's intent to be a joint applicant **must be evidenced at the time of application**. The method used to establish intent **must be distinct** from the means used to affirm the accuracy of financial information (e.g., uploading pay stubs or signing financial disclosures).
   - **Application to Facts:** Applicant B never signed the application, and uploading verification documents only affirms financial data, failing the requirement for an express, distinct affirmation of joint intent.

2. **FCRA Permissible Purpose Risk (15 U.S.C. § 1681b & § 1681e)**
   - **Confirmed Authority:** Under 15 U.S.C. § 1681b(a)(3)(A) and § 1681b(f), a user may only obtain and use a consumer report in connection with a credit transaction involving the consumer or with the consumer's written instructions.
   - **Legal Risk:** If the product pulled Applicant B's credit report based solely on Applicant A's submission without B's explicit authorization/application, the lender faces potential FCRA exposure for accessing a consumer report without a permissible purpose.

3. **Adverse Action & Notice Implications (12 CFR § 1002.9 & 15 U.S.C. § 1681m)**
   - If the joint request is denied or altered based on information obtained, adverse action notification rules apply. 
   - Under Reg B § 1002.9(f), adverse action notice may generally be provided to the primary applicant when multiple applicants apply. However, under FCRA § 1681m(a), if adverse action is taken based in whole or in part on B's consumer report, B must receive individual FCRA adverse action disclosures (credit score, scoring factors, CRA contact info).

---

### Unresolved Facts & Assumptions

* **Assumption:** The loan has not yet been formally decisioned or consummated, and credit underwriting is either pending or in-flight.
* **Unresolved:** Whether a consumer reporting agency (CRA) credit report was already pulled on Applicant B.

---

### Concrete Next Steps

#### 1. Product & UX Remediation
* **Implement Co-Applicant Joint Intent Gate:** Update the digital onboarding flow so that before Applicant B's credit report is pulled or the application is finalized, Applicant B must authenticate and complete a distinct, affirmative joint credit intent confirmation (e.g., an explicit checkbox/e-signature affirming: *"We intend to apply for joint credit"* distinct from terms of service or income verification).
* **Block Single-Signer Joint Submission:** Prevent Applicant A from finalizing a joint submission on behalf of another party without generating a separate invite/verification workflow for Applicant B.

#### 2. Handling In-Flight Applications
* **Pause Underwriting for Incomplete Joint Files:** Do not decision the file as a joint application. Send Applicant B a secure link to complete the joint intent declaration and e-signature prior to decisioning.
* **Fallback Evaluation:** If Applicant B declines or fails to confirm joint intent within a designated reasonable timeframe (see § 1002.9(c)), evaluate Applicant A for individual credit if requested, or issue an incomplete application notice.

#### 3. Lawyer Review & Compliance Controls
* **Audit Flow & Audit Trails:** Legal counsel should review the exact screen flow, copy, and timestamped audit logging to verify that joint intent documentation is captured separately from accuracy certifications.
* **FCRA Permissible Purpose Protocol:** Review the consumer credit pull trigger mechanism to ensure hard or soft pulls for co-applicants only occur *after* the co-applicant's verified electronic consent/joint intent is recorded.

---
*Disclaimer: This analysis is provided for internal product counsel guidance and does not constitute formal legal advice.*