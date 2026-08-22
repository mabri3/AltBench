### Assessment: Can We Use This Process?
**No, not in its current untested state.** Under Regulation B, adverse action notices must state the specific reasons for the denial, which must accurately describe the principal factors actually considered or scored in the credit scoring system (12 C.F.R. § 1002.9(b)(2); Supp. I, Comment 9(b)(2)-2, 9(b)(2)-4). Merely failing to achieve a qualifying score is insufficient, and mapping to broad or approximate categories does not comply if the reasons do not reflect the actual scored factors (Comment 9(b)(2)-2; App. C, para. 4). Because the post-hoc TreeSHAP attributions and feature-mapping dictionary have not been validated to confirm they reliably isolate the XGBoost model's actual principal scoring factors, automated dispatch poses significant compliance risk.

---

### Required Notice Timing and Content
For a completed consumer application, written notification must be given within **30 days of receipt** (12 C.F.R. § 1002.9(a)(1)(i)). Under § 1002.9(a)(2) and § 1002.9(b), the notice must include:
1. **Statement of Action Taken:** A clear statement that the credit application was denied (§ 1002.9(a)(2)(i)).
2. **Creditor Information:** The name and address of the creditor (§ 1002.9(a)(2)).
3. **ECOA Notice:** The prescribed statutory nondiscrimination statement and the name and address of the creditor's administering federal enforcement agency (§ 1002.9(b)(1)).
4. **Reason Disclosure (One of Two Paths):**
   - **Direct Reasons:** A statement of specific principal reasons (§ 1002.9(a)(2)(i)). Factors must relate only to those actually scored, with no principal factor omitted; disclosing more than four is generally not helpful (Comment 9(b)(2)-1, 9(b)(2)-4); **or**
   - **Right to Request:** A disclosure of the applicant’s right to request reasons within 60 days, the contact details (name, address, telephone) of the office providing them, the creditor’s obligation to respond within 30 days, and the right to written confirmation within 30 days if reasons are provided orally (§ 1002.9(a)(2)(ii)).

---

### Controls Required Before Automation

1. **Model & Explainability Validation:**
   - Empirically test TreeSHAP across representative applicant distributions to prove that negative attributions consistently and accurately identify the model's true principal decision drivers, accounting for non-linearities and correlated features (Comment 9(b)(2)-4, 9(b)(2)-5).
   - Establish periodic revalidation to ensure ongoing statistical soundness and explanatory fidelity (12 C.F.R. § 1002.2(p)(1)(iv)).

2. **Reason Taxonomy & Counsel Sign-Off:**
   - Build a granular mapping dictionary ensuring consumer-facing descriptions specifically and accurately represent technical features without distorting their meaning (App. C, para. 4).
   - In-house legal/compliance must formally review and approve the mapping taxonomy and final notice templates.

3. **Pipeline Guards & Exception Routing:**
   - Configure automated guards to flag anomalies, ties, or low-confidence SHAP outputs and route them to secondary review instead of sending automated notices.

4. **Record Retention & Auditability:**
   - Under 12 C.F.R. § 1002.12(b)(1) and Comment 12(b)-2, retain all application data, model inputs, decision scores, TreeSHAP outputs, generated reason codes, and issued notices for at least **25 months**, ensuring computerized decisions can be fully regenerated for regulatory examination.