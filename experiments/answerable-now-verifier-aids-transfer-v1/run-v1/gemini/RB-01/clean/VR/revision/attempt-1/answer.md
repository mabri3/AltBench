### Direct Answer: Can We Use This Process?
**No, not in its current untested state.** Under 12 C.F.R. § 1002.9(a)(2)(i) and § 1002.9(b)(2), adverse action notices must state the specific principal reasons for the action, accurately describing the factors actually scored and considered by the credit scoring system (Official Interpretation 9(b)(2)-2, 9(b)(2)-4). Because TreeSHAP feature attributions and the broad reason-code mappings have not been tested or validated to confirm they faithfully reflect the model's scoring mechanics, automating notice generation now risks sending inaccurate reasons or improperly substituting generic codes for actual scored factors (12 C.F.R. pt. 1002, Supp. I, App. C, cmt. 4).

---

### Required Notice Contents & Deadlines
Written notice must be provided within **30 days** of receiving the completed application (12 C.F.R. § 1002.9(a)(1)(i)). Under § 1002.9(a)(2) and § 1002.9(b), the written notice must contain:
1. **Statement of Action Taken:** Clear statement that credit was denied (§ 1002.9(a)(2)).
2. **Creditor Information:** Creditor's name and address (§ 1002.9(a)(2)).
3. **ECOA Nondiscrimination Notice:** The statutory disclosure under § 1002.9(b)(1).
4. **Administering Federal Agency:** Name and address of the applicable federal regulatory oversight agency (§ 1002.9(a)(2), § 1002.9(b)(1)).
5. **Statement of Reasons:** Either:
   - **Specific Principal Reasons:** A statement of the specific principal reasons for the denial (§ 1002.9(a)(2)(i), § 1002.9(b)(2)). While Regulation B does not mandate an exact number, disclosing more than four is generally not helpful (Official Interpretation 9(b)(2)-1). Any method that reliably identifies the factors scored is permissible (Official Interpretation 9(b)(2)-5); **or**
   - **Right-to-Request Procedure:** A disclosure of the applicant's right to request the reasons within 60 days, specifying the name, address, and telephone number of the contact office, stating reasons will be provided within 30 days of request, and noting the right to written confirmation within 30 days if given orally (§ 1002.9(a)(2)(ii)).

---

### Concrete Controls & Next Steps Before Automation

1. **Product & Explainability Testing:**
   - Empirically validate TreeSHAP against the XGBoost scoring pipeline to verify that negative attribution scores reliably identify the actual principal scored factors across diverse applicant data (Official Interpretation 9(b)(2)-2, 9(b)(2)-4, 9(b)(2)-5; § 1002.2(p)(1)).
   - Validate that the technical-to-consumer reason dictionary does not overly generalize or select nearest approximations that fail to describe the actual factor scored (App. C, cmt. 4).
   - Implement pipeline guards to flag edge cases (e.g., ties, low attributions) for secondary review to prevent mechanical errors (§ 1002.2(s)).

2. **Record Retention Architecture:**
   - Under § 1002.12(b)(1), log and retain all application inputs, scoring data, TreeSHAP outputs, reason codes, and issued notices for at least **25 months** post-notification (Official Interpretation 12(b)-1, 12(b)-2).

3. **Legal & Compliance Sign-Off:**
   - Counsel must review and formally approve the reason-code taxonomy, notice templates (e.g., Form C-1 / C-3), and the empirical validation methodology prior to production automation.