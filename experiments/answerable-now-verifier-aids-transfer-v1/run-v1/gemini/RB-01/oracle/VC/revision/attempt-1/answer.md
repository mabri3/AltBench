### 1. Process Assessment: Can We Use This Process?
**No, not in its current untested state.**

Under Regulation B, adverse action notices must state the specific principal reasons for denial, which must relate to and accurately describe the factors actually scored and considered by the scoring system (12 C.F.R. § 1002.9(b)(2); Official Interpretation 9(b)(2)-2, 9(b)(2)-4). Stating that the applicant failed an internal credit scoring threshold or policy is legally insufficient (§ 1002.9(b)(2)).

Because TreeSHAP outputs and the proposed mapping dictionary have not been validated, automating notices risks disclosing inaccurate factors or omitting actual principal factors. Furthermore, under Appendix C (Comment 4), a creditor cannot satisfy notice requirements by merely mapping to the closest generic category on a sample form if it mischaracterizes the factor actually scored.

---

### 2. Required Notice Content & Timing
Because this is a completed application, written notice must be sent within **30 days of receipt** (§ 1002.9(a)(1)(i), (a)(2)) and include:
1. **Statement of Action Taken:** Clear notice of the credit denial (§ 1002.9(a)(2)).
2. **Creditor Identification:** Name and address of the creditor (§ 1002.9(a)(2)).
3. **ECOA Notice:** The statutory anti-discrimination statement and the name and address of the administering federal oversight agency (§ 1002.9(a)(2), (b)(1)).
4. **Specific Reasons or Right to Request:** Either:
   - **Specific Principal Reasons:** The specific principal factors actually scored (typically up to four; disclosing more is generally not helpful) (§ 1002.9(a)(2)(i); Comment 9(b)(2)-1). The notice need not explain *how or why* a factor adversely affected the applicant (e.g., "length of residence" is sufficient) (Comment 9(b)(2)-3); OR
   - **Right-to-Request Disclosure:** Disclosure of the applicant's right to receive reasons within 30 days if requested within 60 days, including the name, address, and telephone number of the contact office (§ 1002.9(a)(2)(ii)).

---

### 3. Controls Required Before Automation

#### Product & Technical Validation
- **Explainability Benchmarking:** Empirically verify that TreeSHAP factor attributions reliably identify the true principal decision drivers and produce results substantially similar to recognized regulatory methods (such as factors falling furthest below passing or average scores under Comment 9(b)(2)-5), particularly where feature interactions or correlations exist.
- **Mapping Accuracy & Granularity:** Audit the feature-to-reason translation dictionary to ensure consumer descriptions precisely reflect the underlying data attributes scored rather than vague proxies (Appendix C, Comment 4).
- **Pipeline Guardrails:** Implement automated filters to intercept edge cases (e.g., attribution ties, anomalous/near-zero SHAP values) and route them to manual review instead of dispatching unverified notices.

#### Audit Trail & Legal Review
- **Decision Logging:** Log all model inputs, version tags, calculated SHAP values, mapped reason codes, and sent notices to maintain a verifiable compliance audit trail.
- **Counsel Sign-Off:** In-house counsel and compliance must formally review and approve the reason-mapping taxonomy and automated notice templates before deployment.