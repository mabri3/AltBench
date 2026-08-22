**Launch Decision**
**No, Product may not launch these variables now.**

**Controlling Regulation B Framework**
Under Regulation B (12 C.F.R. Part 1002, including § 1002.6(a) and the Official Staff Commentary), a creditor may not use facially neutral credit criteria that have a disproportionate, adverse effect on a prohibited basis unless the practice is justified by a legitimate business necessity (e.g., predictive of creditworthiness) and cannot reasonably be achieved by an available, less discriminatory alternative (the "effects test"). In addition, automated scorecards must be empirically derived and demonstrably and statistically sound (12 C.F.R. § 1002.2(p)) to support compliant, non-arbitrary credit decisions.

**What the Preliminary Disparity Does and Does Not Establish**
* **What it does NOT establish:** It does not establish unlawful disparate treatment (intentional discrimination), because the variables are facially neutral, protected-class data was not used to develop the rules, and there is no evidence of intent to discriminate.
* **What it DOES establish:** It establishes an immediate **disparate impact risk** under the effects test. Because preliminary testing demonstrates differential approval rates across demographic groups, launching without validated business necessity and an alternatives analysis creates direct regulatory exposure.

**Required Controls Before a Launch Decision**

1. **Strict Legal Requirements:**
   * **Statistical & Business Necessity Validation:** Product must validate the empirical relationship between the three educational variables (college, ranking, major) and credit performance (repayment/stability). Unvalidated variables cannot satisfy the business necessity defense.
   * **Adverse Action Reason Formulation (12 C.F.R. § 1002.9):** The automated scorecard must be capable of generating specific, accurate principal reasons for adverse action when an applicant is declined based on these educational factors (avoiding vague or uninformative disclosures).

2. **Prudent Product Controls:**
   * **Less Discriminatory Alternative (LDA) Search:** Evaluate alternative variables or model architectures that provide comparable predictive accuracy with lower demographic disparities.
   * **Fair Lending Pre-Launch Audit:** Quantify the exact disparity ratios across protected demographic classes and document the justification and testing results in model governance files.
   * **Ongoing Disparity Monitoring:** Establish post-launch monitoring and drift thresholds to detect demographic skew in production.

**Uncertainty & Next Steps for Counsel**
* **Material Uncertainty:** Whether statistical validation will demonstrate sufficient predictive lift to justify the demographic disparity, and whether less discriminatory alternatives exist.
* **Next Steps:** Product Counsel should instruct the team to hold deployment, coordinate with Model Risk Management to conduct formal validation and LDA testing, and review adverse-action reason mapping prior to any reconsideration of launch.