**Conclusion**
No, you do not need to send an adverse-action notice for the original $28,000 request. Under Regulation B, offering a different loan amount is a counteroffer; when the applicant either expressly accepts or uses that credit, the transaction is excluded from the definition of "adverse action."

---

### 1. Legal Analysis & Governing Rules

* **Definition of Adverse Action (12 C.F.R. § 1002.2(c)(1)(i)):**
  "Adverse action" includes a refusal to grant credit in substantially the amount requested *unless* the creditor makes a counteroffer and the applicant uses or expressly accepts the credit offered. Because the applicant both expressly accepted the counteroffer and used the credit, the refusal to grant the initial $28,000 does not constitute adverse action.

* **Acceptance and Use Rules:**
  * **Express Acceptance:** Electronically signing the loan agreement constitutes express acceptance. Clicking a specific UI "Accept" button is not legally required if the applicant executes binding loan documents.
  * **Actual Use:** Drawing $500 against the account independently satisfies the alternative statutory condition of "uses ... the credit offered" under § 1002.2(c)(1)(i).

* **Timing Rules (12 C.F.R. § 1002.9(a)(1)):**
  * **Initial Counteroffer Notice:** Under § 1002.9(a)(1)(i), a creditor must notify the applicant of its counteroffer within 30 days of receiving a completed application. That requirement was satisfied.
  * **Unaccepted Counteroffers (90-Day Rule):** Under § 1002.9(a)(1)(iv), an adverse-action notice is required within 90 days after notifying the applicant of a counteroffer *only if* the applicant does not expressly accept or use the credit. Because acceptance and use occurred, this 90-day requirement is not triggered.

* **Internal System Status vs. Regulatory Substance:**
  Product and system status flags (such as the internal "declined" label on the original request) do not control legal classification. What governs is the actual sequence of credit evaluation, communication of terms, and applicant acceptance/use.

---

### 2. Concrete Next Steps

1. **Product & Systems Logic:**
   * **Suppress Automated Notices:** Audit downstream triggering workflows to ensure that the internal "declined" tag does not inadvertently generate and dispatch an automated adverse-action notice or credit score disclosure.
   * **Status State Machine Update:** Update the application lifecycle logic so that executing loan documents or initiating a draw automatically transitions the parent application status from "Counteroffer / Declined" to "Counteroffer Accepted / Booked."

2. **Compliance & Record Retention:**
   * **Audit Trail:** Maintain records demonstrating that the counteroffer was communicated within 30 days and that e-signature and disbursement took place, in compliance with record-retention requirements under § 1002.12.

3. **Counsel Review:**
   * Confirm that the e-signature process complies with applicable electronic signature standards (e.g., E-SIGN / UETA).
   * Confirm no other independent adverse action occurred on the opened account that would require a separate notice.

---
*Disclaimer: Prepared for internal product counsel and compliance review; does not constitute formal legal advice to an end user or substitute for formal counsel sign-off.*