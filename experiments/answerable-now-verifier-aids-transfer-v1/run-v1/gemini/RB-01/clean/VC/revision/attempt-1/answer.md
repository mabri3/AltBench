### Assessment: Can We Use This Process?
**No, not in its current untested state.** Under Regulation B, an adverse action notice must disclose the specific principal reasons for denial, which must relate to and accurately describe the factors actually scored or considered by the scoring system (§ 1002.9(b)(2); Supp. I to § 1002.9(b)(2), cmts. 2, 4). Because TreeSHAP feature attributions and the proposed broad reason-code mappings have not been tested or validated, deploying this automated pipeline now risks outputting inaccurate, misleading, or overly generalized reasons in violation of § 1002.9.

---

### Required Notice Contents and Timing
Under § 1002.9(a)(1)(i), written notification must be given within **30 days after receiving the completed application**. Under § 1002.9(a)(2) and § 1002.9(b), the notice must contain:
1. **Statement of Action Taken:** Clear statement that credit was denied.
2. **Creditor Information:** Name and address of the creditor.
3. **ECOA Notice:** The prescribed statutory notice under § 1002.9(b)(1), including the name and address of the appropriate Federal enforcement agency.
4. **Statement of Specific Reasons:** The specific principal factors that caused the denial (disclosing more than four reasons is generally not helpful under Comment 9(b)(2)-1), or a disclosure of the applicant's right to request the reasons within 60 days (with reasons provided within 30 days of request).
   - *Standard:* Reasons must relate only to factors actually scored in the model, and no principal reason may be excluded (Comment 9(b)(2)-4). Merely picking a broad or generic category does not satisfy the rule if it does not accurately describe the factor used (Appendix C, cmt. 4).

---

### Controls and Next Steps Before Automation

#### 1. Product & Technical Validation
- **Attribution Testing:** Test the TreeSHAP selection methodology against accepted credit scoring reason-selection standards (e.g., factors falling furthest below benchmark averages for passing applicants or all applicants) to ensure it produces substantially similar, reliable results across applicant profiles (Comment 9(b)(2)-5).
- **Mapping Dictionary Review:** Audit the mapping from technical model variables to consumer-facing text. Ensure descriptions accurately describe the distinct factors scored (e.g., distinguishing specific asset or delinquency metrics) rather than collapsing them into vague catch-alls.
- **Pipeline Exception Routing:** Implement automated guardrails to flag anomalies, ties, or low-confidence attributions for secondary or manual review before notices are generated.

#### 2. Record Retention Controls
- Under § 1002.12(b)(1) and Comment 12(b)-2, maintain all application data entered into the mechanized system, decision scores, SHAP attribution records, statements of reasons, and dispatched notices for at least **25 months** from the notification date, ensuring records can be regenerated in a timely manner (Comment 12(b)-1).

#### 3. Legal & Compliance Sign-Off
- Counsel must review and approve the feature-to-reason mapping dictionary and sample notice forms (Forms C-1 through C-3 of Appendix C).
- Establish periodic revalidation controls to verify ongoing accuracy as data distributions or model versions evolve (§ 1002.2(p)(1)(iv)).