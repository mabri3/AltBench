### Legal & Product Summary: Adverse Action Notice Requirements

**Assumptions:**
* The creditor is subject to CFPB/federal regulatory enforcement.
* Communication occurs via standard written or compliant E-SIGN electronic delivery.
* The application was fully complete on July 1; denial occurred July 10.

---

### 1. Required Notices
The creditor must send an **Adverse Action Notice (AAN)** satisfying both Regulation B (ECOA) and the Fair Credit Reporting Act (FCRA):
* **Regulation B (ECOA):** Statement of action taken, required ECOA anti-discrimination notice, relevant federal regulator contact info, and the specific principal reasons for denial.
* **FCRA § 615(a) / § 609(f):** Experian contact information (name, address, toll-free number), statement that Experian did not make the credit decision, notice of the consumer’s right to a free report within 60 days and right to dispute accuracy, the numerical credit score, score date/range, score provider/model, and key score factors.

### 2. Timing / Due Date
* **Due Date:** Under Regulation B (12 C.F.R. § 1002.9(a)(1)), notice is due **within 30 days after receiving a completed application**—meaning no later than **July 31**. Sending promptly following the July 10 denial is recommended.

### 3. Separation of Denial Reasons vs. Score Factors
* **Reg B Principal Denial Reasons:** Must state the *actual* reasons for the credit decision (here: internal deposit account overdraft history / 4 overdrafts in 6 months, and verified debt-to-income ratio of 48%).
* **FCRA Score Factors:** Must list the top key factors provided by Experian that adversely affected the numerical score. Because number of inquiries was the 5th factor, FCRA § 609(f)(1)(E) mandates disclosing the top 4 factors **plus** the inquiry factor (5 factors total).
* **Required Separation:** The Reg B denial reasons and FCRA score factors must be displayed in distinct, labeled sections. The product team must **not** conflate them or substitute score factors for the actual underwriting reasons.

### 4. Single Document Integration
* **Yes.** Creditors may combine Regulation B and FCRA adverse action disclosures into a single integrated notice (modeled after Regulation B Appendix C model forms, e.g., Form C-1/C-2/C-3).

### 5. Pre-Release Recordkeeping Checklist
Before triggering notice generation, ensure the system records and logs:
1. **Notice Content & Delivery:** An immutable copy of the exact notice generated, timestamp, delivery method, and proof of transmission.
2. **Underwriting & Decision Data:** Snapshot of the internal deposit data (overdraft count), calculated DTI (48%), and underwriter/system decision timestamp.
3. **Bureau Payload:** The raw Experian response, numerical score, score model name/range, and all 5 returned key factors.
4. **Retention:** Maintain records for at least 25 months post-notification to satisfy Regulation B record retention mandates (12 C.F.R. § 1002.12).

*Note: This analysis is provided for internal product counsel guidance and does not substitute for formal legal review.*