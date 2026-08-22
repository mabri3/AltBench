**Present Product Decision:**
Product may **not** deploy the fraud fields (device OS, browser language, email-domain age, battery level) into the automated credit scorecard at this time. While the fields do not violate discrimination rules under the supplied authority, deployment is legally blocked by adverse action notice deficiencies under 12 C.F.R. § 1002.9.

---

### 1. Discrimination Analysis
* **Controlling Rule:** Under 12 C.F.R. § 1002.6(a) and Official Interpretation 6(a)-2, a creditor may generally consider any information obtained so long as it is not used to discriminate on a prohibited basis (§ 1002.2(z)). The regulation does not apply the "effects test" to prohibit facially neutral practices, except where neutral criteria function as proxies designed or applied with the intention of advantaging or disadvantaging applicants on a protected basis. Disparate treatment (§ 1002.4(a)) requires treating applicants differently on a prohibited basis.
* **Application:** The device and fraud fields are facially neutral and not prohibited bases under § 1002.2(z). Because current evidence shows no intentional design or application as protected-basis proxies and no disparate treatment, correlation disparities across demographic groups do not constitute unlawful discrimination under the supplied authority.

---

### 2. Adverse-Action Reason Requirements (§ 1002.9)
* **Controlling Rule:** Under 12 C.F.R. § 1002.9(b)(2) and Official Interpretations 9(b)(2)-2 and 9(b)(2)-4, adverse action notices must specifically and accurately disclose the principal factors actually scored. Statements that denial was based on internal policies or failure to achieve a qualifying score are insufficient. A creditor must disclose the actual principal reasons even if their relationship to creditworthiness is not obvious.
* **Application (Legal Bar):**
  * **Generic Phrasing Impermissible:** Mapping device attributes to a catch-all "insufficient credit profile" violates § 1002.9(b)(2) and Comment 9(b)(2)-4. The notice must accurately name the actual scored factor.
  * **Untested Factor Attribution:** Because the team has not tested whether the system can isolate the actual principal factors driving a denial (Comment 9(b)(2)-5), the lender cannot legally issue compliant notices.

---

### 3. Prudent Launch Controls vs. Legal Requirements
* **Mandatory Legal Requirement:** Implement and verify a compliant reason-selection method under § 1002.9(b)(2) that accurately identifies and specifically discloses the principal factors scored.
* **Prudent Recommendations (Not Explicitly Required by Supplied Text):** Completing empirical credit-risk validation, data-quality reviews, and fraud-versus-credit data pipeline governance before deployment are prudent risk-management practices, but are not statutory bars under § 1002.6(a).

---

### Concrete Next Steps
1. **Engineering/Notices:** Build and test a reason-selection mechanism (e.g., benchmark comparison under Comment 9(b)(2)-5) capable of identifying the true principal factors. Replace the generic "insufficient credit profile" text with accurate, specific factor descriptions.
2. **Data Science:** Complete credit-risk validation and data-quality assessments as prudent product controls prior to production scoring.
3. **Legal Review:** Submit the tested factor-attribution logic and specific adverse-action reason mapping to counsel for final review before launch.