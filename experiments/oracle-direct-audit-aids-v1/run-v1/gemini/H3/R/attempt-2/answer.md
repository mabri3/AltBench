**Bottom Line: No.** You are not required to send an adverse action notice on the original $28,000 request. Under 12 C.F.R. § 1002.2(c)(1)(i), a refusal to grant credit in the amount originally requested is *not* an adverse action if the creditor makes a counteroffer and the applicant either expressly accepts or uses the credit offered. Because the applicant both electronically signed the loan documents and drew $500, both acceptance and use occurred.

---

### 1. Acceptance, Use, and Timing Rules

* **Adverse Action Definition (§ 1002.2(c)(1)(i)):** Declining the requested $28,000 is excluded from being an adverse action because a counteroffer ($17,500) was extended and the applicant used/expressly accepted it.
* **Express Acceptance vs. UI Label:** Regulation B does not require clicking a specific UI button labeled "Accept." Electronically executing binding loan agreements for $17,500 constitutes express acceptance of the counteroffered terms.
* **Use of Credit:** Drawing $500 from the account independently establishes "use" under § 1002.2(c)(1)(i) and § 1002.9(a)(1)(iv). Under the rule, either express acceptance *or* use suffices.
* **Timing Rules (§ 1002.9(a)(1)):**
  * *Counteroffer Timing (§ 1002.9(a)(1)(i)):* The creditor met the initial requirement by extending the counteroffer within 30 days of receiving the completed application.
  * *90-Day Unaccepted Counteroffer Rule (§ 1002.9(a)(1)(iv)):* A creditor must send an adverse action notice within 90 days after notifying the applicant of a counteroffer *only if* the applicant does not expressly accept or use the credit offered. Because the borrower accepted and used the credit, no notice is required.

---

### 2. Authority vs. Inferences & Assumptions

* **Confirmed Authority:** 12 C.F.R. §§ 1002.2(c)(1)(i) and 1002.9(a)(1)(i), (iv). An accepted or used counteroffer negates adverse action notice requirements for the original request.
* **Reasonable Assumption:** The electronic signature process complies with applicable electronic contract laws (e.g., E-SIGN Act) to form a binding agreement, and all counteroffer terms were properly disclosed prior to signing and disbursement.

---

### 3. Product & Operational Next Steps

1. **Notices Pipeline:**
   * Verify that no automated 90-day adverse action notice is queued or scheduled to deploy on this account.
2. **Product & Systems:**
   * Correct the internal status mismatch: actual conduct (signing and funding) controls over the internal "declined" system label. Update loan origination logic so that when a counteroffer is accepted or drawn against, the application status transitions to "Accepted / Booked."
   * Retain audit logs recording the e-signature timestamp and initial draw transaction as proof of timely acceptance and use under § 1002.12.
3. **Legal Review:**
   * Confirm that downstream automated notification triggers ignore the "declined" tag when counteroffer disbursement/execution events are present.

*(Note: This analysis is provided for internal product counsel guidance and does not constitute formal legal advice to an end user.)*