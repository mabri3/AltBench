### Assessment & Action Plan

#### 1. Unused Bureau Stage
**No.** You are not required to run the unused credit bureau stage. Under Regulation B, when a credit evaluation system uses staged or distinct components, the reasons for adverse action must come from the component the applicant actually failed (12 C.F.R. § 1002.9(b)(2), Supp. I, Comment 9(b)(2)-7). Downstream stages need not be executed once an application is denied on failed cash-flow criteria.

#### 2. Adverse Action Notice Reasons
Under 12 C.F.R. § 1002.9(a)(2)(i) and § 1002.9(b)(2), the written adverse action notice must disclose the specific principal reasons for the denial:
* **Required Reasons:** Disclose the actual cash-flow factors that caused the denial:
  1. Recurring negative month-end balances (e.g., "Recurring negative balance history").
  2. Recent nonsufficient-funds events (e.g., "Recent nonsufficient funds (NSF) activity").
* **Guardrails:**
  * Do not cite unreached stages (e.g., credit scores or bureau inquiries), passed stages (e.g., fraud verification), or state generically that the applicant "failed internal standards" or "failed a credit scoring system" (§ 1002.9(b)(2); Comments 9(b)(2)-2, 9(b)(2)-4, 9(b)(2)-7).
  * The notice need not describe *how* or *why* the factor adversely affected the applicant (Comment 9(b)(2)-3).
  * Disclosing more than four principal reasons is not likely to be helpful (Comment 9(b)(2)-1).

#### 3. Required Product Records
To substantiate compliance with § 1002.9, the product should log and retain:
* The completed application and the financial/banking data ingested for the cash-flow evaluation.
* Decision engine audit logs capturing the decision timestamp, the stopping stage, and the deterministic rule failures triggered.
* A copy of the written adverse action notice delivered, along with the date of transmission.

---

### Concrete Next Steps

* **Product & Engineering:**
  * Confirm the automated pipeline terminates immediately at the cash-flow failure without triggering downstream credit bureau calls.
  * Ensure the system transmits the adverse action notice within **30 days after receiving the completed application** (12 C.F.R. § 1002.9(a)(1)(i)).
  * Verify logging captures the specific inputs, stopping stage, and generated notice output.

* **Notice Content:**
  * Include mandatory statutory disclosures under § 1002.9(a)(2) and (b)(1): statement of action taken, creditor name and address, the ECOA non-discrimination statement, and the appropriate federal enforcement agency name and address.
  * Map the cash-flow failure codes to clear, specific reason text.

* **Counsel Review:**
  * Review reason-code mapping to confirm customer-facing descriptions accurately characterize the cash-flow algorithms actually evaluated.
  * Confirm the notice template contains the required ECOA statutory language and correct supervisory agency information.

*(Prepared for internal product counsel review; does not constitute legal advice to an end user.)*