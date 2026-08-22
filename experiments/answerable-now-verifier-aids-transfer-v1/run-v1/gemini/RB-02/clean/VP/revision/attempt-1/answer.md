### 1. Unused Bureau Stage
**No.** Regulation B does not require running the planned bureau stage. Under 12 C.F.R. § 1002.9 and Official Staff Commentary (Comments 9(a)(1)-4 and 9(b)(2)-7), when an application is evaluated through sequential components and fails a substantive underwriting stage, the creditor may take adverse action without ordering or evaluating downstream reports or credit scores.

### 2. Adverse Action Notice Reasons
Under 12 C.F.R. § 1002.9(a)(2)(i) and § 1002.9(b)(2):
* **Mandatory Reasons:** The statement of specific reasons must indicate the principal factors actually considered or scored in the failed cash-flow stage (Comments 9(b)(2)-2, 9(b)(2)-4, and 9(b)(2)-7). Disclose:
  1. **Recurring negative month-end balances** (e.g., "Recurring negative balance history").
  2. **Recent nonsufficient-funds (NSF) events** (e.g., "Recent nonsufficient funds or overdraft activity").
* **Prohibitions:** Do not include reasons, scores, or placeholders relating to unreached stages (such as credit bureau history or credit score) because they were not scored or considered (Comment 9(b)(2)-4). Stating that the applicant failed internal standards is insufficient (§ 1002.9(b)(2)).
* **Notice Content & Timing:** The adverse action notice must be in writing (§ 1002.9(a)(2)) and sent within **30 days** after receiving the completed application (§ 1002.9(a)(1)(i)). It must contain:
  - Statement of action taken;
  - Creditor name and address;
  - Statutory ECOA notice (§ 1002.9(b)(1));
  - Name and address of the applicable federal enforcement agency; and
  - The statement of specific principal reasons (or disclosure of the right to request reasons within 60 days). Modified custom reason descriptions may be used per Appendix C, Paragraph 4.

### 3. Record Retention Requirements
Under 12 C.F.R. § 1002.12(b)(1), the product must retain for at least **25 months** from the date of notifying the applicant of action taken:
* The application and all written or recorded information used in evaluating it (retaining the data items entered into the mechanized system satisfies this requirement per Comment 12(b)-2).
* A copy of the written notification of action taken and the statement of specific reasons (or computerized data capable of timely regeneration per Comment 12(b)-1).
* Any written statement submitted by the applicant alleging a violation (§ 1002.12(b)(1)(iii)).

---

### Concrete Next Steps
* **Product / Engineering:**
  * Ensure automated pipeline gating immediately terminates processing upon cash-flow failure, preventing downstream bureau pulls.
  * Ensure the notification pipeline dispatches the adverse action notice within 30 days of completed application receipt.
  * Log entered cash-flow inputs, decision timestamps, rule evaluation outputs, and generated notices to the 25-month retention repository.
* **Notice Implementation:**
  * Configure the notice template to map cash-flow rule triggers directly to clear, accurate factor descriptions (Appendix C, Paragraph 4).
  * Include required ECOA statutory language (§ 1002.9(b)(1)) and the relevant federal supervisory agency contact details.
* **Counsel Review:**
  * Review the text mapping for cash-flow denial codes to ensure customer-facing descriptions accurately reflect the underlying algorithmic factors.
  * Confirm that record retention systems allow full regeneration of notices and input data during the 25-month statutory window.

*(Prepared for internal product counsel review; does not constitute legal advice to an end user.)*