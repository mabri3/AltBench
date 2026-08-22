**Direct Conclusion**
No. Applicant A entering Applicant B's data and providing the sole e-signature does not constitute sufficient evidence of Applicant B's intent to apply for joint credit. Furthermore, Applicant B subsequently authenticating to upload income documents does not cure this deficiency.

---

### **1. Material Legal & Regulatory Issues**

* **Regulation B Joint-Credit Intent Rules (12 C.F.R. § 1002.7(d)(1) & Comment 7(d)(1)-3):**
  * **Contemporaneous Intent Required:** Under Comment 7(d)(1)-3, a person's intent to be a joint applicant must be evidenced at the time of application. One applicant cannot unilaterally assert or establish another person's joint intent.
  * **Distinct Mechanism Required:** The method used to establish joint intent must be distinct from the means used to affirm information accuracy or upload documentation. Deeming submitted financial information, joint assets, or document uploads as an application for joint credit is expressly prohibited (§ 1002.7(d)(1), Comment 7(d)(1)-3). B’s document upload confirms data/records, not an agreement to be contractually liable.
  * **Prohibition on Requiring Additional Parties (§ 1002.7(d)(1), (5)):** If Applicant A qualifies individually under the creditor's standards of creditworthiness, the creditor cannot require a joint applicant or co-signer. If A does not qualify individually, the creditor may permit an additional party, but cannot mandate who that party must be.

* **FCRA Permissible Purpose Risks (15 U.S.C. §§ 1681b(a)(3)(A), 1681b(f)):**
  * Obtaining a consumer report requires a permissible purpose under 15 U.S.C. § 1681b. For credit underwriting under § 1681b(a)(3)(A), the credit transaction must involve the consumer.
  * If Applicant B has not submitted an application or manifested joint intent, pulling B's credit report based solely on A's submission creates substantial regulatory risk under 15 U.S.C. § 1681b(f) (prohibiting obtaining or using consumer reports without a certified permissible purpose).

* **Adverse Action & Notice Obligations (12 C.F.R. § 1002.9; 15 U.S.C. § 1681m):**
  * If credit is evaluated or denied based on an individual or joint submission, adverse action notifications containing specific reasons (and FCRA credit score disclosures, if a consumer report/score was used) must be provided in accordance with Regulation B § 1002.9 and FCRA § 1681m.

---

### **2. Concrete Action Items & Next Steps**

* **Safe Interim Action (Current Application):**
  * **Do Not Treat as Joint:** Do not proceed with underwriting Applicant B as a joint borrower or pull B's consumer report based on the current record.
  * **Evaluate Applicant A Individually:** Underwrite Applicant A on an individual basis. If A qualifies alone, offer individual credit. If A does not qualify alone, issue appropriate notice under § 1002.9 (and § 1681m if credit reports were used) or inform A of options to provide a qualified co-applicant/guarantor.
  * **Alternative Curing Step:** If the parties still desire a joint loan, require Applicant B to independently authenticate and complete an explicit, contemporaneous affirmation of joint application intent before proceeding with joint underwriting.

* **Product Flow & Engineering Fixes:**
  * **Independent Co-Applicant Onboarding:** Update the digital intake flow so that whenever a co-applicant is listed, the application cannot be finalized until Applicant B logs in via their own authenticated session.
  * **Dedicated Joint Intent Capture:** Implement an explicit, standalone joint-credit affirmation (e.g., a specific checkbox/acknowledgment stating "We intend to apply for joint credit") that each applicant must separately complete at the time of application, completely separated from income verification, document upload, or accuracy certifications.
  * **Credit Pull Guardrails:** Restrict API calls that trigger consumer report pulls for secondary applicants until the system confirms a verified joint-intent record for that specific consumer.

* **Legal & Compliance Review:**
  * Audit adverse action and risk-based pricing notice generation logic to ensure separate, accurate notices and score disclosures are dispatched under Regulation B (§ 1002.9) and FCRA (§ 1681m).
  * Retain audit trails and timestamped electronic records of each applicant's individual affirmative joint-intent consent.