### Legal Analysis & Product Guidance

**1. Regulation B (ECOA) Duties**
* **Adverse Action:** Under Regulation B (12 C.F.R. § 1002.2(c)), reducing an existing credit line is an adverse action unless the consumer is delinquent/in default or the reduction applies across substantially all accounts of a class. Because this consumer is current and the change was individualized, the credit limit reduction constitutes an adverse action.
* **Notice Requirement:** The issuer must provide a written adverse action notice within 30 days of taking action (§ 1002.9(a)(1)(ii)).
* **Content:** Statement of action taken; ECOA anti-discrimination notice; CFPB/appropriate regulator contact information; and either the principal reasons for the reduction or notice of the right to request them within 60 days.

**2. FCRA Section 615(a) Duties**
* **Adverse Action:** Because the credit line decrease was based in whole or in part on a consumer report and credit score, FCRA § 615(a) (15 U.S.C. § 1681m(a)) notice obligations apply.
* **Content:** Notice of the adverse action; name, address, and toll-free telephone number of the consumer reporting agency (CRA); statement that the CRA did not make the decision and cannot explain it; notice of the consumer’s right to obtain a free credit report within 60 days and dispute report accuracy; and mandatory credit score disclosures (the score used, date, score range, scoring model/source, and key factors adversely affecting the score).

**3. Regulation V Account-Review Pricing Rule**
* **Does Not Apply:** The Regulation V account-review risk-based pricing rule (12 C.F.R. § 1022.72(e)) triggers when an issuer increases an APR based on a consumer report review. Here, the APR was not changed. Moreover, under 12 C.F.R. § 1022.74(a), an adverse action notice under FCRA § 615(a) completely exempts the transaction from risk-based pricing notice requirements.

**4. Notice Combination**
* **Permissible:** The Regulation B adverse action notice and FCRA § 615(a) notice (including credit score disclosures) may be combined into a single integrated notice (e.g., following CFPB Regulation B Appendix C model forms).

**5. Recommended Next Steps for Product Team**
* **Issue Combined Notice Immediately:** Configure the communication pipeline to generate and send an integrated Reg B/FCRA adverse action notice within 30 days of yesterday's decision.
* **Populate Required Data Fields:** Ensure dynamic fields include the specific reasons for reduction, CRA contact info, the credit score (580), score scale, scoring entity/model, and the top adverse factors supplied by the bureau.
* **Audit & Logging:** Log notice generation, delivery method (mail or E-SIGN-compliant electronic delivery), and timestamp in the core system of record for regulatory audit readiness.
* **Counsel Review:** Submit the draft combined notice template and reason-mapping logic to product compliance/counsel for final sign-off prior to dispatch.

*Assumption: Action was taken pursuant to an automated threshold without prior notice. (Note: This guidance serves as an internal product analysis and does not constitute formal legal advice).*