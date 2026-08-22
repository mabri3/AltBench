**Present Product Decision:**
**Hold launch.** Product must not deploy the fraud fields (device OS, browser language, email-domain age, battery level) into the automated credit scorecard until compliant adverse-action reason-generation capability is built and verified.

---

### 1. Discrimination Analysis
* **Controlling Rule:** Under 12 C.F.R. § 1002.6(a), a creditor may consider any information obtained so long as it is not used to discriminate on a prohibited basis. Comment 6(a)-2 clarifies that Regulation B does not prohibit facially neutral practices unless they function as proxies for protected characteristics designed or applied with the intention of advantaging or disadvantaging individuals on a protected basis.
* **Application:** The fraud fields are facially neutral and not prohibited bases under § 1002.2(z). Because current evidence shows no intentional proxy design or disparate treatment under § 1002.4(a), demographic correlation alone does not create discrimination liability under the supplied Regulation B text.

---

### 2. Adverse Action Reason Requirements (§ 1002.9)
* **Controlling Rule:** 12 C.F.R. § 1002.9(b)(2) requires that adverse-action notices state specific principal reasons. Under Comment 9(b)(2)-4, reasons must relate only to factors actually scored, no principal factor may be excluded, and creditors must disclose the actual factor even if its credit relationship is non-obvious. Statements relying on vague internal standards or generalized profile descriptions are insufficient (§ 1002.9(b)(2)).
* **Application & Legal Blocker:** 
  * Translating device attributes into a generic label like "insufficient credit profile" violates § 1002.9(b)(2) and Comment 9(b)(2)-4.
  * Because the team has not tested or proven that the system can isolate the actual principal factors driving a denial (Comment 9(b)(2)-5), the scorecard cannot legally generate compliant notices. This is the definitive legal bar to launch.

---

### 3. Legal Requirements vs. Prudent Launch Controls
* **Mandatory Legal Requirements:** Implement and test factor-attribution logic capable of identifying and disclosing specific, truthful scored principal reasons under § 1002.9(b)(2).
* **Prudent Recommendations (Product Controls):** Complete empirical credit-risk validation, conduct data-quality reviews, and maintain ongoing monitoring for intentional proxy risks or data drift.

---

### Concrete Next Steps
1. **Product / Engineering:** Maintain segregation between fraud logs and production credit pipelines; pause model deployment.
2. **Data Science:** Implement an approved factor-selection method (e.g., benchmarking applicant factor scores against passing averages under Comment 9(b)(2)-5); complete prudent credit validation and data-quality reviews.
3. **Notices Team:** Map each scored feature to a specific, descriptive adverse-action reason disclosure instead of a generic profile phrase.
4. **Counsel Review:** Submit the tested adverse-action attribution methodology and reason-code mapping to counsel for review prior to launch.