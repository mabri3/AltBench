**Present Product Decision**
Product must **hold deployment** of the fraud fields (device OS, browser language, email-domain age, battery level) into the automated credit scorecard. While the fields do not present an immediate disparate treatment violation, deployment is legally blocked by the inability to generate compliant adverse-action disclosures under 12 C.F.R. § 1002.9(b)(2), and operationally premature pending credit-risk validation and data-quality reviews.

---

### 1. Discrimination Analysis (§§ 1002.4(a), 1002.6(a))
* **Controlling Authority:** Under 12 C.F.R. § 1002.6(a) and Comment 6(a)-2, a creditor may consider any obtained information so long as it is not used to discriminate on a prohibited basis. The supplied text specifies that the Act does not provide an "effects test." Facially neutral criteria are permissible unless designed or applied as proxies with the intention of advantaging or disadvantaging individuals based on a protected characteristic. Section 1002.4(a) forbids disparate treatment on a prohibited basis regardless of conscious intent.
* **Application:** The fraud fields are facially neutral, and current evidence shows no intentional proxy design or discriminatory application. Thus, demographic distribution disparities alone do not constitute a violation under the provided authority. However, ongoing governance is required to ensure these criteria are not applied in a manner that results in disparate treatment.

---

### 2. Adverse-Action Reason Requirements (§ 1002.9(b)(2))
* **Controlling Authority:** A statement of adverse action must be specific and indicate the actual principal reason(s) for the decision (12 C.F.R. § 1002.9(b)(2)). Under Comment 9(b)(2)-4, disclosed reasons must relate to factors actually scored, no principal factor may be excluded, and the creditor must disclose the actual reason (e.g., specific device attribute) even if its creditworthiness relationship is non-obvious. Vague terms or statements that an applicant failed an internal standard/score are legally insufficient.
* **Application:** Translating device factors into a catch-all phrase like "insufficient credit profile" violates § 1002.9(b)(2). Deploying a scorecard that cannot identify and disclose the actual principal driving factors violates Regulation B.

---

### 3. Prudent Launch Controls vs. Legal Requirements
* **Mandatory Legal Duty:** Build and test factor-attribution logic capable of disclosing the true principal scored factors under § 1002.9(b)(2).
* **Prudent Launch Controls (Recommendations):**
  * Complete empirical credit-risk validation to confirm predictive relevance before using fraud attributes for credit underwriting.
  * Conduct data-quality and data-pipeline segregation reviews between fraud and credit systems.
  * Establish post-launch monitoring to ensure neutral variables do not function as intentional proxies.

---

### Concrete Next Steps
1. **Engineering/Product:** Keep fraud telemetry segregated; do not ingest into production credit scoring until explainability and governance controls are verified.
2. **Data Science:** Complete credit-risk validation; develop and test factor-extraction methods (e.g., lowest scored factor methods per Comment 9(b)(2)-5) to isolate the actual principal denial reasons.
3. **Notices:** Build an accurate adverse-action reason mapping for each scored factor, eliminating generic "profile" labels.
4. **Counsel Review:** Submit factor-attribution logic, reason mappings, and validation results to counsel for review prior to launch.