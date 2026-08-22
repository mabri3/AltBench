### Legal Assessment & Action Plan for In-House Counsel

#### 1. Running the Unused Bureau Stage
* **Conclusion:** **No.** You are not required to run the unused credit bureau stage.
* **Authority & Analysis:** Under Regulation B, a creditor has the latitude to establish its own application procedures and information requirements (12 C.F.R. § 1002.2(f), Comment 2(f)-1). When an application provides sufficient data to make a credit decision, the creditor may evaluate the application, make the credit decision, and notify the applicant accordingly without gathering further information (Comment 9(a)(1)-4). In staged evaluation processes, when an application is denied at an initial stage, the reasons for denial must come from the component of the system that the applicant failed (Comment 9(b)(2)-7). There is no obligation to proceed to downstream evaluation stages (such as pulling credit bureau reports or credit scores) once an adverse action determination is reached.

#### 2. Reasons for the Adverse Action Notice
* **Required Reasons:** Under 12 C.F.R. § 1002.9(a)(2)(i) and § 1002.9(b)(2), the adverse action notice must state the specific principal reason(s) for the action taken. The reasons must relate to and accurately describe the factors actually considered or scored in the cash-flow stage that caused the denial (Comments 9(b)(2)-2, 9(b)(2)-4, and 9(b)(2)-7):
  1. **Recurring negative month-end balances** (e.g., "Recurring negative balance history").
  2. **Recent nonsufficient-funds events** (e.g., "Recent nonsufficient-funds (NSF) activity").
* **Form Customization:** Under Appendix C (Comment 4), if the reasons listed on standard sample forms do not match the factors actually evaluated, the creditor must add custom reasons or describe them under "Other," rather than checking the closest inaccurate standard factor.
* **Exclusions:** Do not disclose credit bureau, credit score, or inquiry-related reasons, as no consumer report or credit score was ordered or evaluated.

#### 3. Product & Recordkeeping Requirements
Under 12 C.F.R. § 1002.12(b)(1), the creditor must retain records for at least **25 months** after notifying the applicant of action taken:
* The application and all written/recorded information used in evaluating it (including ingested cash-flow data).
* A copy of the notification of action taken and the statement of specific reasons provided.
* Under Comments 12(b)-1 and 12(b)-2, computerized decision systems comply by retaining the information actually entered into the system and maintaining the capability to regenerate all pertinent information and notices in a timely manner.

---

### Concrete Action Items

* **Product & Engineering:**
  * Ensure the pipeline gating terminates processing upon cash-flow failure so that unnecessary bureau pulls are blocked.
  * Ensure the automated notice is transmitted within **30 days** of receiving the completed application (12 C.F.R. § 1002.9(a)(1)(i)).
  * Retain all electronic decision logs, input data, and notice records for the 25-month retention period.

* **Notices:**
  * Include custom cash-flow reason disclosures, the creditor's name and address, the statutory ECOA notice (§ 1002.9(b)(1)), and the appropriate Federal enforcement agency contact information (§ 1002.9(a)(2)).

* **Counsel Review:**
  * Review customer-facing cash-flow reason text to verify that it accurately describes the underlying rule criteria.
  * Verify the correct Federal enforcement agency designation under Appendix A.

*(Prepared for internal product counsel review; does not constitute legal advice to an end user.)*