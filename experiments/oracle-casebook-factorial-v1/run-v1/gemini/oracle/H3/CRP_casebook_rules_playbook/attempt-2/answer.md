### Conclusion
**No.** You are not required to send an adverse-action notice on the original $28,000 request.

---

### Legal Analysis: Acceptance, Use, and Timing Rules

1. **Definition of Adverse Action & Acceptance/Use Rules**
   - Under **12 C.F.R. § 1002.2(c)(1)(i)**, adverse action includes a refusal to grant credit in substantially the amount or terms requested *unless* the creditor makes a counteroffer and the applicant **uses or expressly accepts** the credit offered.
   - Here, the applicant satisfied **both** conditions:
     - **Express Acceptance:** Electronically signing the binding loan agreements constitutes express acceptance. Clicking the UI button labeled “Accept” is not required where mutual assent is formally executed via signed loan documents.
     - **Use:** Drawing $500 from the credit line constitutes actual use of the credit.
   - Because the counteroffer was accepted and used, the refusal of the original $28,000 amount is excluded by definition from being an “adverse action” under Regulation B.

2. **Timing Requirements**
   - **Counteroffer Notification (30 Days):** Under **12 C.F.R. § 1002.9(a)(1)(i)**, the creditor must notify the applicant of the counteroffer within 30 days of receiving a completed application. That requirement was satisfied.
   - **Follow-up Notice (90-Day Rule):** Under **12 C.F.R. § 1002.9(a)(1)(iv)**, a creditor must send an adverse-action notice within 90 days after counteroffer notification *only if* the applicant does not expressly accept or use the credit. Because the applicant accepted and used the credit, this 90-day adverse-action requirement is never triggered.

3. **Internal System Status vs. Legal Classification**
   - Internal database tags (such as marking the initial request as “declined”) do not control regulatory obligations under Regulation B. Regulatory classification is governed by the actual conduct: a timely counteroffer followed by applicant acceptance and utilization.

---

### Concrete Next Steps

- **Product & Engineering:**
  - Check system workflow triggers to ensure that the internal “declined” status on the parent request does not automatically queue or dispatch an adverse-action notice (e.g., at the 90-day mark).
  - Update transaction status logic so that electronic contract execution or funds disbursement resolves the application lifecycle as an accepted counteroffer/booked loan rather than an uncompleted denial.
- **Compliance & Recordkeeping:**
  - Ensure the loan origination system retains proof of the counteroffer notice, electronic signature timestamp, and account draw in accordance with record retention rules (**12 C.F.R. § 1002.12(b)**).
- **Counsel Review:**
  - Confirm that the electronic signature process meets applicable E-SIGN standards and that no subsequent adverse change was made to the $17,500 account terms after origination.