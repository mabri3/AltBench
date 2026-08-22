### Can We Use This Process?
**No, not in its current untested state.** Under 12 C.F.R. § 1002.9(b)(2) and Official Interpretation Paragraphs 9(b)(2)-2 and 9(b)(2)-4, adverse action notices must state the specific principal reasons for denial, accurately describing the factors actually scored in the credit scoring system. No principal factor may be excluded. Because TreeSHAP attribution and broader reason mappings have not been tested or validated against the XGBoost model, automating this pipeline risks disclosing inaccurate or generic reasons in violation of Regulation B.

### Required Notice Content & Timing
Under 12 C.F.R. § 1002.9(a)(1)(i), written notification must be given within 30 days of receiving a completed application. Under § 1002.9(a)(2) and § 1002.9(b), the adverse action notice must be in writing and contain:
1. **Statement of Action Taken:** A clear statement that the application was denied.
2. **Creditor Information:** Name and address of the creditor.
3. **ECOA Notice:** The prescribed statutory nondiscrimination statement under § 1002.9(b)(1) and the name and address of the administering federal compliance agency.
4. **Reasons for Denial (one of two statutory paths):**
   - **Direct Specific Reasons (§ 1002.9(a)(2)(i)):** Disclose the actual principal factors scored (disclosing more than four is generally not helpful per Comment 9(b)(2)-1). The notice need only describe the factor itself (e.g., "length of residence") without explaining the directional impact or predicting relationship (Comments 9(b)(2)-3, 9(b)(2)-4).
   - **Complete Right-to-Request Disclosure (§ 1002.9(a)(2)(ii)):** Disclose the applicant's right to request reasons within 60 days; provide the name, address, and telephone number of the office providing reasons; state that reasons will be provided within 30 days of request; and state the right to written confirmation within 30 days if reasons are given orally.

### Controls to Implement Before Automation

#### 1. Explainability & Mapping Validation
- **Reason-Selection Benchmarking:** Validate that TreeSHAP consistently identifies true principal scored factors, producing results substantially similar to approved regulatory methods (e.g., factors falling furthest below passing or population averages, per Comment 9(b)(2)-5).
- **Prohibit Generic Reason Mapping:** Ensure mappings do not substitute broad categories for specific scored factors. Under Appendix C, Comment 4, selecting a "closest identifiable" generic reason does not satisfy the rule if it obscures the factor actually scored.

#### 2. Technical & Operational Safeguards
- **Exception Routing:** Detect edge cases (e.g., tied feature importances, zero/near-zero contributions) and route them to secondary review instead of dispatching unverified automated notices.
- **Audit Logging:** Maintain end-to-end audit logs linking each dispatched notice to the specific model version, feature inputs, decision scores, and SHAP calculations for compliance verification.

#### 3. Legal Review & Monitoring
- **Taxonomy Approval:** Product counsel and compliance must formally review and sign off on the feature-to-reason mapping dictionary and sample adverse action forms before deployment.
- **Production Audits:** Implement recurring post-deployment batch audits to ensure automated reason codes remain aligned with actual model scoring over time.