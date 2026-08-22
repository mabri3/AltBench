### Legal Analysis & Product Counsel Guidance

#### 1. Classification: Completed Application & Adverse Action
* **Application & Completed Application Status:** **Yes.** Under **12 C.F.R. § 1002.2(f)** and **Official Interpretation 2(f)-3 (and Comment 9-5)**, product labels such as “credit range,” “estimate,” or disclaimers stating “not a formal application” do not control. A creditor’s actual procedures and conduct govern. Because the consumer requested a specific loan amount ($12,000), provided all information regularly obtained and considered (income, obligations, credit report authorization), and the system evaluated that information to make a credit decision, this constitutes a **completed application** under **§ 1002.2(f)** and **Official Interpretation 2(f)-6 / 9(a)(1)-1**.
* **Adverse Action:** **Yes.** Under **12 C.F.R. § 1002.2(c)(1)** and **Official Interpretation 9-5**, declining an extension of credit after evaluating the consumer's qualifications constitutes an adverse action triggering the notice requirements of **§ 1002.9**. Under **Official Interpretation 9-1**, while the creditor is not required to use the exact words “adverse action,” the statutory duties apply.

---

#### 2. Required Notice & Timing
* **Notice Content:** Under **12 C.F.R. § 1002.9(a)(2) and (b)**, the creditor must provide a written (or compliant electronic) adverse action notice containing:
  1. A statement of the action taken (e.g., credit denial).
  2. The creditor’s name and address.
  3. The statutory ECOA non-discrimination statement substantially similar to **12 C.F.R. § 1002.9(b)(1)**.
  4. The name and address of the applicable federal agency that administers ECOA compliance for the creditor (per **§ 1002.9(b)(1)** and **Appendix A**).
  5. Either:
     * A statement of the **specific principal reason(s)** for the adverse action (**§ 1002.9(a)(2)(i)**, **(b)(2)**); or
     * A disclosure of the applicant’s right to request the specific reasons within 60 days of notification, including the contact details of the person/office providing them within 30 days of request (**§ 1002.9(a)(2)(ii)**).
* **Timing:** Under **12 C.F.R. § 1002.9(a)(1)(i)** and **Official Interpretation 9(a)(1)-1**, the notice must be provided within **30 days** after receiving the completed application. Under **Official Interpretation 9-3**, notice occurs when mailed/delivered to the applicant's address or communicated in accordance with applicable electronic delivery rules.

---

#### 3. How the Denial Reason Must Be Stated
* **Substantive Principal Factor:** Under **12 C.F.R. § 1002.9(b)(2)** and **Official Interpretation 9(b)(2)-1 through -3**, the reason must accurately state the principal factor actually considered or scored. Vague statements (e.g., “did not meet internal standards” or “failed minimum policy”) are prohibited.
* **Form of Description:** Under **Official Interpretation 9(b)(2)-3**, the creditor need only name the factor (e.g., **“Length of employment”** or **“Time on job”**) and is not required to elaborate on how or why it negatively impacted the applicant (e.g., “too short a period of employment”).
* **Automatic Denial / Scoring Alignment:** Under **Official Interpretation 9(b)(2)-4, -7, and -8**, if an automatic rule or scoring threshold caused the decline, the disclosed reason must match that specific factor. Disclosing up to four principal reasons is standard practice.

---

#### 4. Material Assumptions & Companion FCRA Checks
* *Assumption/Unresolved Fact:* It is confirmed that employment tenure was a principal reason, but unconfirmed whether the automated decision pulled or relied on a consumer report or numerical credit score during evaluation.
* *FCRA Impact (15 U.S.C. § 1681m(a) / 12 C.F.R. § 1002.9(b)(2) Comment 9):* If a consumer report or credit score was used in whole or in part in reaching the adverse decision, the notice must also include the FCRA disclosures (CRA contact details, 60-day free report & dispute rights, and credit score disclosure fields if a numerical score was used). FCRA disclosures supplement, but do not satisfy or replace, the ECOA statement of specific principal reasons.

---

#### 5. Concrete Next Steps
1. **Product & UI Workflow:**
   * Remove any workflow assumption that the "credit range" label exempts the flow from Regulation B adverse action obligations.
   * Ensure that when the system issues an automated decline, it generates and delivers a compliant written notice (or E-SIGN compliant on-screen/email disclosure) meeting all § 1002.9 requirements, rather than a bare UI rejection message.
2. **Notice Implementation:**
   * Draft the notice using standard templates (e.g., Regulation B **Appendix C, Model Form C-1**), populating the specific principal reason as “Length of employment” (or “Time on job”).
   * Verify whether consumer reporting data was factored in; if so, integrate mandatory FCRA § 1681m disclosures.
3. **Legal Review:**
   * In-house counsel should review the automated decision rules engine to confirm that all denial reason mappings reflect factors actually scored or evaluated.
   * Confirm the correct federal regulator name and address for inclusion in the ECOA disclosure block.

*(Note: This analysis is provided for internal product counsel guidance and does not constitute formal legal advice to an end user or substitute for formal review by counsel.)*