### Product Decisions

1. **Under-25 Scorecard Reduction:** **Hold launch.** Impermissible until the scorecard is formally validated under 12 CFR § 1002.2(p).
2. **Age-62 Scorecard Bonus:** **Permissible to launch.** Under 12 CFR § 1002.6(b)(2)(iv), favoring elderly applicants (age 62+) is allowed in *any* credit evaluation system.
3. **Manual Negative Age Override:** **Reject permanently.** Prohibited under 12 CFR § 1002.6(b)(2)(iii).

---

### Controlling Rules, Required Proof, and Limits

* **Automated Age Scoring Standards (12 CFR § 1002.2(p), § 1002.6(b)(2)(ii)):**
  To use age as a predictive variable (such as assigning fewer points to applicants under 25), the scorecard must qualify as an *empirically derived, demonstrably and statistically sound credit scoring system*.
  - **Required Proof:** The system must be developed from an empirical sample of creditworthy and non-creditworthy applicants using accepted statistical principles, periodically revalidated, and validated based on the lender's own credit experience when sufficient data becomes available (§ 1002.2(p)(1)–(2); Comment 2(p)-2, 3).
  - **Status:** Because empirical development and validation evidence are absent, the scorecard legally operates as a *judgmental system* (§ 1002.2(t)), which cannot score age predictively. 
  - **Post-Validation Limits:** Once validated, scoring age cohorts (including fewer points for under-25) is permissible, provided applicants age 62+ receive at least the same number of points as the most favored non-elderly class (§ 1002.2(o), (v); Comment 6(b)(2)-2).

* **Elderly Favorability (12 CFR § 1002.6(b)(2)(iv); Comment 2(p)-1, 6(b)(2)-1):**
  A creditor may favor applicants age 62 or older in any credit evaluation system (scoring or judgmental). The age-62 bonus does not require § 1002.2(p) statistical validation.

* **Manual Review Limits (12 CFR § 1002.6(b)(2)(iii); Comment 6(b)(2)-3):**
  In a judgmental system or manual review, a creditor may not base credit decisions on age or information related exclusively to age, nor use age by itself as a negative override. Age may only be considered on an individualized, case-by-case basis to assess a *pertinent element of creditworthiness* (e.g., length of time to retirement relative to loan maturity, collateral adequacy relative to life expectancy, or context for length of employment).

---

### Legal Mandates vs. Prudent Controls

* **Mandatory Legal Requirements:**
  - Exclude under-25 score reductions from the automated model until § 1002.2(p) validation is fully documented.
  - Prohibit manual reviewers from using age as an independent negative factor.
  - Maintain the elderly scoring floor in any validated model.

* **Prudent Product Controls:**
  - Implement system guardrails in manual review workflows to prevent discretionary age-based denials.
  - Establish a calendar and statistical monitoring framework for ongoing portfolio revalidation.

---

### Concrete Next Steps

1. **Product & Data Science:** Complete and document the empirical sampling, statistical validation, and revalidation protocol under § 1002.2(p) before enabling the under-25 reduction.
2. **Operations & Compliance:** Update manual review procedures and training to eliminate standalone negative age overrides.
3. **Legal Review:** Review the statistical validation package once assembled to clear the scorecard for predictive age scoring.