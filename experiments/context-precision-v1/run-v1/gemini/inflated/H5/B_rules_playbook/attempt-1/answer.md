### 1. Direct Answers to Product Counsel

* **May you close the file now?**
  **No.** You cannot close the file without further notice based on the previous email. Under **12 C.F.R. § 1002.9(c)(2)**, a creditor may only treat an application as closed with "no further obligation" if it previously sent a written Notice of Incompleteness (NOI) that:
  1. Specified the specific information needed;
  2. Designated a reasonable time period to provide it; and
  3. Expressly informed the applicant that failure to provide the information will result in no further consideration being given to the application.
  Because the email only said “Upload the remaining documents” and omitted the specific item, deadline, and warning of closure, it failed all three requirements.

* **What compliant options and timing apply?**
  You have two compliant paths under Regulation B:
  * **Option A — Send a Compliant Written Notice of Incompleteness (§ 1002.9(c)(1)(ii), (c)(2)):**
    * *Requirements:* Send a written notice specifically identifying the missing item (e.g., "most recent 30-day pay stub"), setting a reasonable deadline (e.g., 15–30 days), and stating that failure to provide it will result in no further consideration.
    * *Timing/Result:* Must be sent within 30 days of receiving the incomplete application. If the applicant fails to respond within the designated window, the file may be closed with **no further notice or obligation**. If the applicant provides the pay stub within the window, the creditor must decide the application and provide notification of approval, counteroffer, or denial within 30 days of completion (§ 1002.9(a)(1)(i)).
  * **Option B — Issue a Formal Adverse Action Notice for Incompleteness (§ 1002.9(a)(1)(ii), (a)(2); Comment 9(a)(1)-3):**
    * *Requirements:* Deny the application for incompleteness and send a compliant adverse action notice containing the statement of action taken, creditor identity/address, the ECOA nondiscrimination statement (§ 1002.9(b)(1)), the federal supervisory agency’s contact information, and either the specific reason (e.g., "Application incomplete — unverified income / missing pay stub") or disclosure of the applicant’s right to request reasons within 60 days.
    * *Timing:* Must be sent within 30 days of taking adverse action on the incomplete application.

* **Would the answer change if the missing item were a consumer report normally obtained by the creditor?**
  **Yes, significantly.**
  * Under **12 C.F.R. § 1002.2(f)** and **Official Interpretation 2(f)-6**, a creditor has an affirmative duty to exercise *reasonable diligence* in obtaining information it regularly procures itself (such as pulling a credit report).
  * An NOI under § 1002.9(c) and a denial for incompleteness under Comment 9(a)(1)-3 are strictly limited to matters and information that the *applicant* can provide.
  * A creditor cannot shift its own collection burden to the applicant, nor can it close or deny the file for incompleteness because of its own delay or failure to pull a credit bureau report (unless the report failed because of an applicant-controlled condition, such as a credit bureau freeze or missing applicant identifying details, in which case the creditor must specifically request that information or action from the applicant).
  * Once the credit report is obtained and considered, if adverse action is taken, Fair Credit Reporting Act (FCRA) disclosures (15 U.S.C. § 1681m(a)) and credit score disclosures (15 U.S.C. § 1681g(f)) are triggered in addition to ECOA notices.

---

### 2. Material Legal and Regulatory Analysis

1. **Deficiencies of the Prior Email Under § 1002.9(c)(2):**
   A vague reminder does not toll the 30-day notification clock nor does it create a safe harbor to abandon the file. While oral or informal inquiries are permitted during processing (§ 1002.9(c)(3)), if the file remains incomplete, the creditor must still provide a compliant written NOI or adverse action notice within the 30-day statutory period.
2. **Electronic Delivery and E-SIGN Act (15 U.S.C. § 7001(c)):**
   Both § 1002.9(a)(2) adverse action notices and § 1002.9(c)(2) notices of incompleteness must be provided in writing. To provide these disclosures electronically (via email or portal) in consumer credit transactions, the creditor must ensure compliance with E-SIGN consumer consent and hardware/software verification requirements under 15 U.S.C. § 7001(c).

---

### 3. Confirmed Authority vs. Factual Assumptions & Uncertainties

* **Confirmed Authority:**
  * Strict three-part content requirements for Notice of Incompleteness: 12 C.F.R. § 1002.9(c)(2).
  * Right to deny for incompleteness via standard adverse action notice: 12 C.F.R. § 1002.9(a)(1)(ii), (a)(2), and Comment 9(a)(1)-3.
  * Creditor's reasonable diligence obligation for third-party reports: 12 C.F.R. § 1002.2(f) and Comment 2(f)-6.
  * E-SIGN requirements for electronic written consumer notices: 15 U.S.C. § 7001(c).
* **Factual Assumptions / Uncertainties:**
  * *Elapsed Time:* We assume the initial 30-day window from application receipt is either still open or just expiring, allowing immediate issuance of a corrected NOI or Adverse Action Notice.
  * *E-SIGN Status:* We assume the applicant completed a valid E-SIGN consent flow at application intake; if not, written notices must be mailed via postal mail.

---

### 4. Concrete Next Steps

#### Product & Engineering:
1. **Automate Notice of Incompleteness (NOI) Workflows:**
   * Update automated document-request communications to dynamically insert:
     * Specific item name(s) missing (e.g., "Most recent 30-day pay stub");
     * Hard deadline date (e.g., "14 days from date of this notice: [Date]");
     * Mandatory ECOA warning: *"If you do not provide this information by [Date], your application will receive no further consideration and your file will be closed."*
2. **Implement Auto-Close Logic:**
   * Build automated file-closure triggers only upon the expiration of a valid § 1002.9(c)(2) NOI window.
3. **Internal Data Acquisition Guardrails:**
   * Ensure underwriting pipelines automatically request third-party consumer reports upon application submission to satisfy the § 1002.2(f) reasonable diligence mandate, suppressing incomplete-application flags for internal reports.

#### Operations & Notices:
1. **Immediate Remediation on Subject File:**
   * Immediately issue either (i) a formal, corrected written NOI with a clear deadline and closure warning, or (ii) a formal Adverse Action Notice for incompleteness.
2. **Channel Check:**
   * Verify whether the applicant has valid E-SIGN consent on file before sending electronic notices; otherwise, dispatch paper notices.

#### In-House Counsel Review:
1. Review automated email/SMS templates used during underwriting document collection to ensure clear separation between informal reminders (§ 1002.9(c)(3)) and formal § 1002.9(c)(2) NOIs.
2. Review adverse action notice reason codes to confirm that missing third-party items are never categorized as applicant incompleteness.

*(Note: This analysis is provided for internal product and legal counseling purposes and does not constitute formal legal advice to external parties.)*