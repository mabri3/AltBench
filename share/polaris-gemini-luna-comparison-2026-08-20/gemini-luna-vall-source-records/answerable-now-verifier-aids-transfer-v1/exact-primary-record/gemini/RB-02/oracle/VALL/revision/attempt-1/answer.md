### Legal Assessment & Action Plan

#### 1. Running the Unused Bureau Stage
**No.** You are not required to run the unused credit bureau stage. Under Regulation B, when an application fails an evaluation stage that provides sufficient data for a credit decision, the creditor may deny the application without evaluating subsequent components (12 C.F.R. Supp. I to Part 1002, Paragraph 9(a)(1), Comment 4; Paragraph 9(b)(2), Comment 7).

#### 2. Reasons for the Regulation B Notice
Under 12 C.F.R. § 1002.9(a)(2) and § 1002.9(b)(2), written notice must be provided within **30 days** of receiving the completed application (§ 1002.9(a)(1)(i)) and must include:
* **Actual Specific Principal Reasons:** Reasons must accurately describe the factors actually considered or scored in the failed component (Supp. I, Paragraph 9(b)(2), Comments 2, 4, 7, and 8):
  1. *Recurring negative month-end balances*
  2. *Recent nonsufficient-funds (NSF) events*
* **Prohibited Content:** Do not cite unreached stages, credit scores, or bureau factors. Merely stating that the applicant failed internal standards or did not achieve a qualifying score is insufficient (§ 1002.9(b)(2)).
* **Required Disclosures:** Creditor name and address, action taken, the ECOA notice (§ 1002.9(b)(1)), federal enforcement agency contact details, and either the specific reasons or the complete right-to-request disclosure (§ 1002.9(a)(2)(ii)).

#### 3. Product & Decision Recording
To document compliance with § 1002.9, the product should record:
* Ingested application and cash-flow data snapshots.
* Decision engine audit logs verifying that the denial occurred at the cash-flow stage, capturing the specific triggered rules and timestamps.
* A copy of the delivered written adverse action notice and proof/date of delivery.
*(Note: Broad record retention mandates under 12 C.F.R. § 1002.12 are outside the provided § 1002.9 excerpt set).*

---

### Concrete Next Steps

* **Product / Engineering:**
  * Ensure pipeline gating terminates the workflow upon cash-flow failure, preventing unnecessary bureau calls.
  * Validate that automated adverse action notices trigger within the 30-day post-completion statutory window.
  * Store decision logs and notice copies tied deterministically to the cash-flow rule results.
* **Notices:**
  * Map cash-flow failure codes to clear, specific reason text describing negative month-end balances and NSF events.
  * Confirm inclusion of the ECOA notice text and federal regulator information.
* **Counsel Review:**
  * Review customer-facing notice phrasing to ensure it accurately characterizes the cash-flow logic.
  * Verify the appropriate federal regulatory agency information for your institution.

*(Prepared for internal product counsel; does not constitute legal advice to an end user.)*