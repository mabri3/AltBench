**Present Product Decision:**
Product may **not** deploy the fraud fields (device OS, browser language, email-domain age, battery level) into the automated credit scorecard at this time. While considering neutral data is permissible and demographic disparities alone do not create liability under the supplied text, launch is legally blocked by the failure to meet Regulation B adverse-action notice requirements (§ 1002.9).

---

### 1. Discrimination Analysis (§§ 1002.4(a), 1002.6(a))
* **General Rule on Information Use:** Under 12 C.F.R. § 1002.6(a), a creditor generally may consider any obtained information—including variables collected for fraud prevention—so long as it is not used to discriminate on a prohibited basis.
* **No Effects Test / Proxy Standard:** Under the supplied text of § 1002.6(a) and Comment 6(a)-2, the Act does not provide an "effects test" for facially neutral practices. Facially neutral criteria are prohibited only to the extent they function as proxies for protected characteristics designed or applied with the intention of advantaging or disadvantaging individuals based on protected bases.
* **Application:** The fields are not prohibited bases, and facts establish no intentional proxy design or application. Demographic correlation alone is not a violation under § 1002.6(a). However, § 1002.4(a) bars disparate treatment regardless of conscious intent; absent credit-risk validation, the lender lacks substantiated nondiscriminatory justification if disparate treatment or pretext is alleged.

---

### 2. Adverse-Action Reason Requirements (§ 1002.9(b)(2)) [Legal Mandate]
* **Specific Factor Disclosure:** Under 12 C.F.R. § 1002.9(b)(2) and Comments 9(b)(2)-2 and 9(b)(2)-4, adverse action notices must state the specific principal reasons actually scored or considered (e.g., disclosing the actual factor like "browser language" or "battery level"). Vague phrases or statements that an applicant failed internal standards/scores are legally insufficient.
* **Deficiencies:**
  1. The proposed translation of device factors into "insufficient credit profile" violates § 1002.9(b)(2).
  2. Because the scoring system has not been tested to identify the actual principal denial factors, the lender cannot generate compliant notices.

---

### 3. Prudent Launch Controls vs. Legal Requirements
* **Statutory Legal Prerequisite:** Implement and verify a method (e.g., Comment 9(b)(2)-5) to extract and disclose the actual, specific principal factors scored under § 1002.9.
* **Prudent Controls (Recommendations):**
  * Complete credit-risk validation and data-quality reviews to ensure predictive reliability and support legitimate nondiscriminatory business reasons under § 1002.4(a).
  * Audit feature distributions and assess alternative variables to minimize demographic friction.
  * Implement ongoing disparity monitoring and pipeline change controls.

---

### Concrete Next Steps
1. **Product & Engineering:** Halt deployment. Configure the scoring engine to isolate and output specific scored principal factors.
2. **Notices:** Eliminate "insufficient credit profile" as a catch-all; draft and test granular reason-code mappings reflecting actual scored inputs.
3. **Data Science:** Complete credit-risk validation and data-quality reviews before launch.
4. **Legal Review:** Present factor-attribution logic, reason-code mappings, and validation documentation to counsel for sign-off.