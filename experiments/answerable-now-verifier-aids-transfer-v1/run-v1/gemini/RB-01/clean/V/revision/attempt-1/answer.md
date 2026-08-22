### Assessment: Can We Use This Process?
**No, not in its current untested state.** Under Regulation B, adverse action notices must state the specific principal reasons for the adverse action, which must relate to and accurately describe the factors actually scored or considered by the credit scoring system (12 C.F.R. § 1002.9(b)(2); Official Interpretation 9(b)(2)-2, 9(b)(2)-4).

Because the TreeSHAP outputs and reason mappings are untested, the creditor cannot ensure they accurately identify the actual principal scoring factors. Furthermore, mapping technical features to overly broad categories risks violating the rule that reasons must accurately describe the actual factors used, rather than merely selecting the closest generic category (Appendix C, Comment 4).

### Required Notice Contents & Timing
Written adverse action notification must be provided within **30 days** of receiving the completed application (12 C.F.R. § 1002.9(a)(1)(i), (a)(2)) and must contain:
1. **Statement of Action Taken:** Clear statement that the application was denied (12 C.F.R. § 1002.9(a)(2)).
2. **Creditor Information:** Name and address of the creditor (12 C.F.R. § 1002.9(a)(2)).
3. **ECOA Notice:** The prescribed statutory statement prohibiting discrimination and the name and address of the creditor's administering federal enforcement agency (12 C.F.R. § 1002.9(b)(1)).
4. **Statement of Specific Reasons:** The specific principal reasons for the denial (or a disclosure of the applicant’s right to request them within 60 days) (12 C.F.R. § 1002.9(a)(2)). Disclosing more than four principal reasons is not likely to be helpful (Official Interpretation 9(b)(2)-1). The notice need not explain "how or why" a factor adversely affected the applicant (e.g., "length of residence" is sufficient) (Official Interpretation 9(b)(2)-3).

### Controls & Next Steps Before Automation

1. **Technical & Reason-Selection Validation:**
   - Benchmark TreeSHAP against approved reason-selection methods (such as identifying factors falling furthest below benchmark applicant averages) to confirm that TreeSHAP consistently produces substantially similar results (Official Interpretation 9(b)(2)-5).
   - Verify that the scoring system is developed and periodically revalidated in accordance with accepted statistical principles (12 C.F.R. § 1002.2(p)(1), (p)(2); Official Interpretation 2(p)-2).
   - Implement anomaly detection and pipeline fallbacks to route feature ties, near-zero attributions, or edge cases to secondary review rather than dispatching unverified notices.

2. **Reason-Mapping Quality Assurance:**
   - Audit the mapping dictionary to ensure reason codes accurately describe the specific scored features without being misleadingly generic (Appendix C, Comment 4).

3. **Record Retention Controls:**
   - Retain all applications, information entered into the computerized decision system, decision outputs, TreeSHAP values, and copies of notices/reason statements for at least **25 months** from the date notification is given (12 C.F.R. § 1002.12(b)(1); Official Interpretation 12(b)-1, 12(b)-2).

4. **Legal & Compliance Sign-Off:**
   - In-house counsel and compliance must formally review and approve the reason taxonomy and notice templates (see Appendix C, Forms C-1 through C-3).
   - Establish recurring audit controls on production denial batches to ensure automated notices remain aligned with model decisions over time.