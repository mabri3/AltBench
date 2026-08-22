**Bottom Line:**
No. You do not need to send an adverse-action notice (AAN) for the original $28,000 request. Under Regulation B (12 C.F.R. § 1002.2(c)(1)(i)), a refusal to grant credit in the amount requested is not an adverse action when the creditor makes a counteroffer and the applicant expressly accepts or uses the credit offered.

### 1. Acceptance, Use, and Timing Rules
* **Counteroffer & 30-Day Rule (12 C.F.R. § 1002.9(a)(1)(i)):** Offering $17,500 in response to a completed $28,000 application is a counteroffer. Delivering this offer within 30 days of receiving the completed application satisfies the initial notification deadline.
* **Express Acceptance & Use (12 C.F.R. § 1002.2(c)(1)(i), § 1002.2(a)):** Failing to click the UI "Accept" button does not negate acceptance. Electronically signing the binding loan agreement constitutes express acceptance, and drawing $500 constitutes actual use of the credit. Under § 1002.2(c)(1)(i), either express acceptance or use prevents the refusal of the original amount from becoming an adverse action.
* **90-Day Notice Rule (12 C.F.R. § 1002.9(a)(1)(iv)):** A creditor must send an adverse-action notice within 90 days after notifying the applicant of a counteroffer *only* if the applicant does not expressly accept or use the credit offered. Because the applicant accepted and used the counteroffer, this requirement is never triggered.
* **System Status vs. Substantive Facts:** Internal loan origination system (LOS) labels designating the original $28,000 request as "declined" are internal operational tags; substantive legal conduct (acceptance and draw) controls.

### 2. Operational & Compliance Risks
* **Inadvertent Notice Trigger:** The main risk is that automated batch jobs keyed off the internal "declined" label will dispatch an erroneous AAN. Sending an AAN to an active borrower who has executed documents and drawn funds creates customer confusion and compliance risk.

### 3. Concrete Next Steps
* **Product & Systems:**
  1. Update the LOS record status from "declined" to "counteroffer accepted / active."
  2. Update pipeline logic so that document execution or account draw automatically satisfies acceptance criteria, removing single-point dependency on the UI "Accept" button.
  3. Verify and purge any automated AAN queued for generation or delivery for this application ID.
* **Notices:**
  * Suppress adverse-action notice delivery for this transaction.
* **Counsel / Audit Review:**
  * Confirm that the loan file's compliance audit trail retains proof of the timeline: completed application date, timely counteroffer delivery (within 30 days), e-signature timestamp, and draw disbursement.

*(Note: Prepared for internal product counsel guidance; not a substitute for formal legal review.)*