### Conclusion
**No, you are not required to send an adverse action notice on the original $28,000 request.** Under Regulation B, offering a different loan amount is a counteroffer; because the applicant both expressly accepted (by e-signing loan documents) and used (by drawing $500) the offered credit, the refusal of the original request does not constitute an adverse action.

---

### Legal Analysis & Applicable Rules

1. **Definition of Adverse Action & Counteroffer Exception**
   * Under **12 C.F.R. § 1002.2(c)(1)(i)**, adverse action includes a refusal to grant credit in substantially the amount or terms requested *unless* the creditor makes a counteroffer and the applicant **uses or expressly accepts** the credit offered.
   * Because the exception is disjunctive ("uses or expressly accepts"), satisfying either condition prevents the transaction from becoming an adverse action.

2. **Acceptance and Use Standards**
   * **Express Acceptance:** While the applicant did not click the UI button labeled "Accept," electronically signing the formal loan agreement constitutes express contractual acceptance of the counteroffer terms.
   * **Use:** Initiating and taking a $500 draw from the account constitutes unambiguous "use" of the credit facility under § 1002.2(c)(1)(i).

3. **Timing Rules**
   * **30-Day Initial Notice Rule (§ 1002.9(a)(1)(i)):** A creditor must notify an applicant of action taken (including making a counteroffer) within 30 days after receiving a completed application. Your team satisfied this by offering $17,500 within the 30-day window.
   * **90-Day Unaccepted Counteroffer Rule (§ 1002.9(a)(1)(iv)):** A creditor must send an adverse action notice within 90 days after notifying the applicant of a counteroffer *only if* the applicant does not expressly accept or use the credit. Because the applicant accepted and used the funds, this 90-day notice requirement is not triggered.

4. **Internal System Labels vs. Regulatory Status**
   * Internal pipeline status tags (e.g., labeling the $28,000 request as "declined") do not dictate legal obligations under Regulation B. Regulatory classification is governed by the substantive interaction between the creditor and applicant.

---

### Confirmed Authority vs. Assumptions

* **Confirmed Authority:** Under 12 C.F.R. §§ 1002.2(c)(1)(i) and 1002.9(a)(1), an accepted or used counteroffer communicated within 30 days extinguishes any adverse action notice requirement for the original requested amount.
* **Reasonable Assumptions:** 
  * The electronic signature process complies with applicable electronic signature standards (e.g., the E-SIGN Act).
  * The $17,500 offer was a genuine, binding credit offer with finalized terms rather than an uncommitted pre-qualification.
  * No state-specific credit notification statutes impose separate notice requirements beyond Regulation B.

---

### Recommended Next Steps

1. **Product & Systems:**
   * Review internal status workflow logic so that applications where a counteroffer is accepted or drawn are updated to an "accepted/booked" state rather than remaining marked as "declined."
   * Ensure system event triggers do not automatically queue or dispatch adverse action notices (or credit bureau adverse action reporting) based on the "declined" system label.
2. **Notices:**
   * Confirm that no automated adverse action or Form C-4 follow-up notice is scheduled to be sent to this consumer.
3. **Counsel Review:**
   * Review the onboarding flow to ensure the relationship between UI buttons (e.g., "Accept"), document execution, and account funding is clear and tracked accurately in audit logs.

*(Note: This analysis is provided for internal product counsel guidance and does not constitute formal legal advice to an end user.)*