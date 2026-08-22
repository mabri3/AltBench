### Conclusion
**No.** You are not required to send an adverse-action notice on the original $28,000 request. Because the applicant expressly accepted and used the $17,500 counteroffer, the initial refusal of the requested amount does not constitute an "adverse action" under Regulation B.

---

### Legal Analysis & Rules

#### 1. Definition of Adverse Action & Counteroffers
* **12 C.F.R. § 1002.2(c)(1)(i):** A refusal to grant credit in substantially the amount or on substantially the terms requested is an adverse action **unless** the creditor makes a counteroffer and the applicant *expressly accepts or uses* the offered credit.
* **Application to Facts:** Offering $17,500 on a $28,000 application was a counteroffer. Because the applicant took actions satisfying acceptance and use, the refusal of the original $28,000 amount is excluded from being an adverse action.

#### 2. Acceptance and Use Rules
* **Express Acceptance:** Electronically signing the binding loan agreement constitutes express acceptance of the counteroffered terms. The failure to click an intermediate UI button labeled "Accept" does not negate this legal acceptance.
* **Use of Credit:** Drawing $500 against the account establishes actual use of the credit facility, independently satisfying the statutory exception.

#### 3. Timing Rules
* **Counteroffer Delivery (30-Day Rule — 12 C.F.R. § 1002.9(a)(1)(i)):** The creditor must notify the applicant of action taken (including a counteroffer) within 30 days of receiving a completed application. Your team satisfied this by offering $17,500 within the 30-day window.
* **Unaccepted Counteroffers (90-Day Rule — 12 C.F.R. § 1002.9(a)(1)(iv)):** If an applicant does not accept or use a counteroffer, an adverse-action notice regarding the original request must be sent within 90 days after notifying the applicant of the counteroffer. However, because the applicant accepted and used the credit, this 90-day adverse-action notice requirement does not apply.

#### 4. Internal System Status vs. Regulatory Substance
* Internal system tags (such as labeling the original request "declined") reflect operational underwriting flows rather than regulatory determinations. Under Regulation B, the substantive legal outcome (a consummated and utilized counteroffer) controls over internal software labels.

---

### Concrete Next Steps

1. **Product / Engineering Workflow Check:**
   * Review automated notice triggers to ensure accounts flagged internally as "declined" on the original amount do not automatically queue or dispatch an automated adverse-action notice once counteroffer loan documents are executed or funds are drawn.
   * Consider updating status logic so completed counteroffers transition to an "Accepted / Booked" state rather than remaining "Declined."
2. **Compliance & Record Retention (12 C.F.R. § 1002.12):**
   * Preserve the audit trail showing: (a) the original application, (b) timely transmission of the $17,500 counteroffer, (c) the e-signed loan agreement, and (d) the initial $500 drawdown record.
3. **Counsel Review:**
   * Confirm the e-signature workflow complied with applicable electronic contracting requirements (e.g., E-SIGN Act) to ensure express acceptance is legally documented.

*(Note: This analysis is provided for internal product counsel guidance and does not constitute formal legal advice to an end user.)*