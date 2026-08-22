### Regulation V Risk-Based Pricing Path Analysis

#### 1. Result
A standard Regulation V Risk-Based Pricing (RBP) notice with credit score disclosures is legally required. Because the creditor does not operate an exception disclosure program under 12 C.F.R. § 1022.74(d)–(f) and has not provided an FCRA section 615(a) adverse action notice, the creditor must deliver a compliant RBP notice to the consumer after communication of approval and before loan consummation occurs tomorrow.

---

#### 2. Controlling Facts
- **Transaction Type:** Closed-end, unsecured consumer-purpose credit with a single applicant and no residential real property collateral.
- **Application & Counteroffer:** The consumer applied for $15,000 at 14.99% APR; based in whole or in part on a consumer report and one numerical credit score, the creditor offered $10,000 at 28.99% APR.
- **Materially Less Favorable Terms:** The 28.99% APR is materially less favorable than the most favorable APR available to a substantial proportion of consumers for the same loan type.
- **Status & Timing:** The consumer expressly accepted the counteroffer yesterday; approval was communicated; consummation is scheduled for tomorrow; no funds have been disbursed.
- **Absence of Exceptions:** The creditor does not maintain a credit-score-disclosure exception program (§ 1022.74(d), (e), or (f)) and has not provided an FCRA § 615(a) adverse action notice or RBP notice.

---

#### 3. Trigger
- **12 C.F.R. § 1022.70(a)(1) & § 1022.72(a):** The creditor used a consumer report in connection with an application for consumer credit and, based in whole or in part on the report, grants, extends, or otherwise provides credit on material terms (for closed-end credit, the APR under § 1022.71(n)(2)) that are materially less favorable (§ 1022.71(o)) than the most favorable terms available to a substantial proportion of consumers.
- **Inapplicability of Exceptions:**
  - *Specific Terms Exception (§ 1022.74(a)(1)):* Inapplicable because the consumer applied for a specific APR (14.99%) but was not granted those terms.
  - *Credit Score Disclosure Exception (§ 1022.74(e)):* Inapplicable because the creditor does not maintain a § 1022.74(e) program.
  - *Adverse Action Notice Exception (§ 1022.74(b)):* Inapplicable unless the creditor actually provides an FCRA § 615(a) adverse action notice; because no such notice has been delivered, the general RBP notice duty remains active.

---

#### 4. Required Action and Timing
- **Action:** Deliver a clear and conspicuous risk-based pricing notice in oral, written, or electronic form (12 C.F.R. § 1022.73(b)(1)).
- **Timing Window (12 C.F.R. § 1022.73(c)(1)(i)):** For closed-end credit, the notice must be provided after the decision to approve/grant credit is communicated to the consumer, but **before consummation** of the transaction. Because approval has been communicated and consummation is scheduled for tomorrow, delivery must be completed prior to consummation.

---

#### 5. Required Content
Under 12 C.F.R. § 1022.73(a)(1)(i)–(ix), the notice must include:
1. **General Consumer Report Disclosures (§ 1022.73(a)(1)(i)–(viii)):**
   - A statement that a consumer report (or credit report) includes information about credit history and the type of information included in that history;
   - A statement that the terms offered, such as the annual percentage rate, have been set based on information from a consumer report;
   - A statement that the terms offered may be less favorable than the terms offered to consumers with better credit histories;
   - A statement encouraging the consumer to verify report accuracy and explaining the right to dispute any inaccurate information in the report;
   - The identity of each consumer reporting agency (CRA) that furnished a consumer report used in the credit decision;
   - A statement that Federal law gives the consumer the right to obtain a copy of a consumer report from the CRA(s) identified in the notice without charge for 60 days after receipt of the notice;
   - Instructions on how to obtain the report with contact information (including a toll-free telephone number, where applicable) specified by the CRA(s);
   - A statement directing consumers to the website of the Consumer Financial Protection Bureau (CFPB) to obtain more information about consumer reports.
2. **Credit Score Disclosures (§ 1022.73(a)(1)(ix)):**
   - A statement that a credit score is a number that takes into account information in a consumer report, that the consumer's credit score was used to set the terms of credit offered, and that a credit score can change over time to reflect changes in the consumer's credit history;
   - The numerical credit score used in making the credit decision;
   - The range of possible credit scores under the model used to generate the credit score;
   - All key factors that adversely affected the credit score, not to exceed four key factors (or five key factors if the number of enquiries made with respect to the consumer report is a key factor);
   - The date on which the credit score was created;
   - The name of the consumer reporting agency or other person that provided the credit score.

---

#### 6. Records and Product Controls
- **Consummation Hard-Stop:** Implement an automated workflow release gate in the loan origination system blocking loan consummation/signing tomorrow until proof of successful RBP notice delivery is timestamped and recorded.
- **Audit Trail Preservation:** Retain system records documenting:
  - The applied-for terms ($15,000 at 14.99% APR) vs. offered/counteroffer terms ($10,000 at 28.99% APR);
  - The comparator population analysis establishing the materially less favorable determination;
  - The consumer report, numerical credit score, possible score range, score creation date, scoring model/provider, and ranked adverse key factors;
  - Timestamped records of approval communication, notice rendering, delivery channel, and delivery timestamp prior to consummation.

---

#### 7. Exact Authority
- **Scope & General Requirement:** 12 C.F.R. § 1022.70(a)(1); 12 C.F.R. § 1022.72(a)
- **Definitions (Material Terms & Materially Less Favorable):** 12 C.F.R. § 1022.71(n)(2); 12 C.F.R. § 1022.71(o)
- **Notice Content (General & Credit Score):** 12 C.F.R. § 1022.73(a)(1)(i)–(viii); 12 C.F.R. § 1022.73(a)(1)(ix)
- **Form & Closed-End Timing Window:** 12 C.F.R. § 1022.73(b)(1); 12 C.F.R. § 1022.73(c)(1)(i)
- **Exceptions Evaluated:** 12 C.F.R. § 1022.74(a)(1) (specific terms); 12 C.F.R. § 1022.74(b) (adverse action notice); 12 C.F.R. § 1022.74(e)(1)–(3) (non-residential credit score disclosure program)

---

#### 8. Boundary Issues for Final Integration
- **Interplay with FCRA § 615(a) and 12 C.F.R. § 1022.74(b):** If the integrated multi-regime analysis determines that the counteroffer requires an FCRA § 615(a) adverse action notice and that notice is actually delivered before consummation, § 1022.74(b) relieves the creditor of the separate RBP notice duty. If no § 615(a) notice is provided, the § 1022.72 RBP notice remains mandatory prior to consummation. Providing an RBP notice does not cure or substitute for a required FCRA § 615(a) notice.
- **Electronic Delivery Limits:** While 12 C.F.R. § 1022.73(b)(1)(ii) authorizes electronic delivery, this authority packet does not decide electronic consent/E-SIGN requirements or state law notice mandates; confirm electronic delivery compliance before electronic dispatch.
- **Regime Boundary:** This path does not decide Regulation B adverse action classification or FCRA § 615(a) duties. It assumes the factual determination that the 28.99% APR is materially less favorable than the creditor's benchmark comparator distribution is valid as stated.