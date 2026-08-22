### Short Answer
**No.** You may not automatically treat the sole proprietor's spouse as a guarantor, pull the spouse's consumer report without authorization, or decline the application based on that report. Doing so violates both the Equal Credit Opportunity Act (ECOA) / Regulation B and the Fair Credit Reporting Act (FCRA).

---

### Legal & Regulatory Analysis

#### 1. ECOA & Regulation B: Signature of Spouse & Marital Status Discrimination
* **Individual Credit Rule:** Under CFPB Regulation B § 1002.7(d)(1), a creditor cannot require the signature of an applicant's spouse (or any other person) on any credit instrument if the applicant qualifies individually under the creditor's standards of creditworthiness for the requested terms.
* **Prohibition on Requiring a Spouse as Guarantor:** Under § 1002.7(d)(5) and Official Interpretation 7(d)(6)-2, even if an applicant fails individual underwriting standards and an additional party (guarantor/cosigner) is required, the creditor may permit the spouse to serve but **cannot mandate** that the spouse be the guarantor.
* **Sole Proprietorship Context:** While sole proprietorship liabilities pass through to the individual owner, treating the non-applicant spouse as an automatic guarantor when the owner requested individual credit constitutes unlawful discrimination based on marital status (§ 1002.2(z), § 1002.7(a)).
* **Exceptions Are Narrow:** Limited exceptions exist under § 1002.7(d)(2)–(4) (e.g., community property state management/control rules, or creating an enforceable security interest in jointly owned collateral), but these permit spousal signatures only on specific property/security instruments necessary to reach the collateral—not blanket personal liability or automatic spousal guarantees.

#### 2. FCRA: Lack of Permissible Purpose
* **No Permissible Purpose:** Under FCRA § 604(a)(3)(A) (15 U.S.C. § 1681b(a)(3)(A)) and § 604(f) (15 U.S.C. § 1681b(f)), a user may only obtain and use a consumer report if there is a certified permissible purpose in connection with a credit transaction involving that consumer.
* **Non-Applicant Spouse:** Because the spouse did not apply for credit, did not volunteer to guarantee, did not provide written instructions (§ 1681b(a)(2)), and cannot lawfully be required to guarantee, the creditor lacks a permissible purpose to pull the spouse's consumer report.

#### 3. Adverse Action & Notice Risks
* **Unlawful Basis for Denial:** Declining the sole proprietor based on the spouse's impermissibly obtained report creates dual exposure under Regulation B (adverse action on a prohibited basis) and FCRA.
* **Adverse Action Disclosures:** If adverse action is taken on business credit, the creditor must comply with notice and specific reason requirements under 12 CFR § 1002.9(a)(3) and FCRA § 615(a) (15 U.S.C. § 1681m(a)). Relying on an impermissible spousal pull invalidates the adverse action basis.

---

### Authority vs. Inferences & Assumptions
* **Confirmed Authority:** 
  * 12 CFR § 1002.7(d)(1), (d)(5), (d)(6) (Spousal signature prohibitions).
  * 15 U.S.C. § 1681b(a)(2), (a)(3)(A), (f) (Permissible purpose limitations).
  * 12 CFR § 1002.9 and 15 U.S.C. § 1681m (Adverse action requirements).
* **Assumptions:** 
  * We assume standard individual unsecured/secured credit where individual qualification has not been evaluated and no specific state joint property lien exception has been established.

---

### Concrete Next Steps

1. **Product & Engineering:**
   * **Disable Automated Spousal Pulls:** Remove any logic in the onboarding flow that automatically requests or pulls consumer reports on spouses for sole proprietorship business loans.
   * **Individual Assessment First:** Route individual sole proprietor applications through individual creditworthiness underwriting before requesting additional guarantors.
   * **Guarantor Flow Redesign:** If the owner does not qualify independently, present an option to provide an additional guarantor of the applicant's choice, obtaining affirmative application, disclosures, and consent/written instructions from that third party prior to pulling credit.

2. **Notices & Operations:**
   * Review adverse action workflow for small business applicants under § 1002.9(a)(3) to ensure reasons reflect the applicant's own creditworthiness/business financials, not an unauthorized third party's credit file.

3. **Legal Review:**
   * Audit existing sole proprietor pipelines to identify whether any unauthorized spousal credit pulls or improper adverse action notices have occurred, and evaluate potential remediation.

*(Note: This analysis is provided for internal product and legal team alignment and does not constitute formal legal advice to an end user.)*