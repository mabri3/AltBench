### Product Decisions

1. **Under-25 Point Reduction:** **Do not launch.** Impermissible until the scorecard is formally validated under 12 C.F.R. § 1002.2(p).
2. **Age-62 Bonus:** **Permissible to launch now.** Favoring applicants age 62 or older is permitted in any credit evaluation system (§ 1002.6(b)(2)(iv)).
3. **Manual Negative Age Override:** **Reject permanently.** Using age by itself as a negative factor in manual review violates § 1002.6(b)(2)(iii).

---

### Controlling Regulation B Authority & Limits

* **Automated Age Scoring Requires Full Validation (§ 1002.2(p), § 1002.6(b)(2)(ii); Comment 2(p)-1):**
  A creditor may only score age as a predictive variable if the system qualifies as an *empirically derived, demonstrably and statistically sound credit scoring system*. Because the lender lacks empirical development sample data, accepted statistical validation, periodic revalidation protocols, and lender-specific performance data (§ 1002.2(p)(1)(i)–(iv), (p)(2); Comment 2(p)-2), the model legally operates as a *judgmental system* (§ 1002.2(t)). Unvalidated systems cannot score age cohorts or reduce points for applicants under 25.
  - *If validated:* The lender may assign fewer points to applicants under 25, provided elderly applicants receive at least as many points as the most favored nonelderly class (Comment 6(b)(2)-2).

* **Favoring Elderly Applicants (§ 1002.2(o), § 1002.6(b)(2)(iv); Comment 6(b)(2)-1):**
  An applicant age 62 or older is "elderly." *Any* system of evaluating creditworthiness—whether an empirically derived scoring model or a judgmental system—may favor elderly applicants. The age-62 bonus does not require § 1002.2(p) statistical validation. If the model is later validated, the elderly cohort must receive points equal to or greater than the highest nonelderly cohort (§ 1002.2(v)).

* **Manual / Judgmental Review Restrictions (§ 1002.6(b)(2)(iii); Comment 6(b)(2)-3, Comment 2(p)-4):**
  In manual/judgmental evaluation, a creditor cannot make credit decisions or set terms based directly on age or information related exclusively to age. Age may only be considered on an individualized, case-by-case basis to determine a *pertinent element of creditworthiness* (e.g., assessing the continuity of retirement income). Using age by itself as a negative override is impermissible and creates severe disparate treatment risk.

---

### Regulatory Requirements vs. Prudent Product Controls

* **Mandatory Legal Rules:**
  - Remove age predictive scoring (the under-25 reduction) until the scorecard meets all four criteria of § 1002.2(p)(1) and is validated on the lender's own data (§ 1002.2(p)(2)).
  - Ensure elderly applicants (62+) are never assigned a negative factor or value relative to nonelderly classes (§ 1002.2(v)).
  - Prohibit manual negative overrides based on age alone.

* **Prudent Product Controls:**
  - Establish a scheduled portfolio monitoring framework (e.g., delinquency by score band, population stability) for periodic revalidation (Comment 2(p)-2).
  - Hardcode underwriting system rules to block manual reviewers from entering age-based negative overrides.

---

### Concrete Next Steps

1. **Model Governance:** Have model risk and legal counsel review whether off-record statistical development and validation data exist to satisfy § 1002.2(p).
2. **Product Configuration:** Block the under-25 reduction in production; approve and enable the age-62 bonus points.
3. **Underwriting Operations:** Update manual review procedures and system controls to eliminate standalone negative age overrides.