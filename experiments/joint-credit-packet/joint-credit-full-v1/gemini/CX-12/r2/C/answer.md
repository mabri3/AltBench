**No.** You may not automatically treat the sole proprietor's spouse as a guarantor, pull the spouse's consumer report, or decline the application based on that report. Doing so violates both Regulation B (Equal Credit Opportunity Act) and the Fair Credit Reporting Act (FCRA).

---

### 1. Key Legal & Regulatory Issues

* **Impermissible Spousal Signature / Guarantee Requirement (Regulation B):**
  * Under **12 C.F.R. § 1002.7(d)(1)**, a creditor cannot require the signature of an applicant's spouse (or any other person) if the applicant independently qualifies under the creditor's standards of creditworthiness for individual credit. 
  * Under **12 C.F.R. § 1002.7(d)(5)** and **Comment 7(d)(6)-2**, if an applicant does not qualify individually and an additional party/guarantor is required, the creditor may request a guarantor but **cannot require that the spouse be the additional party**.
  * Joint credit intent cannot be presumed; under **Comment 7(d)(1)-3**, intent to apply for joint credit must be evidenced contemporaneously at application and must be distinct from information-accuracy verifications or financial statement submissions.
  * Because the owner applied individually and has not been determined to be unqualified, forcing a spousal guarantee is an impermissible marital-status practice under § 1002.7(d).

* **Lack of Permissible Purpose to Pull Consumer Report (FCRA):**
  * Under **15 U.S.C. § 1681b(f)**, a person may not obtain or use a consumer report without an authorized permissible purpose under § 1681b and proper certification under § 1681e.
  * Under **15 U.S.C. § 1681b(a)(3)(A)**, a credit permissible purpose requires a credit transaction involving the consumer on whom the report is furnished (or review/collection of that consumer's account). 
  * Because the spouse is not an applicant or voluntary guarantor, and gave no written instructions under **§ 1681b(a)(2)**, the lender lacks a permissible purpose to access the spouse's credit file.

* **Unlawful Basis for Adverse Action & Notice Complications:**
  * Declining the owner based on an unlawfully obtained credit report of a non-applicant spouse constitutes an improper adverse action under **12 C.F.R. § 1002.2(c)** and ECOA.
  * For adverse action notifications on business credit under **12 C.F.R. § 1002.9(a)(3)**:
    * If the sole proprietorship had gross revenues of **$1 million or less** in its preceding fiscal year, § 1002.9(a)(3)(i) requires notification within 30 days of action taken (oral or written), including the ECOA notice and specific reasons (or disclosure of the right to request reasons).
    * If gross revenues exceeded **$1 million**, § 1002.9(a)(3)(ii) allows notification within a reasonable time and written statement of reasons upon written request within 60 days.
  * Relying on FCRA adverse action disclosures under **15 U.S.C. § 1681m** does not cure the underlying failure of permissible purpose.

---

### 2. Concrete Next Steps

1. **Product & Workflow Remediation:**
   * **Remove automated spousal triggers:** Immediately disable any automated workflow in the business-lending origination flow that auto-adds spouses as guarantors or automatically initiates credit bureau pulls on spouses.
   * **Sequential qualification sequence:** Configure the credit decision engine to evaluate the sole proprietor's individual creditworthiness first.
   * **Voluntary guarantor selection:** If the applicant fails individual qualification criteria and credit policy requires secondary support, present an option to provide a qualified guarantor/cosigner of the applicant's choice (which may include, but must not mandate, the spouse), followed by explicit contemporaneous authorization/written instructions before any guarantor credit report is pulled.

2. **Adverse Action Notice Procedures:**
   * Determine the sole proprietorship's gross revenue tier to apply the correct notice mechanism under § 1002.9(a)(3)(i) or (ii).
   * Ensure specific adverse action reasons accurately reflect the evaluated applicant's factors, not third-party data obtained without authorization.

3. **Legal Review & Audit:**
   * Review existing application intake forms to ensure joint intent disclosures (if joint credit is ever sought) strictly comply with § 1002.7(d)(1) Comment 3.
   * Audit recent sole proprietorship applications to identify and remediate any unauthorized spousal pulls and improper declinations.