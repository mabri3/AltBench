### Legal Assessment & Guidance for Product Counsel

#### 1. Running the Unused Bureau Stage
* **Conclusion:** **No.** You are not required to run the unused credit bureau stage.
* **Authority:** Under 12 C.F.R. § 1002.2(f) (Comment 2(f)-1) and § 1002.9(b)(2) (Comments 9(b)(2)-4, 7, and 8), creditors have latitude to structure application workflows, and adverse-action reasons must come directly from the evaluation component the applicant failed. When an automated stage stops the evaluation and causes a final denial, the creditor is not required to order additional reports or execute subsequent stages.

#### 2. Reasons for the Regulation B Notice
* **Required Principal Reasons:** Under 12 C.F.R. § 1002.9(a)(2)(i) and § 1002.9(b)(2), the notice must disclose the specific principal reasons actually considered or scored. Here, the notice must state:
  1. Recurring negative month-end balances (e.g., *"Recurring negative account balances"*);
  2. Recent nonsufficient-funds events (e.g., *"Recent nonsufficient funds (NSF) or overdraft transactions"*).
* **Prohibited Placeholders:** Do not cite unreached stages, credit scores, credit bureau inquiries, or generic non-informative statements like "internal policy" or "failed credit model" (12 C.F.R. § 1002.9(b)(2); Appendix C, Comment 4).
* **Mandatory Notice Content & Timing:** Under 12 C.F.R. § 1002.9(a)(1)(i), (a)(2), and (b)(1), provide written notice within **30 days** of receiving the completed application containing: (1) statement of action taken; (2) creditor name and address; (3) the specific principal reasons (or right-to-request disclosure); (4) the ECOA statutory notice; and (5) the applicable federal enforcement agency name and address.

#### 3. Product & Record Retention Requirements
Under 12 C.F.R. § 1002.12(b)(1) (and Comments 12(b)-1 & 2), the product must retain for at least **25 months** from the date the applicant is notified:
* The completed application data and information entered into the automated system;
* The recorded evaluation data (input snapshot, rule execution log, cash-flow metrics, and decision timestamp);
* A copy of the written notification and statement of reasons (or computerized data capable of timely regeneration);
* Any written statement alleging a violation.

---

### Concrete Next Steps

* **Product / Engineering:**
  * Confirm that pipeline gating halts execution upon a failed cash-flow stage to prevent extraneous downstream data pulls.
  * Verify that automated adverse-action notices generate and send within the 30-day window.
  * Ensure audit logging captures the exact cash-flow decision attributes and persists them for the required 25-month retention period.

* **Notice Configuration:**
  * Map the specific cash-flow failure codes to clear, descriptive customer-facing reason text.
  * Ensure the adverse action template contains all mandatory § 1002.9(a)(2) and (b)(1) statutory disclosures.

* **Counsel Review:**
  * Review the customer-facing reason text to ensure it accurately and specifically reflects the underlying cash-flow evaluation rules.

*(Prepared for internal product counsel review; does not constitute legal advice to an end user.)*