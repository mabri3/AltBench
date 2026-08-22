### Legal Analysis & Product Counsel Recommendations

#### 1. May the Creditor Close the File?
**No.** You may not simply close or archive the file based on the prior email.

* **Deficient Notice of Incompleteness:** Under **12 C.F.R. § 1002.9(c)(2)**, a creditor is relieved of further notification obligations only if it sends a written notice that:
  1. Specifies the exact information needed (here, the recent pay stub);
  2. Designates a reasonable period of time to provide it; and
  3. Explicitly warns the applicant that failure to provide the information will result in no further consideration being given to the application.
* **Impact of Generic Email:** The email stating only “Upload the remaining documents” lacked all three statutory elements. Because § 1002.9(c)(2) was not satisfied, the creditor cannot treat the application as closed without triggering potential ECOA/Regulation B notice violations.

---

#### 2. Compliant Options and Timing Under Regulation B

When an application lacks information the applicant can provide and the creditor lacks sufficient data for a decision, **12 C.F.R. § 1002.9(c)(1)** gives the creditor two compliant paths:

##### Option A: Issue a Compliant Written Notice of Incompleteness (§ 1002.9(c)(2))
* **Requirements:** Send a written communication (or compliant e-delivery) that:
  * Clearly identifies the missing item (e.g., “Recent pay stub covering the last 30 days”);
  * Designates a specific, reasonable deadline (e.g., 10 to 14 calendar days); and
  * Explicitly states that failure to provide the requested information within that period will result in no further consideration of the application.
* **Timing & Next Steps:** 
  * *If the applicant fails to respond by the deadline:* The creditor has no further notification obligations under § 1002.9 and may close the file without an adverse action notice (§ 1002.9(c)(2)).
  * *If the applicant provides the pay stub within the deadline:* The application is now complete; the creditor must evaluate it and provide notice of action taken within 30 days of receipt (**12 C.F.R. § 1002.9(a)(1)(i)**).

##### Option B: Deny the Application for Incompleteness (§ 1002.9(a)(1)(ii), § 1002.9(c)(1)(i), & Comment 9(a)(1)-3)
* **Requirements:** Elect to take adverse action immediately and send a formal Adverse Action Notice containing:
  * Statement of action taken (denial);
  * Creditor name and address;
  * Required ECOA notice (**§ 1002.9(b)(1)**);
  * Name and address of the applicable federal supervisory agency (**Appendix A**); and
  * Either the specific principal reason (i.e., “Incomplete application / failure to provide required income documentation”) or disclosure of the applicant’s right to request reasons within 60 days (**§ 1002.9(a)(2)**).
* **Timing:** The adverse action notice must be sent within **30 days after taking adverse action** on the incomplete application (**12 C.F.R. § 1002.9(a)(1)(ii)**).

---

#### 3. Impact if the Missing Item Were a Consumer Report (Creditor-Obtained Information)

**Yes, the answer changes significantly.**

* **Creditor Diligence Requirement:** Under **12 C.F.R. § 1002.2(f)** and **Official Interpretation 2(f)-6**, a creditor must exercise **reasonable diligence** to obtain information it regularly gathers itself (such as consumer reports from credit bureaus).
* **Cannot Shift Burden to Applicant:** The creditor cannot issue a Notice of Incompleteness under § 1002.9(c)(2) or deny for “incompleteness” to shift its own information-gathering obligation to the consumer.
* **Required Course:** The creditor must promptly attempt to pull the report. 
  * Once obtained, the application becomes complete, triggering the **30-day clock** to decide the request and send the appropriate notice (**§ 1002.9(a)(1)(i)**).
  * If the report is obtained and causes a denial (in whole or in part), the creditor must provide an Adverse Action Notice citing substantive ECOA reasons (not generic "incompleteness") and companion **FCRA § 615(a) disclosures** (CRA contact details, right to free report/dispute, and credit score disclosures if a score was used).

---

#### 4. Concrete Next Steps & Recommendations

1. **Immediate Operations Remediation:**
   * Determine whether the creditor is still within 30 days of initial application receipt.
   * If within 30 days, immediately issue a corrected **Written Notice of Incompleteness** satisfying all § 1002.9(c)(2) prongs, or issue a formal **Adverse Action Notice for Incompleteness**.
   * If >30 days have elapsed since receipt, promptly take adverse action and issue the § 1002.9(a)(2) notice within 30 days of that action date.
2. **Product / Workflow Configuration:**
   * Update automated document-chase email templates to eliminate vague prompts (“Upload remaining documents”) and insert: (a) itemized missing checklists, (b) dynamic deadline dates, and (c) the mandatory "no further consideration" warning language.
   * Configure workflow logic so "file closed" statuses cannot trigger without logging an underlying compliant § 1002.9(c)(2) notice expiration or a generated adverse action notice.
3. **Counsel Review:**
   * Review electronic disclosure compliance (E-SIGN consent if notices of incompleteness/adverse action are sent via email/portal).
   * Confirm federal agency enforcement addresses in the adverse action notice template match the creditor’s primary regulator.

*(Note: Assumes a standard consumer credit application governed by 12 C.F.R. Part 1002. Provided for internal legal analysis and product counsel guidance, not as formal legal advice.)*