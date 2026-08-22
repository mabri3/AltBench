### 1. Direct Answer
**No.** The lender cannot lawfully obtain the sibling’s consumer report now. 

Under FCRA § 604(f) (**15 U.S.C. § 1681b(f)**) and **15 U.S.C. § 1681e**, a user may not obtain a consumer report without an authorized, certified statutory permissible purpose. An internal desire to evaluate a non-applicant third party for potential backup repayment does not establish a permissible purpose.

---

### 2. Legal Analysis & Authority

#### A. Lack of Permissible Purpose under 15 U.S.C. § 1681b
The sibling is merely an emergency/business-continuity contact—not an applicant, guarantor, surety, or property owner. A familial relationship or unilateral contact listing creates no statutory purpose:
* **Written Instructions (15 U.S.C. § 1681b(a)(2)):** Inapplicable. The sibling provided no written authorization or instructions.
* **Credit Transaction Involving the Consumer (15 U.S.C. § 1681b(a)(3)(A)):** Inapplicable. The sibling is not contractually liable, has not applied for credit, and is not a party to the credit transaction.
* **Consumer-Initiated Business Transaction (15 U.S.C. § 1681b(a)(3)(F)(i)):** Inapplicable. The sibling did not initiate or agree to any transaction with the lender.

#### B. Certification and User Limits (15 U.S.C. § 1681e & § 1681b(f))
Procuring a consumer report on a non-obligated contact under the business applicant’s credit file would violate statutory user certification requirements under § 1681e, exposing the lender to civil liability for noncompliance under § 1681b(f).

#### C. Role Distinction & Additional Party Sequence (12 C.F.R. § 1002.7(d))
Under Regulation B (§ 1002.2(e), § 1002.7(d)(5)), a contact cannot be treated as an applicant or guarantor. If the primary applicant does not qualify individually and underwriting requires personal credit support, the lender may request an additional party/guarantor. However, that individual must formally apply/agree and provide written authorization before any report may be ordered.

---

### 3. Concrete Next Steps

* **Product & Engineering:** Implement strict role-based hard blocks in the loan origination system (LOS) to prevent credit bureau pull triggers on contact, reference, or continuity roles. Ensure credit pulls can only execute for verified applicants/guarantors with active written consent on file.
* **Intake & Workflows:** If backup repayment is required to approve the loan, route the request into a formal additional-party/guarantor workflow to capture affirmative agreement and FCRA authorization before any bureau request is made.
* **Notices:** No adverse action notice is required for the sibling because the sibling never applied for credit and no consumer report was procured.
* **Counsel Review:** Audit bureau integration certifications to ensure subscriber use codes strictly match validated consumer application roles.

---
*(Note: Provided for internal product counsel guidance; not legal advice to an end user or a substitute for formal legal review.)*