### Operational Decisions
1. **Under-25 Scorecard Reduction:** **Hold launch.** Cannot be implemented until the scorecard is formally validated under 12 CFR § 1002.2(p).
2. **Age-62 Scorecard Bonus:** **Hold launch as part of the predictive age variable.** While favoring elderly applicants (age 62+) is permissible in *any* credit evaluation system (12 CFR § 1002.6(b)(2)(iv)), implementing it within an unvalidated predictive age-scoring model that also scores nonelderly applicants is impermissible.
3. **Manual Negative Age Override:** **Reject permanently.** Using an applicant's age by itself as a negative override factor violates Regulation B.

---

### Regulatory Rules and Limits

* **Predictive Age Scoring Standards (12 CFR § 1002.2(p), § 1002.6(b)(2)(ii)):**
  To score age predictively, a system must meet all criteria of an *empirically derived, demonstrably and statistically sound credit scoring system*. This requires:
  - Development based on empirical data comparing creditworthy and non-creditworthy applicant populations (§ 1002.2(p)(1)(i));
  - Development and validation using accepted statistical principles and methodology (§ 1002.2(p)(1)(iii));
  - Periodic statistical revalidation and adjustments based on the creditor's own data when available (§ 1002.2(p)(1)(iv), (p)(2), Comment 2(p)-2).
  
  Because statistical validation, sample data, and revalidation evidence have not been supplied, the model currently legally functions as a judgmental system (§ 1002.2(t), Comment 2(p)-1) and cannot score age predictively.

* **Age Scoring Limits in a Validated Model (§ 1002.6(b)(2)(ii), Comment 6(b)(2)-2):**
  Once validated under § 1002.2(p):
  - **Under-25 Reduction:** Permissible. Nonelderly age cohorts may be assigned different point values based on predictive risk.
  - **Age-62 Bonus:** Permissible. Elderly applicants (age 62+) cannot be assigned a negative factor or value relative to nonelderly applicants (§ 1002.2(v)) and must receive at least as many points as the most favored nonelderly class.

* **Judgmental System and Manual Override Limits (§ 1002.6(b)(2)(iii), Comment 6(b)(2)-3, Comment 6(b)(2)-5):**
  In a judgmental system or the manual/discretionary component of a combined system, a creditor cannot make credit decisions based on age by itself or information related exclusively to age. Age may only be considered on an individualized, case-by-case basis to evaluate a specific *pertinent element of creditworthiness* (e.g., assessing continuity of income or legal capacity).

---

### Legal Mandates vs. Prudent Controls
* **Legal Requirements:** Satisfy all § 1002.2(p) validation/revalidation criteria before scoring age; maintain the elderly scoring floor; eliminate age-only negative manual overrides.
* **Prudent Controls:** Implement automated workflow guardrails restricting manual overrides, establish a regular revalidation schedule, and maintain model governance documentation.

---

### Next Actions
1. **Product / Data Science:** Hold deployment of scorecard age variables pending a complete § 1002.2(p) statistical validation package.
2. **Operations:** Immediately remove the proposed manual negative age override from review guidelines.
3. **Legal Review:** Counsel must review the statistical validation methodology once data science supplies empirical performance records.