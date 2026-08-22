**Bottom Line: No, you do not need to send an adverse action notice.** 

Under Equal Credit Opportunity Act (Regulation B), 12 C.F.R. § 1002.2(c)(1)(i), a refusal to grant credit in the amount requested is excluded from the definition of "adverse action" if the creditor makes a counteroffer and the applicant either expressly accepts or uses the credit offered. Because the applicant both electronically signed the loan documents and drew funds, no adverse action occurred.

---

### 1. Acceptance, Use, and Timing Rules

* **Adverse Action Definition (§ 1002.2(c)(1)(i)):** Offering $17,500 on a $28,000 request constitutes a counteroffer. A counteroffer is not an adverse action if the applicant "uses or expressly accepts the credit offered."
* **Acceptance & Use:**
  * *Express Acceptance:* Although the applicant bypassed the UI "Accept" button, executing binding electronic loan agreements constitutes express acceptance of the counteroffered credit terms.
  * *Use:* Drawing $500 from the credit line satisfies the independent "use" standard. Either express acceptance or use alone prevents the counteroffer from becoming an adverse action; here, both occurred.
* **Timing Requirements (§ 1002.9(a)(1)):**
  * *Initial Response:* The lender met § 1002.9(a)(1)(i) by communicating the counteroffer within 30 days of receiving the completed application.
  * *90-Day Notice Rule:* Under § 1002.9(a)(1)(iv), a creditor must send an adverse action notice within 90 days of a counteroffer *only if the applicant does not expressly accept or use the credit offered*. Because the applicant accepted and used the credit, no notice is required.

---

### 2. Operational Status vs. Regulatory Reality

* **System Status Mismatch:** Legal obligations under Regulation B are determined by actual facts and conduct, not internal Loan Origination System (LOS) labels. 
* **Operational Risk:** Even though the original $28,000 request is labeled "declined" internally, sending an adverse action notice would be legally inaccurate and confusing to a customer who has an open, active balance.

---

### 3. Concrete Next Steps

1. **Notices Pipeline:**
   * Verify and ensure that no automated 90-day adverse action notice is queued or triggered by the internal "declined" tag for this account.
2. **Product & Engineering:**
   * Update LOS state logic so that when a counteroffer is accepted or drawn upon, the application status updates to "Counteroffer Accepted / Booked" instead of remaining "Declined."
   * Ensure audit logs preserve the timestamped e-signature record and the initial draw transaction as proof of acceptance and use.
3. **Legal Review:**
   * Confirm that the e-signature workflow creates an enforceable agreement for the $17,500 credit line under applicable law (e.g., E-SIGN).

*(Note: This analysis is prepared for internal product counsel evaluation and does not constitute formal legal advice to an end user.)*