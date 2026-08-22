### 1. Process Assessment: Can We Use This Process?
**No, not in its current untested state.** Under Regulation B, an adverse action notice based on a credit scoring system must state the specific principal reasons actually scored in the model, and no principal factor may be excluded (12 C.F.R. § 1002.9(b)(2); Supp. I to Part 1002, Comments 9(b)(2)-2, 9(b)(2)-4). Because the TreeSHAP outputs and reason-mapping taxonomy are untested, automating notices now risks disclosing inaccurate, misleading, or overly generalized factors (see Appendix C, Comment 4).

---

### 2. Mandatory Notice Content & Timing
Under § 1002.9(a)(1)(i), written notification must be provided within **30 days of receiving the completed application** and must contain:
1. **Statement of Action Taken:** Written notice of denial (§ 1002.9(a)(2)).
2. **Creditor Information:** The creditor's name and address (§ 1002.9(a)(2)).
3. **ECOA Notice & Federal Agency:** The prescribed statutory non-discrimination statement and the name/address of the administering federal agency (§ 1002.9(a)(2), (b)(1)).
4. **Specific Principal Reasons:** Either:
   - A direct statement of the specific principal reasons scored by the model (disclosing more than four is generally not helpful) (§ 1002.9(a)(2)(i); Comment 9(b)(2)-1); or
   - A disclosure of the applicant’s right to request the reasons within 60 days, including the name, address, and telephone number of the office from which reasons can be obtained within 30 days of request (§ 1002.9(a)(2)(ii)).
   - *Note:* Statements that the applicant failed an internal policy or credit score threshold are prohibited (§ 1002.9(b)(2)), though the notice need not explain "how or why" a factor adversely affected the score (Comment 9(b)(2)-3).

---

### 3. Required Controls Before Automation

#### A. Technical & Explainability Validation
- **Benchmark Validation:** Empirically validate that TreeSHAP negative attributions produce results substantially similar to regulatory benchmark methods (e.g., comparing applicant factor scores against passing or overall population averages) (Comment 9(b)(2)-5) and reliably capture principal drivers without distortion from feature interactions.
- **Mapping Accuracy:** Ensure the mapping dictionary translates technical features into precise, accurate descriptions rather than broad approximations (Appendix C, Comment 4).
- **Pipeline Anomaly Guards:** Implement automated guards for edge cases (e.g., attribution ties, near-zero SHAP values, or missing features) that route files to manual review rather than dispatching unverified notices.

#### B. Audit Logging & Compliance Oversight
- **Audit Logging:** Maintain end-to-end logs linking each completed application, model version, TreeSHAP calculation, mapped reason, and timestamped notice (retention period rules are outside the supplied text).
- **Legal Sign-Off & Ongoing Audits:** In-house counsel and compliance must approve the validated feature-to-reason mapping dictionary and conduct recurring batch audits of production notices against model outputs.