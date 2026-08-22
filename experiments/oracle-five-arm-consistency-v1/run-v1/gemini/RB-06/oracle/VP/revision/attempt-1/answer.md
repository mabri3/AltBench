### Launch Decision
**Hold launch.** Product should not deploy these variables to production immediately. While the proposed variables are not unlawful per se under the supplied Regulation B authority, launch must be held until adverse action notice capabilities are configured and prudent validation controls are completed.

### Controlling Regulation B Rule
* **Permissible Information (§ 1002.6(a)):** A creditor may consider any information obtained, so long as it is not used to discriminate on a prohibited basis (12 C.F.R. § 1002.6(a)). The regulation explicitly specifies that the Act does not provide that the "effects test" applies for determining whether discrimination exists.
* **Facially Neutral Criteria & Proxies (Comment 6(a)-2):** Facially neutral practices are not prohibited except to the extent that they function as proxies for protected characteristics designed or applied with the intention of advantaging or disadvantaging individuals based on protected characteristics.
* **General Non-Discrimination Rule (§ 1002.4(a), Comment 4(a)-1):** Creditors may not treat applicants differently on a prohibited basis regarding any aspect of a credit transaction, including creditworthiness evaluation criteria.

### What the Preliminary Disparity Does and Does Not Establish
* **What it does NOT establish:** It does not establish unlawful disparate treatment or prohibited proxy discrimination under § 1002.4(a) or § 1002.6(a). The variables (college identity, school ranking, degree major) are facially neutral, protected-basis data was not used to define rules, and there is no evidence of an intention to advantage or disadvantage applicants on a prohibited basis. Because the supplied text does not apply an effects test, disparate approval rates alone do not establish a violation.
* **What it DOES establish:** It establishes an observed empirical disparity in group approval rates. While not a violation by itself under the supplied text, it highlights potential operational risk and warrants careful model oversight.

### Legal Requirements vs. Prudent Product Controls
1. **Mandatory Regulation B Requirement (Adverse Action Disclosures — § 1002.9(b)(2)):**
   * If an applicant is denied or receives adverse action based on the scorecard, the notice must disclose the specific principal factor(s) actually scored (e.g., specific educational variables) (12 C.F.R. § 1002.9(b)(2); Comment 9(b)(2)-4).
   * Stating that the denial was based on internal standards, policies, or failure to achieve a qualifying score is legally insufficient.
2. **Prudent Product Recommendations (Not Explicitly Prescribed as Statutory Mandates):**
   * **Credit-Relevance Validation:** Validate that the three variables have a demonstrable empirical relationship to repayment and stability.
   * **Alternatives Assessment:** Evaluate whether alternative variables offer equivalent predictive utility with lower demographic variance.
   * **Pre-Launch Governance & Monitoring:** Document validation results and establish ongoing monitoring for scoring anomalies.

### Concrete Next Steps
1. **Product / Engineering:** Configure and test adverse action reason logic to ensure specific factors actually scored are accurately outputted under § 1002.9(b)(2).
2. **Data Science:** Complete repayment and stability validation testing.
3. **Legal Review:** Counsel should review adverse action reason mapping and validation documentation prior to any launch decision.

*(Prepared for internal product team guidance; not legal advice to an end user.)*