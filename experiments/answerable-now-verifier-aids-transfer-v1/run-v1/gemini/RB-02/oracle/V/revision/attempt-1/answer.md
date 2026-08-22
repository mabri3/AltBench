### Assessment & Action Plan

#### 1. Running the Unused Bureau Stage
* **Conclusion:** **No.** The product is not required to run the unused credit bureau stage.
* **Authority:** Under 12 C.F.R. § 1002.9(a)(1) Supp. I, Comment 4, when an application has sufficient data for a credit decision, the creditor may evaluate it, make the decision, and notify the applicant accordingly. Additionally, under Comment 9(b)(2)-7 (combined/staged evaluation systems), the reasons for denial must come from the component of the system that the applicant failed. Once an application fails the automated cash-flow stage, there is no obligation to proceed to downstream bureau evaluation.

#### 2. Adverse Action Notice Reasons
* **Required Reasons:** Under 12 C.F.R. § 1002.9(a)(2)(i) and § 1002.9(b)(2), the adverse action notice must state the specific principal reasons for the denial. Because the denial occurred at the cash-flow stage, reasons must relate only to factors actually evaluated (Comments 9(b)(2)-2, 9(b)(2)-4, and 9(b)(2)-8):
  1. **Recurring negative month-end balances**
  2. **Recent nonsufficient-funds (NSF) events**
* **Guardrail:** Do not disclose reasons or placeholders relating to unreached stages (e.g., credit bureau inquiries, credit scores) or generic internal standards (§ 1002.9(b)(2) and Comment 9(b)(2)-7).

#### 3. Required Notice Content & Timing
* **Timing:** Deliver written notification within **30 days** of receiving the completed application (12 C.F.R. § 1002.9(a)(1)(i)).
* **Mandatory Notice Content (12 C.F.R. § 1002.9(a)(2), (b)(1)):**
  * Statement of action taken (denial).
  * Name and address of the creditor.
  * Statement of specific principal reasons (or disclosure of applicant's right to receive them within 30 days of request).
  * ECOA anti-discrimination notice (§ 1002.9(b)(1)).
  * Name and address of the applicable federal regulatory agency.

#### 4. Product & System Recording
Under § 1002.9(a)(2) and (b)(2), product logging must establish the factual basis for the decision:
* Ingest snapshot and transaction logs demonstrating the negative month-end balances and NSF events.
* Decision engine execution logs capturing the triggered cash-flow failure rule, timestamp, and confirmation that execution halted prior to the bureau stage.
* Record of the written adverse action notice generated and delivered, including delivery date.

---

### Concrete Next Steps

* **Product / Engineering:**
  * Verify pipeline gating immediately terminates evaluation upon cash-flow failure, preventing unnecessary downstream credit bureau API calls.
  * Map cash-flow failure rules directly to specific, customer-facing reason text on the adverse action notice template.
  * Log timestamps to verify delivery within the 30-day window from application completion.

* **Legal / Compliance Review:**
  * Review reason-code mapping to confirm customer-facing descriptions accurately characterize the cash-flow metrics without exceeding 4 reasons (Comment 9(b)(2)-1).
  * Verify the notice template contains the required statutory ECOA statement and current federal administrative agency details.

*(Prepared for internal product counsel review; does not constitute legal advice to an end user.)*