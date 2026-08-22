**Bottom Line:** **No, you do not need to send an adverse action notice on the original request.** Under 12 C.F.R. § 1002.2(c)(1)(i), a refusal to grant credit in the amount requested is excluded from the definition of adverse action when the creditor makes a counteroffer and the applicant either expressly accepts or uses the credit offered. Because the borrower both executed loan documents and drew funds, no adverse action occurred.

---

### 1. Legal Analysis: Acceptance, Use, and Timing

* **Counteroffer & Timing (§ 1002.9(a)(1)(i)):** By communicating the $17,500 counteroffer within 30 days of receiving the completed $28,000 application, the creditor satisfied its initial notification duty under § 1002.9(a)(1)(i).
* **Acceptance and Use Standards (§ 1002.2(c)(1)(i)):**
  * *Express Acceptance:* Regulation B does not mandate clicking a specific UI button labeled "Accept." Electronically signing binding loan agreements constitutes express acceptance of the counteroffered credit terms.
  * *Use:* Accessing and drawing $500 from the account constitutes "use" of the credit.
  * Either express acceptance or use independently negates adverse action; here, both occurred.
* **The 90-Day Timing Rule (§ 1002.9(a)(1)(iv)):** A creditor is required to send an adverse action notice within 90 days after notifying the applicant of a counteroffer *only if the applicant does not expressly accept or use the credit offered*. Because acceptance and use took place, the 90-day notice requirement was extinguished.

---

### 2. Confirmed Authority vs. Assumptions

* **Confirmed Authority:** Under 12 C.F.R. §§ 1002.2(c)(1)(i) and 1002.9(a)(1)(iv), an accepted or used counteroffer is not an adverse action, relieving the creditor of any adverse action notice requirement on the original terms.
* **Assumption:** We assume the electronic signature process meets applicable legal standards (e.g., E-SIGN Act) for valid contract execution and that counteroffer terms were properly presented.

---

### 3. Product & Operational Risks

* **Internal System Status Mismatch:** The LOS labeling the original $28,000 request as "declined" does not legally convert the transaction into an adverse action. However, if automated notice pipelines trigger off "declined" flags, the system risks sending an erroneous adverse action notice on an active, funded account.

---

### 4. Concrete Next Steps

1. **Notices Pipeline:** Verify and confirm that no automated 90-day adverse action notice or denial letter is queued or scheduled for dispatch to this borrower.
2. **Product / Engineering:**
   * Update LOS workflow logic so that when a counteroffer is executed or funded, the parent application status transitions to "Counteroffer Accepted" / "Booked" rather than remaining "Declined."
   * Ensure event logs record the e-sign timestamp and initial draw date as evidence of express acceptance and use.
3. **Counsel Review:**
   * Verify that the electronic contracting flow creates an enforceable agreement for the $17,500 line.
   * Audit LOS event triggers across counteroffer flows to prevent errant notices on accepted loans.

*(Note: Provided for internal product counsel and compliance evaluation; not formal legal advice to an end user.)*