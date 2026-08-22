### 1. Executive Summary & Direct Answers

* **May you simply close the file?** **No.** Under Equal Credit Opportunity Act (ECOA) / Regulation B (12 C.F.R. § 1002.9(c)), you cannot administratively close the file without further notice based solely on your prior email. The email failed to meet the statutory content requirements for a Notice of Incompleteness.
* **What compliant options and timing apply?** You must pursue one of two statutory paths:
  1. **Send a compliant written Notice of Incompleteness** under 12 C.F.R. § 1002.9(c)(2) (if within 30 days of receiving the application, or as a fresh cure), giving a specific list of needed items, a reasonable deadline, and warning that the file will receive no further consideration. If the applicant fails to respond within the deadline, you have no further notice obligation and may close the file.
  2. **Deny the application for incompleteness and send an Adverse Action Notice (AAN)** under 12 C.F.R. § 1002.9(a)(1)(ii) and § 1002.9(a)(2), stating "incomplete application" as the specific reason. The notice is due within 30 days after taking adverse action.
* **Would the answer change if the missing item were a consumer report you normally obtain?** **Yes.** Under 12 C.F.R. § 1002.2(f) and Official Interpretation 2(f)-6, the creditor has an affirmative duty to exercise *reasonable diligence* to obtain third-party reports it regularly considers. The creditor cannot shift its own gathering burden to the applicant, nor can it issue a § 1002.9(c)(2) Notice of Incompleteness or deny for "applicant incompleteness" for a report the creditor is expected to procure itself.

---

### 2. Legal Analysis

#### A. Deficiency of the Initial Email Notice
Under 12 C.F.R. § 1002.9(c)(2), a written Notice of Incompleteness must contain three mandatory elements:
1. **Specific information needed:** It must specifically identify the missing documentation (e.g., "recent pay stub").
2. **Designated timeframe:** It must provide a reasonable period of time for the applicant to provide the information.
3. **Closure warning:** It must expressly warn that failure to provide the requested information within the designated time will result in no further consideration being given to the application.

Your email ("Upload the remaining documents") omitted all three requirements. Consequently, it operates at best as an informal oral/written request for information (see 12 C.F.R. § 1002.9(c)(3) & Comment 9(c)(3)-1), which leaves the creditor's § 1002.9 notice obligations fully active.

#### B. Permissible Notification Paths & Timing Rules
When an application is incomplete regarding information the applicant must provide and the creditor lacks sufficient data for a credit decision, 12 C.F.R. § 1002.9(c)(1) and Official Interpretation 9(a)(1)-3 offer two alternatives:

1. **Option 1: Formal Notice of Incompleteness (12 C.F.R. § 1002.9(c)(2))**
   * **Timing:** Must be sent within 30 days of receiving the incomplete application (12 C.F.R. § 1002.9(c)(1)).
   * **Effect:** If the applicant fails to provide the pay stub within the specified reasonable period, the creditor has no further obligation under § 1002.9, and the file may be closed with no additional adverse action notice. If the applicant supplies the pay stub within the period, the application becomes complete, triggering the 30-day decision/notification clock under § 1002.9(a)(1)(i).
2. **Option 2: Adverse Action Notice for Incompleteness (12 C.F.R. § 1002.9(a)(1)(ii), (a)(2))**
   * **Timing:** The notice must be provided within 30 days after taking adverse action on the incomplete application.
   * **Reason disclosure:** Because the missing information was requested from the applicant and actually prevents a credit decision, "incomplete application" / "failure to provide requested income verification" is permissible as the specific principal reason (12 C.F.R. § 1002.9(b)(2); Official Interpretation 9(a)(1)-3).
   * **Mandatory content:** Must include the action taken, creditor name/address, ECOA non-discrimination statement (§ 1002.9(b)(1)), the appropriate federal regulatory agency address (Appendix A), and either the specific principal reasons or disclosure of the right to request reasons (§ 1002.9(a)(2)(ii)).

#### C. Creditor-Obtained Third-Party Information (Consumer Reports)
* **Duty of Diligence:** Under 12 C.F.R. § 1002.2(f) and Official Interpretation 2(f)-6, a completed application includes all information the creditor regularly obtains and considers. The creditor must act with "reasonable diligence" to collect third-party information (such as pulling consumer credit reports promptly upon receipt).
* **Incompleteness Scope:** 12 C.F.R. § 1002.9(c) and Comment 9(a)(1)-3 apply to matters that *an applicant can complete/provide*. If a credit bureau report is delayed or unavailable, the creditor cannot treat the applicant as being at fault or deny the application as "incomplete" without first exercising reasonable diligence to obtain the report.

---

### 3. Key Assumptions & Focused Issue

* **Assumption:** The credit request is for consumer credit subject to general Regulation B requirements (not business credit under § 1002.9(a)(3)), the creditor has made no credit decision on existing data, and electronic notices meet applicable E-SIGN / delivery requirements.

---

### 4. Concrete Next Steps

#### Product & Notice Remediation
1. **Select Remediation Track:**
   * *If the product wants to give the applicant a second chance:* Immediately generate and send a compliant § 1002.9(c)(2) Notice of Incompleteness specifying the exact pay stub required, providing a defined window (e.g., 14–30 days), and including the explicit warning that the application will receive no further consideration if not received.
   * *If the product wants to terminate the pipeline now:* Formally record adverse action (denial) based on incompleteness and issue a full § 1002.9(a)(2) Adverse Action Notice within 30 days of that action.
2. **Template Hardening:** Update automated document-request email triggers so that any message intended to trigger file closure incorporates the mandatory § 1002.9(c)(2) elements (specific document name, fixed deadline date, and non-consideration warning).

#### Counsel Review
1. Review the electronic delivery process and timestamp logs to confirm whether the 30-day receipt clock for Option 1 is still open or if Option 2 (Adverse Action Notice) is the cleaner risk-mitigation path.
2. Audit third-party data integration pipelines to ensure bureau pull errors trigger internal retries rather than applicant-incompleteness workflows.

*(Note: This analysis is provided for internal product counsel guidance and does not constitute legal advice to end users or a substitute for final counsel review.)*