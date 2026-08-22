### Regulation V Risk-Based Pricing Path Analysis

#### 1. Result
A standard Regulation V Risk-Based Pricing (RBP) notice with credit score disclosures is legally required. Because the creditor does not operate an exception notice program under 12 C.F.R. § 1022.74(d)–(f) and has not provided an FCRA section 615(a) adverse action notice, the creditor must deliver the compliant RBP notice to the consumer before loan consummation occurs tomorrow.

---

#### 2. Controlling Facts
- **Transaction Type:** Closed-end, unsecured consumer-purpose credit with a single applicant and no residential real property collateral.
- **Application & Counteroffer:** The consumer applied for $15,000 at 14.99% APR; based in whole or in part on a consumer report and one numerical credit score, the creditor offered $10,000 at 28.99% APR.
- **Materially Less Favorable Terms:** The 28.99% APR is materially less favorable than the most favorable APR available to a substantial proportion of consumers for the same loan type.
- **Status & Timing:** The consumer expressly accepted the counteroffer yesterday; approval was communicated; consummation is scheduled for tomorrow; funds have not been disbursed.
- **Absence of Exceptions:** The creditor does not utilize a credit-score-disclosure exception program (§ 1022.74(d), (e), or (f)) and has not provided an FCRA § 615(a) adverse action notice or RBP notice.

---

#### 3. Trigger
- **12 C.F.R. § 1022.70(a)(1) & § 1022.72(a):** The creditor used a consumer report in connection with an application for consumer credit and, based in whole or in part on the report, provides credit on material terms (for closed-end credit, the APR under § 1022.71(n)(2)) that are materially less favorable (§ 1022.71(o)) than the most favorable terms available to a substantial proportion of consumers.
- **Inapplicability of Exceptions:**
  - *Specific Terms Exception (§ 1022.74(a)(1)):* Inapplicable because the consumer did not receive the requested 14.99% APR.
  - *Credit Score Disclosure Exception (§ 1022.74(e)):* Inapplicable because the creditor does not maintain a § 1022.74(e) program.
  - *Adverse Action Exception (§ 1022.74(b)):* The exception applies only if the creditor actually provides an FCRA § 615(a) notice; because no such notice has been provided, the general RBP notice duty remains active.

---

#### 4. Required Action and Timing
- **Action:** Deliver a clear and conspicuous risk-based pricing notice in oral, written, or electronic form (12 C.F.R. § 1022.73(b)(1)).
- **Timing Window (12 C.F.R. § 1022.73(c)(1)(i)):** For closed-end credit, the notice must be provided after the decision to approve/grant credit is communicated to the consumer, but **before consummation** of the transaction. Because consummation is scheduled for tomorrow, delivery must be completed prior to loan closing.

---

#### 5. Required Content
Under 12 C.F.R. § 1022.73(a)(1)(i)–(ix), the notice must include:
1. **General Consumer Report Disclosures (§ 1022.73(a)(1)(i)–(viii)):**
   - A statement that a consumer report includes information about credit history and the type of info included;
   - A statement that terms offered (the APR) were set based on information from a consumer report;
   - A statement that terms offered may be less favorable than terms offered to consumers with better credit histories;
   - A statement encouraging the consumer to verify report accuracy and explaining the right to dispute inaccuracies;
   - The identity of each consumer reporting agency (CRA) furnishing a report used in the decision;
   - A statement that Federal law gives the right to obtain a free copy of the report from the identified CRA(s) for 60 days after receipt of notice;
   - Instructions on how to obtain the report with CRA contact info (including toll-free phone number if applicable);
   - A statement directing the consumer to the CFPB website for more information.
2. **Credit Score Disclosures (§ 1022.73(a)(1)(ix)):**
   - A statement explaining what a credit score is, that it was used to set terms, and that it can change over time;
   - The numerical credit score used in making the credit decision;
   - The range of possible scores under the scoring model used;
   - All key factors adversely affecting the score, not to exceed four factors (or five if number of inquiries is a key factor);
   - The date on which the credit score was created;
   - The name of the CRA or entity that provided the credit score.

---

#### 6. Records and Product Controls
- **Consummation Gate:** Implement an automated workflow hard-stop in the loan origination system preventing consummation/signing tomorrow until proof of successful RBP notice delivery is confirmed and timestamped.
- **Audit Trail Preservation:** Retain system logs documenting:
  - The applied-for terms vs. offered/counteroffer terms;
  - The comparator population analysis establishing the materially less favorable determination;
  - The credit report, numerical score, score range, creation date, scoring model/provider, and key adverse factors;
  - Timestamped proof of approval communication, notice rendering, delivery channel, and delivery timestamp prior to consummation.

---

#### 7. Exact Authority
- **Scope & General Rule:** 12 C.F.R. § 1022.70(a)(1); 12 C.F.R. § 1022.72(a)
- **Definitions (Material Terms & Materially Less Favorable):** 12 C.F.R. § 1022.71(n)(2); 12 C.F.R. § 1022.71(o)
- **Notice Content (General & Credit Score):** 12 C.F.R. § 1022.73(a)(1)(i)–(viii); 12 C.F.R. § 1022.73(a)(1)(ix)
- **Form & Closed-End Timing:** 12 C.F.R. § 1022.73(b)(1); 12 C.F.R. § 1022.73(c)(1)(i)
- **Exceptions Tested:** 12 C.F.R. § 1022.74(a)(1) (specific terms); 12 C.F.R. § 1022.74(b) (adverse action notice); 12 C.F.R. § 1022.74(e)(1)–(3) (non-residential score disclosure program)

---

#### 8. Boundary Issues for Final Integration
- **Interplay with FCRA § 615(a) and 12 C.F.R. § 1022.74(b):** If the integrated multi-regime analysis determines that the counteroffer requires an FCRA § 615(a) adverse action notice and that notice is actually provided before consummation, § 1022.74(b) relieves the creditor of the duty to send a separate RBP notice. If no § 615(a) notice is provided, the § 1022.72 RBP notice remains mandatory before consummation.
- **E-SIGN Compliance:** If the RBP notice is delivered electronically, integration must verify valid consumer E-SIGN consent for electronic regulatory disclosures prior to delivery.