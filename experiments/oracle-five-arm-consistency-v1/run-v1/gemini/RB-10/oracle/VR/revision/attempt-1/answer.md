### Product Decisions

1. **Under-25 Scorecard Reduction:** **Do not launch.** Impermissible until the scorecard is formally validated under 12 CFR § 1002.2(p).
2. **Age-62 Scorecard Bonus:** **Permissible to launch.** Under 12 CFR § 1002.6(b)(2)(iv), *any* credit evaluation system may favor applicants age 62 or older.
3. **Manual Negative Age Override:** **Reject permanently.** Using an applicant's age by itself as a negative override factor in manual review violates 12 CFR § 1002.6(b)(1) and § 1002.6(b)(2)(iii).

---

### Controlling Regulation B Rules & Proof Requirements

* **Credit Scoring System Standards (12 CFR § 1002.2(p), § 1002.6(b)(2)(ii)):**
  To use age directly as a predictive scoring variable, a system must qualify as an *empirically derived, demonstrably and statistically sound credit scoring system*. This legally requires:
  - Empirical data from sample groups or populations of creditworthy and non-creditworthy applicants (§ 1002.2(p)(1)(i));
  - Development and validation using accepted statistical principles and methodology (§ 1002.2(p)(1)(iii)); and
  - Periodic revalidation and adjustment, including validation on the creditor's own data when available (§ 1002.2(p)(1)(iv), (p)(2); Comment 2(p)-2, -3).
  
  Because the lender lacks development sampling, statistical validation, and revalidation evidence, the model legally constitutes a *judgmental system* (§ 1002.2(t)). An unvalidated system cannot score age or assign fewer points to applicants under 25.

* **Favoring Elderly Applicants (12 CFR § 1002.2(o), § 1002.6(b)(2)(iv); Comments 2(p)-1, 6(b)(2)-1):**
  Any evaluation system (scoring or judgmental) may favor an applicant who is age 62 or older (elderly). The age-62 bonus is lawful immediately without waiting for statistical validation. If the scorecard is later validated under § 1002.2(p), elderly applicants must receive points equal to or greater than the most favored non-elderly age class (§ 1002.2(v), Comment 6(b)(2)-2).

* **Judgmental & Manual Review Limits (12 CFR § 1002.6(b)(2)(iii); Comment 6(b)(2)-3):**
  In a judgmental system, a creditor may not decide creditworthiness or terms based on age or information related exclusively to age. Age may only be considered in an individualized, case-by-case manner to evaluate a *pertinent element of creditworthiness* (§ 1002.2(y)), such as assessing occupation and length of time to retirement or evaluating collateral adequacy relative to life expectancy.

---

### Legal Requirements vs. Prudent Product Controls

* **Mandatory Legal Requirements:**
  - Strip the under-25 score reduction from the automated model until formal statistical validation under § 1002.2(p) is complete.
  - Ensure elderly applicants (62+) receive equal or greater points than any non-elderly group in any validated model.
  - Prohibit manual underwriters from applying negative overrides based solely on age.

* **Prudent Product Controls:**
  - Implement hard system guardrails in underwriting software to prevent age-only adverse manual decisions.
  - Establish an ongoing model-governance schedule for periodic revalidation (Regulation B mandates periodic revalidation but does not prescribe a fixed calendar frequency).

---

### Concrete Next Steps
1. **Model Governance:** Coordinate with model risk teams to evaluate whether development data and statistical validation meeting § 1002.2(p) exist before enabling predictive age scoring.
2. **Manual Underwriting:** Formally reject the manual negative override proposal and update review guidelines to limit age consideration to individualized pertinent elements of creditworthiness.