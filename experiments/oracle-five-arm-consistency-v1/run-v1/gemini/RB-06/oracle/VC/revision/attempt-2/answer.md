**Launch Decision**
**No, Product should not launch these variables now.** Deployment should remain on hold pending operational adverse action reason mapping and legal/governance sign-off.

**Current Regulation B Framework**
* **General Non-Discrimination Rule (§ 1002.4(a)):** A creditor shall not discriminate against an applicant on a prohibited basis regarding any aspect of a credit transaction. Disparate treatment is unlawful whether or not it results from conscious intent.
* **Evaluation of Applications (§ 1002.6(a)):** A creditor may consider any information obtained, provided it is not used to discriminate on a prohibited basis. Under current § 1002.6(a), the "effects test" does not apply to determine discrimination. Facially neutral criteria are permissible unless they function as proxies for protected characteristics designed or applied with the intention of advantaging or disadvantaging individuals based on protected characteristics (Comment 6(a)-2).

**What the Preliminary Disparity Does and Does Not Establish**
* **What it does NOT establish:** It does not establish a regulatory violation. Because the effects test does not apply under § 1002.6(a), demographic disparity alone does not create liability. Furthermore, because the variables are facially neutral, protected-basis data was not used, and there is no evidence of intent to advantage or disadvantage applicants on a prohibited basis, the disparity does not establish unlawful disparate treatment or intentional proxy discrimination.
* **What it DOES establish:** It establishes an empirical difference across groups that serves as a risk indicator, warranting governance review to ensure the variables are bona fide credit criteria and not covert or intentional proxies in design or application.

**Required Controls Before Launch**

1. **Strict Legal Requirements (Regulation B):**
   * **Adverse Action Reason Traceability (12 C.F.R. § 1002.9(b)(2)):** If an applicant is denied based on the scorecard, the adverse action notice must disclose the specific, actual principal factors scored (e.g., degree major, school ranking, college identity) pursuant to Comment 9(b)(2)-4. Generic statements that an applicant failed an internal score or policy threshold are legally insufficient.
   * **Proxy and Non-Discrimination Confirmation:** Legal review must verify and document that the variables and decision rules were not designed or applied to function as intentional proxies for prohibited bases (§ 1002.6(a), Comment 6(a)-2).

2. **Prudent Product Controls (Recommended Risk Management, Not Mandated by Supplied Authority):**
   * **Empirical Validation:** Statistically validate the relationship between the educational factors and credit repayment or stability.
   * **Alternative Variable Review:** Assess whether alternative criteria provide comparable predictive value with lower demographic variance.
   * **Ongoing Monitoring:** Establish baseline tracking to monitor demographic outcomes and score distributions in production.

**Concrete Next Steps for Counsel and Product**
1. **Maintain Launch Hold:** Keep the educational variables out of production.
2. **Implement Reason-Code Mapping:** Build and test adverse action logic under § 1002.9(b)(2) to ensure specific factor disclosures are operational.
3. **Document Governance Review:** Complete model documentation confirming legitimate non-discriminatory purpose and absence of proxy intent.