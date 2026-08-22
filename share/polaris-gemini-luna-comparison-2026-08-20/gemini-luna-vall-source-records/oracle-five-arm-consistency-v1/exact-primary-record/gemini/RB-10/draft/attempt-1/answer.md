### Product Decisions

1. **Under-25 Scorecard Reduction:** **Do not launch.** Impermissible until the scorecard is formally validated.
2. **Age-62 Scorecard Bonus:** **Do not launch.** Impermissible in the automated model until validation is established.
3. **Manual Age Negative Override:** **Reject permanently.** Unlawful under Regulation B.

---

### Controlling Regulation B Rules

* **Credit Scoring System Standards (12 CFR § 1002.2(p), § 1002.6(b)(2)(ii)):**
  To use age as a predictive scoring variable, the scorecard must meet the strict legal definition of an *empirically derived, demonstrably and statistically sound credit scoring system*. This requires:
  - Development from an empirical sample of creditworthy and non-creditworthy applicants using accepted statistical methodology.
  - Regular periodic revalidation and adjustment.
  - Validation backed by empirical performance data.
  
  Because the team lacks development sampling, statistical validation, and revalidation evidence, the model legally functions as a *judgmental system*. Unvalidated systems cannot score age.

* **Age Scoring Rules in Validated Systems (§ 1002.6(b)(2)(ii), § 1002.2(o)):**
  If and when the scorecard is fully validated under § 1002.2(p):
  - **Under-25 Reduction:** Permissible. A validated model may score age cohorts differently (including lower points for under-25).
  - **Age-62 Bonus:** Permissible and compliant. Elderly applicants (age 62+) cannot be assigned a negative factor or value relative to non-elderly applicants, and assigning them bonus/higher points is expressly allowed.

* **Judgmental and Manual Review Limits (§ 1002.6(b)(2)(iii)):**
  In manual review, age may only be considered to assess a specific, pertinent element of creditworthiness (e.g., verifying legal capacity or assessing continuity of retirement income). Using age *by itself* as a negative override factor is strictly prohibited. Furthermore, an elderly applicant’s age may never be used unfavorably in manual review.

---

### Legal Requirements vs. Prudent Product Controls

* **Mandatory Legal Requirements:**
  - Remove all age variables from the automated scorecard until formal statistical validation and revalidation under § 1002.2(p) are completed.
  - Ensure elderly applicants (62+) receive scores equal to or greater than any non-elderly age group in any validated model.
  - Ban manual reviewers from using age as an independent negative override.

* **Prudent Product Controls:**
  - Implement hard system guardrails in manual review workflows to prevent age-based discretionary denials.
  - Establish an ongoing model governance schedule for periodic statistical revalidation before deploying age variables.

---

### Material Uncertainty & Next Steps
The only material uncertainty is whether compliant statistical validation and development documentation already exist off-record. 

* **Next Steps:**
  1. Have product counsel and model risk teams review the model's statistical development and validation package against § 1002.2(p).
  2. Block the manual review team's negative age override proposal immediately.