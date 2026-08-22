### Can We Use This Process?
**No, not in its current untested state.** Under 12 C.F.R. § 1002.9(b)(2) and Official Staff Commentary, adverse action notices must state the specific principal reasons for denial, which must relate only to and accurately describe the factors actually scored in the scoring system (Comment 9(b)(2)-2, 9(b)(2)-4). Furthermore, mapping technical features to "broader" reason categories violates Regulation B (Appendix C, Comment 4) if it obscures the specific factor scored. Stating that the applicant failed an internal score or policy is expressly prohibited (§ 1002.9(b)(2)).

---

### Required Notice Contents and Timing
For a completed application, written notice must be provided within **30 days of receiving the completed application** (12 C.F.R. § 1002.9(a)(1)(i), (a)(2)) and must include:
1. **Statement of Action Taken:** A clear statement that the application was denied.
2. **Creditor Information:** Name and address of the creditor.
3. **ECOA Notice:** The statutory statement under § 1002.9(b)(1) prohibiting discrimination, including the name and address of the creditor's federal enforcement agency.
4. **Statement of Reasons:** Either:
   - The specific principal reasons for the denial (disclosing more than four reasons is generally not helpful per Comment 9(b)(2)-1); **or**
   - A disclosure of the applicant's right to receive a statement of specific reasons within 30 days if requested within 60 days of notification, including the name, address, and telephone number of the office providing the reasons (12 C.F.R. § 1002.9(a)(2)(ii)).

*Specificity standard:* Under Comment 9(b)(2)-3 and Appendix C Comment 4, the notice need not explain *how* or *why* a factor adversely affected the applicant (e.g., "length of residence" is sufficient), but it must specifically describe the factor actually used.

---

### Required Controls Before Automation

1. **Methodology & Explainability Validation (Product / Data Science):**
   - Empirically validate TreeSHAP against accepted regulatory benchmark methods under Comment 9(b)(2)-5 (e.g., identifying factors falling furthest below benchmark scores achieved by passing or average applicants) to verify it reliably identifies the actual principal scored drivers without omitting material factors.
   - Evaluate feature collinearity and edge cases to ensure stable attribution rankings across applicant profiles.

2. **Reason-Mapping Taxonomy & Fallbacks (Product / Compliance):**
   - Ensure reason codes precisely describe the underlying model features rather than aggregating them into broad, ambiguous categories (Appendix C, Comment 4).
   - Implement pipeline guards to route anomalies (e.g., ties, zero/near-zero attributions, missing values) to exception handling rather than auto-dispatching unverified notices.

3. **Pipeline Logging & Audit Trails (Engineering):**
   - Log and store every completed application, model input data, XGBoost score, TreeSHAP output vector, mapped reason code, and dispatched notice.

4. **Legal & Compliance Sign-Off (Counsel):**
   - Counsel must review and approve the finalized feature-to-reason mapping dictionary and adverse action notice templates prior to enabling automation.