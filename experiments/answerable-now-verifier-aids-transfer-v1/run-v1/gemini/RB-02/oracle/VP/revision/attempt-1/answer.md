### 1. Unused Bureau Stage
**No.** The product is not required to run the unused bureau stage. Under Regulation B (12 C.F.R. Part 1002, Supp. I, Comment 9(b)(2)-7 and Comment 9(b)(2)-8), when a credit decision is made based on a failed component in a staged evaluation, the adverse action reasons must derive solely from the component the applicant failed. A creditor is not required to proceed with subsequent stages (such as pulling credit bureau reports or scoring) once an application has been denied at an automated stage.

### 2. Reasons Belonging in the Regulation B Notice
Under 12 C.F.R. § 1002.9(a)(2)(i) and § 1002.9(b)(2), the adverse action notice must state the specific principal reasons for the action taken:
* **Required Specific Reasons:**
  1. Recurring negative month-end balances.
  2. Recent nonsufficient-funds (NSF) events.
* **Prohibited Disclosures:** Do not disclose reasons related to unreached stages (e.g., credit bureau history, inquiries, or credit scores). Under Comments 9(b)(2)-2 and 9(b)(2)-4, disclosed reasons must relate only to factors actually considered or scored. Blanket statements that the applicant "failed internal policy" or "failed internal scoring" are legally insufficient (§ 1002.9(b)(2)).
* **Mandatory Notice Content (§ 1002.9(a)(2), (b)(1)):** The written notification must contain:
  * A statement of action taken.
  * Creditor name and address.
  * The statutory ECOA notice (§ 1002.9(b)(1)).
  * The name and address of the creditor's federal administrative oversight agency.
  * The statement of specific reasons (or disclosure of the right to request reasons within 60 days under § 1002.9(a)(2)(ii)).

### 3. Product & Recordkeeping Controls
To substantiate compliance under § 1002.9, the product must record and maintain:
* Application receipt date and completion timestamp to verify compliance with the **30-day notice deadline** (§ 1002.9(a)(1)(i), Comment 9(a)(1)-1).
* Automated decision engine logs capturing the stage where evaluation stopped (cash-flow stage) and the raw data points triggering the failure.
* The exact factor-to-reason mapping that generated the customer-facing reason language.
* A copy of the delivered adverse action notice with delivery timestamp.
*(Note: General 25-month record retention rules under § 1002.12 are outside the supplied text).*

---

### Concrete Next Steps
* **Product / Engineering:**
  * Ensure pipeline logic terminates at the cash-flow denial, halting downstream bureau API calls.
  * Configure automated notice dispatch to deliver within 30 days of completed application receipt.
  * Log the deterministic decision state, input snapshots, and delivery records.
* **Notice Implementation:**
  * Directly map cash-flow failure codes to specific, plain-language text (e.g., "Recurring negative month-end balances", "Recent nonsufficient funds (NSF) transactions").
  * Verify all statutory elements (§ 1002.9(a)(2), (b)(1)) are populated.
* **Counsel Review:**
  * Validate that reason-code descriptions accurately describe the automated cash-flow rules.

*(Prepared for internal product counsel review; not legal advice to an end user.)*