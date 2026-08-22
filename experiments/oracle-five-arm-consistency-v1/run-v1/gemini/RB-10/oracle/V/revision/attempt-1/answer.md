### Product Decisions

1. **Under-25 Scorecard Reduction:** **Do not launch.** Impermissible because the scorecard currently lacks the empirical validation required by 12 CFR § 1002.2(p).
2. **Age-62 Scorecard Bonus:** **Permissible to launch.** Under 12 CFR § 1002.6(b)(2)(iv) and Comment 6(b)(2)-1, a creditor may favor an applicant age 62 or older in *any* credit evaluation system (scoring or judgmental), even prior to formal statistical validation.
3. **Manual Negative Age Override:** **Reject permanently.** Under 12 CFR § 1002.6(b)(2)(iii), using an applicant's age by itself as a negative factor in a judgmental review is strictly prohibited.

---

### Controlling Regulation B Standards

* **System Classification & Predictive Age Scoring (12 CFR § 1002.2(p), § 1002.2(t), § 1002.6(b)(2)(ii)):**
  To use age as a predictive variable (such as assigning fewer points to applicants under 25), the scorecard must meet the legal definition of an *empirically derived, demonstrably and statistically sound credit scoring system*. This requires:
  - Empirical data from sample groups or the population of creditworthy/non-creditworthy applicants from a reasonable preceding time frame (§ 1002.2(p)(1)(i)).
  - Development and validation using accepted statistical principles and methodology (§ 1002.2(p)(1)(iii)).
  - Periodic revalidation using appropriate statistical methodology and adjustment based on the creditor's own credit experience when available (§ 1002.2(p)(1)(iv), (p)(2); Comment 2(p)-2).
  
  Without this validation package, the scorecard legally functions as a *judgmental system* (§ 1002.2(t); Comment 2(p)-1) and cannot score non-elderly age.

* **Age Scoring in a Validated Model (§ 1002.2(o), § 1002.2(v), § 1002.6(b)(2)(ii)):**
  If the model is formally validated under § 1002.2(p):
  - Scoring age cohorts differently (including lower points for under-25) is permissible.
  - Elderly applicants (62+) must receive at least as many points as the most favored class of non-elderly applicants and cannot be assigned a negative factor or value. The proposed age-62 bonus complies with this rule.

* **Judgmental / Manual Review Limits (§ 1002.6(b)(2)(iii), Comment 6(b)(2)-3, Comment 6(b)(2)-5):**
  In manual review, age may never be used independently to deny credit or set less favorable terms. Age may be considered only on an individualized, case-by-case basis to evaluate a specific *pertinent element of creditworthiness* (e.g., verifying legal contracting capacity, relating retirement timing to loan maturity, or assessing collateral adequacy when credit term exceeds life expectancy).

---

### Legal Requirements vs. Prudent Controls

* **Mandatory Legal Requirements:**
  - Exclude the under-25 point reduction until full § 1002.2(p) statistical validation and revalidation protocols are documented.
  - Ensure elderly applicants (62+) receive equal or greater points than any non-elderly group in any automated scoring implementation.
  - Prohibit manual underwriters from using age as a standalone negative override.

* **Prudent Controls:**
  - Implement system-level workflow guardrails blocking underwriters from selecting age as an independent negative override reason.
  - Establish a model governance schedule for periodic performance reviews (e.g., delinquency tracking by score band, population stability analysis).

---

### Next Steps for Product & Counsel
1. **Model Governance & Validation:** Have model risk and legal review the scorecard's development dataset and statistical validation against § 1002.2(p)(1) before deploying non-elderly age variables.
2. **Underwriting Directives:** Formally instruct manual underwriting operations to reject the standalone negative age override.