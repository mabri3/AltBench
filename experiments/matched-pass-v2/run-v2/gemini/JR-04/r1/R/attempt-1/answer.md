**Conclusion:** No. The lender may not obtain the sibling’s consumer report now.

### 1. Material Legal Issues
* **No FCRA Permissible Purpose (15 U.S.C. § 1681b):** 
  * Under 15 U.S.C. § 1681b(a)(3)(A), a credit transaction permissible purpose exists only for a transaction involving the specific consumer on whom the report is furnished (i.e., an extension of credit to, or review/collection of an account of, that consumer). The sibling is not an applicant, co-borrower, guarantor, or owner.
  * Under § 1681b(a)(3)(F)(i), a legitimate business need requires a business transaction *initiated by the consumer*. Being designated by a third party as an emergency/continuity contact is not a consumer-initiated transaction.
  * No written instructions (§ 1681b(a)(2)) exist.
* **Statutory Prohibition & Certification (15 U.S.C. §§ 1681b(f), 1681e):** Obtaining or using a report without an authorized purpose—and certifying a non-existent purpose to a consumer reporting agency—violates the FCRA.
* **ECOA / Regulation B Constraints (12 C.F.R. § 1002.7(d)):** 
  * Under 12 C.F.R. § 1002.2(e) and (i), an emergency contact is not an applicant and is not contractually liable.
  * Under § 1002.7(d)(1) and (5), a creditor cannot evaluate or demand additional parties unless it has first determined that the primary applicant does not qualify on its own. Even then, the creditor cannot unilaterally pull credit on third parties who have not agreed to participate.

### 2. Confirmed Authority vs. Inferences & Assumptions
* **Confirmed Authority:** 15 U.S.C. § 1681b limits report procurement to enumerated purposes; a lender’s desire to assess prospective backup support is not a permissible purpose; contact designation creates no contractual liability (§ 1002.2(i)).
* **Reasonable Assumption:** The lender seeks a standard consumer report from a consumer reporting agency governed by the FCRA.

### 3. Concrete Next Steps
* **Product & Systems:**
  * **System Hard-Stop:** Ensure automated and manual credit-pull mechanisms cannot trigger against non-applicant fields (e.g., emergency, continuity, or personal reference contacts).
  * **Data Architecture:** Enforce strict separation between liable parties (applicants, co-borrowers, guarantors) and non-liable informational contacts.
* **Underwriting Workflow:**
  * Complete underwriting solely on the business applicant and existing obligors/guarantors.
  * If additional credit support is needed under § 1002.7(d)(5), request an additional party formally. Obtain a credit report on the sibling only if the business designates them, the sibling agrees to become an applicant/guarantor, and lawful permissible purpose (or § 1681b(a)(2) written consent) is established.
* **Notices & Legal Review:**
  * Audit application UI copy to ensure emergency contact forms explicitly state that listed individuals incur no liability and are not credit applicants.
  * Confirm bureau query logs to ensure no unauthorized inquiries were submitted.

---
*Note: This response is for internal product counsel guidance and does not constitute formal legal advice.*