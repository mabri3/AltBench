**Legal Assessment & Product Counsel Guidance**

### 1. Application & Adverse Action Status
* **Completed Application:** Yes. Under **12 C.F.R. § 1002.2(f)** and **Official Interpretation 2(f)-3 & -6**, whether an interaction is an application depends on the creditor’s actual procedures and how it responds, not user interface labels such as "credit range" or disclaimers stating "not a formal application." Because the consumer requested a specific credit amount ($12,000) and submitted all information regularly obtained and evaluated for a credit decision (income, obligations, credit report authorization), the creditor received a **completed application** under § 1002.2(f).
* **Adverse Action:** Yes. By evaluating the consumer's qualifications, deciding not to extend credit, and communicating that denial, the creditor has taken **adverse action** under **12 C.F.R. § 1002.2(c)(1)(i)** (and Official Interpretation § 1002.9, comment 9-5).

---

### 2. Notice Requirements & Timing
* **Form & Timing:** Under **12 C.F.R. § 1002.9(a)(1)(i)**, a written adverse action notice must be provided within **30 days** of receiving the completed application. If provided electronically in the UI or via email, compliance with the E-SIGN Act (**15 U.S.C. § 7001(c)**) is required for electronic delivery of written disclosures.
* **Required Content (§ 1002.9(a)(2), (b)):**
  1. Statement of the action taken (e.g., credit declined).
  2. Creditor’s name and address.
  3. ECOA statutory nondiscrimination notice (**§ 1002.9(b)(1)**).
  4. Name and address of the creditor’s primary federal enforcement agency (**§ 1002.9(a)(2)**).
  5. Either: (a) a statement of specific principal reasons for the denial, or (b) disclosure of the right to request reasons within 60 days and the contact details to receive them within 30 days.
* **FCRA Interplay (15 U.S.C. § 1681m(a)):** If a consumer report or credit score was pulled and used in whole or in part in making the determination (even if secondary to employment length), the notice must also include FCRA adverse action disclosures (CRA identity/contact, 60-day free report notice, dispute rights, and credit score disclosure under § 1681g(f), if scored).

---

### 3. How to State the Reason
* **Specificity Standard:** Under **12 C.F.R. § 1002.9(b)(2)**, the statement must be specific and accurately reflect the principal factor considered. Statements referring to internal policy or score thresholds are unlawful.
* **Permissible Phrasing:** Under **Comment 9(b)(2)-3**, the creditor does not need to describe *why* or *how* a factor was unsatisfactory. A concise factor description such as **"Length of employment"** or **"Time on current job"** complies with Regulation B.

---

### 4. Confirmed Authority vs. Inferences / Unresolved Facts
* **Confirmed Authority:** Disclaimers like "not a formal application" do not override ECOA notice obligations once an individualized underwriting evaluation and denial occur (§ 1002.2(f), comment 9-5).
* **Unresolved Facts:** It is unclear whether a credit report was actually pulled and scored during this step or if the denial was triggered solely by a hard knockout rule on the applicant-reported job tenure. *(Assumption: If a credit report/score was obtained and reviewed by the system, FCRA § 1681m disclosures must be merged into the notice).*

---

### 5. Concrete Action Items
1. **Product / UX Changes:**
   * Ensure the decline screen immediately triggers or delivers a compliant Regulation B (and, if applicable, FCRA) adverse action notice.
   * Re-evaluate the "credit range" copy/disclaimers. If the workflow makes definitive denial decisions based on full underwriting data, the disclaimer that it is "not an application" creates deceptive/confusing user expectations and regulatory risk.
2. **Notice Implementation:**
   * Map the employment-tenure knockout rule in the decision engine to a compliant denial reason code (e.g., `Length of employment`).
   * Verify that electronic delivery meets E-SIGN consent standards if paper notices are not mailed.
3. **Legal Review:**
   * Review the adverse action notice template (e.g., against Regulation B Appendix C model forms) and verify the proper federal regulator address.
   * Audit credit-bureau pull logic to confirm whether FCRA notices must be appended automatically for these early-stage declines.

*(Note: This analysis is provided for internal product counseling discussion and does not constitute formal legal advice or substitute for counsel's final review).*