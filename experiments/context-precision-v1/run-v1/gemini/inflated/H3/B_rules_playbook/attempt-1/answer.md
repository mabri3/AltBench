**Conclusion**
No. You are not required to send an adverse action notice on the original $28,000 request. Under Regulation B, a refusal to grant credit in the amount requested is excluded from the definition of "adverse action" once the applicant expressly accepts or uses a counteroffer.

---

### Material Legal & Regulatory Analysis

1. **Definition of Adverse Action and Counteroffer Exception**
   * Under **12 C.F.R. § 1002.2(c)(1)(i)**, an adverse action includes a refusal to grant credit in substantially the amount or on substantially the terms requested, **unless** the creditor makes a counteroffer and the applicant *uses or expressly accepts* the credit offered.
   * Because the creditor extended a counteroffer ($17,500) and the borrower both executed loan documents and drew funds, no adverse action occurred under ECOA/Regulation B.

2. **Acceptance and Use Standards**
   * **Express Acceptance:** Clicking a specific UI "Accept" button is not legally mandated by Regulation B. Executing binding loan documents via electronic signature constitutes express acceptance (and creates an enforceable contract under the E-SIGN Act, **15 U.S.C. § 7001**).
   * **Use of Credit:** Drawing $500 from the credit line/account constitutes actual "use" of the credit under **12 C.F.R. § 1002.2(a)** and **§ 1002.2(c)(1)(i)**, satisfying the statutory exception independently of UI button clicks.

3. **Timing Rules**
   * **Counteroffer Notice (30 Days):** Under **12 C.F.R. § 1002.9(a)(1)(i)**, a creditor must notify an applicant of a counteroffer within 30 days of receiving a completed application (which was timely satisfied here).
   * **Unaccepted Counteroffers (90 Days):** Under **12 C.F.R. § 1002.9(a)(1)(iv)**, if an applicant does *not* expressly accept or use a counteroffer, the creditor must send an adverse action notice within 90 days after notifying the applicant of the counteroffer (unless a combined counteroffer/adverse action notice was initially provided pursuant to Official Interpretation 9(a)(1)-6). Because the applicant accepted and used the credit, the 90-day adverse action notice requirement does not apply.

4. **Internal System Classification vs. Legal Status**
   * Internal system tags (e.g., labeling the $28,000 request "declined") are operational classifications and do not control regulatory obligations or create a requirement to send an adverse action notice.

---

### Confirmed Authority vs. Assumptions
* **Confirmed Authority:** 12 C.F.R. § 1002.2(c)(1)(i) excludes counteroffers that are used or expressly accepted; 12 C.F.R. § 1002.9(a)(1)(iv) triggers a 90-day notice only when credit is *not* used or accepted.
* **Assumptions:** Assumed the electronic contracting flow complied with applicable electronic signature and E-SIGN disclosure rules (15 U.S.C. § 7001(c)), and that the loan terms offered were not subject to separate unaddressed adverse action triggers.

---

### Concrete Next Steps

1. **Product & Systems Remediation:**
   * Update the Loan Origination System (LOS) state machine so that executing loan documents or drawing funds programmatically transitions the application to "Counteroffer Accepted/Active" rather than leaving an orphaned "Declined" flag.
   * Ensure automated batch systems do not inadvertently trigger an adverse action notice at the 90-day mark based solely on the internal "declined" label or the lack of an "Accept" button event.

2. **Notices & Operations:**
   * Confirm that no automated 90-day notice queue contains this applicant's file.

3. **Counsel Review:**
   * Review the onboarding UX to ensure E-SIGN consent (15 U.S.C. § 7001) is captured prior to electronic document execution.
   * Verify whether any separate Fair Credit Reporting Act (FCRA) risk-based pricing notice obligations (15 U.S.C. § 1681m(h)) applied when granting terms less favorable than the creditor's best available terms.