### Legal Assessment & Action Plan

#### 1. Running the Unused Bureau Stage
* **Conclusion:** **No.** You are not required to run the unused credit bureau stage.
* **Authority:** Under 12 C.F.R. § 1002.9(a)(1)(i) and Official Staff Commentary (Comment 9(b)(2)-7), adverse action may be taken as soon as an application fails a substantive evaluation stage. In staged evaluation systems, reasons must come from the component the applicant failed. A creditor is not required to execute subsequent stages or order credit reports once the credit decision has been made.

#### 2. Adverse Action Notice Reasons
* **Required Disclosures:** Under 12 C.F.R. § 1002.9(a)(2)(i) and § 1002.9(b)(2), the notice must disclose the specific principal reason(s) for the adverse action. Disclosed reasons must relate to and accurately describe the factors actually considered or scored (Comments 9(b)(2)-2 and 9(b)(2)-4). Here, the notice must state:
  1. **Recurring negative month-end balances** (e.g., "Recurring negative balance history").
  2. **Recent nonsufficient-funds (NSF) events** (e.g., "Recent nonsufficient funds (NSF) transactions").
* **Guardrails:** Do not cite unreached stages, credit scores, or credit bureau factors (Comment 9(b)(2)-7). Stating that the applicant failed an internal policy, rule threshold, or scoring minimum is insufficient under § 1002.9(b)(2).

#### 3. Notice Content and Timing
* **Timing:** Deliver the written notice within **30 days** of receiving the completed application (12 C.F.R. § 1002.9(a)(1)(i)).
* **Mandatory Notice Content (§ 1002.9(a)(2), (b)(1)):**
  * Statement of action taken;
  * Creditor name and address;
  * ECOA statutory nondiscrimination notice (§ 1002.9(b)(1));
  * Name and address of the administering federal regulatory agency; and
  * The statement of specific principal reasons (or the statutory right-to-request disclosure under § 1002.9(a)(2)(ii)).

#### 4. Product Recordkeeping
To substantiate compliance with § 1002.9, the product record should capture:
* The ingested application data and specific cash-flow transaction inputs evaluated.
* Decision engine logs recording the rule evaluation, failure timestamps, and pipeline termination prior to the bureau stage.
* A copy of the delivered written adverse action notice, recipient address, and timestamp.

---

### Concrete Next Steps

* **Product / Engineering:**
  * Ensure automated pipeline gating halts downstream calls upon cash-flow failure, avoiding unnecessary bureau calls.
  * Enforce the 30-day notice dispatch timer upon application completion.
  * Persist audit logs of input snapshots, decision logic, and notice transmission.

* **Notice Configuration:**
  * Map the specific cash-flow failure codes to clear, descriptive text on the notice template.
  * Verify inclusion of required ECOA text and federal regulator information.

* **Counsel Review:**
  * Review customer-facing reason mappings to confirm they accurately describe the algorithmic cash-flow rules.
  * Verify electronic delivery workflows comply with applicable electronic disclosure standards.

*(Prepared for internal product counsel review; does not substitute for formal legal advice.)*