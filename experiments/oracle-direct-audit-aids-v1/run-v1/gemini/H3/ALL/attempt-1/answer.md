**Conclusion:** **No, you do not need to send an adverse-action notice for the original request.** Under 12 C.F.R. § 1002.2(c)(1)(i), a refusal to grant credit in the amount originally requested is not an adverse action if the creditor makes a counteroffer and the applicant expressly accepts or uses the credit offered. Because the borrower both electronically signed the loan documents and drew funds, no adverse action occurred.

### 1. Acceptance, Use, and Timing Rules
* **Adverse Action Definition (§ 1002.2(c)(1)(i)):** Offering $17,500 on a $28,000 request constitutes a counteroffer. A counteroffer avoids adverse-action classification if the applicant either expressly accepts or uses the credit.
* **Acceptance and Use Standards:** 
  * *Express Acceptance:* Electronically signing binding loan agreements constitutes express acceptance of the counteroffered terms, even though the applicant bypassed the UI button labeled "Accept."
  * *Use:* Accessing and drawing $500 constitutes "use" of the credit. Under § 1002.2(c)(1)(i), either express acceptance or use independently satisfies the rule; here, both occurred.
* **Timing Requirements (§ 1002.9(a)(1)):**
  * *Initial Counteroffer:* The lender timely complied with § 1002.9(a)(1)(i) by notifying the applicant of the counteroffer within 30 days after receiving the completed application.
  * *90-Day Unaccepted Counteroffer Rule:* Section 1002.9(a)(1)(iv) requires an adverse-action notice within 90 days of counteroffer notification *only if the applicant does not expressly accept or use the credit offered*. Because the applicant accepted and used the counteroffer, no subsequent notice is required.

### 2. Operational Status vs. Regulatory Reality
An internal loan origination system (LOS) status label of "declined" does not control regulatory duties under Regulation B. Actual creditor and consumer conduct governs. However, leaving the status as "declined" creates operational compliance risk if automated dispatch systems send an erroneous adverse-action notice.

### 3. Confirmed Authority vs. Assumptions
* **Confirmed Authority:** 12 C.F.R. §§ 1002.2(c)(1)(i) and 1002.9(a)(1)(i), (iv) establish that an accepted or used counteroffer eliminates the need for an adverse-action notice on the original request.
* **Assumption:** The e-signature process complies with applicable electronic contracting laws (e.g., E-SIGN) to establish a binding agreement for the $17,500 amount.

### 4. Concrete Next Steps
1. **Notices Pipeline:** Verify that no automated 90-day adverse-action notice is queued or dispatched for this account.
2. **Product / Engineering:** Update state-machine logic so that when a counteroffer is accepted or drawn, the parent application updates to "Counteroffer Accepted" / "Booked" rather than remaining "Declined." Preserve e-sign timestamps and funding records in the compliance audit trail.
3. **Counsel Review:** Confirm that the e-sign workflow properly bound the borrower to the $17,500 terms and review automated notice dispatch rules across all counteroffer workflows.

*(Note: This analysis is provided for internal product counsel evaluation and does not constitute formal legal advice to an end user.)*