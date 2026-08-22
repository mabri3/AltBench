### 1. May We Close the File?
**No.** You cannot simply close the file based on the prior email. Under 12 CFR § 1002.9(c)(1), when an application lacks applicant-provided data needed for a credit decision, a creditor must either provide a compliant written Notice of Incompleteness (NOI) or take adverse action. 

The prior email was legally deficient under § 1002.9(c)(2) because it failed to:
1. Specify the exact information needed (the recent pay stub);
2. Designate a reasonable period of time to respond; and
3. Inform the applicant that failure to provide the information will result in no further consideration.

---

### 2. Compliant Options & Timing

* **Option 1: Send a Compliant Written Notice of Incompleteness (§ 1002.9(c)(2))**
  * **Requirements:** Send a written notice specifying the pay stub, designating a reasonable deadline (e.g., 10–30 days), and explicitly warning that the application will receive no further consideration if the document is not provided.
  * **Timing & Outcome:** If the applicant fails to provide the pay stub within the designated time period, the creditor has no further obligation under § 1002.9 and may close the file. If the applicant timely provides it, the application is complete, and the creditor must evaluate the request and notify the applicant within 30 days of receipt (§ 1002.9(a)(1)(i)).

* **Option 2: Issue an Adverse Action Notice (§ 1002.9(a)(1)(ii), (c)(1)(i))**
  * **Requirements:** Deny the application citing incompleteness as the principal reason (Comment 9(a)(1)-3). The written notice must include the statement of action taken, creditor name/address, ECOA notice (§ 1002.9(b)(1)), federal enforcement agency address, and either the specific reason or the right-to-request disclosure (§ 1002.9(a)(2)).
  * **Timing:** Must notify the applicant within 30 days after receiving the incomplete application (§ 1002.9(c)(1)(i)) or within 30 days after taking adverse action (§ 1002.9(a)(1)(ii)).

---

### 3. Impact if the Missing Item Were a Consumer Report
**Yes, the analysis changes substantially:**
* **Duty of Diligence:** Under 12 CFR § 1002.2(f) and Comment 2(f)-6, the creditor must exercise reasonable diligence to obtain third-party information it normally obtains itself (such as a credit report) promptly.
* **No NOI for Creditor Data:** The § 1002.9(c) NOI process applies only to information the *applicant* can provide. The creditor cannot shift its duty to the applicant or close the file for applicant incompleteness.
* **Actual Reasons Required:** If the creditor obtains the report and denies on credit criteria, or has sufficient data to decide otherwise, it cannot cite "incompleteness" (Comment 9(a)(1)-4). It must disclose actual specific principal reasons and provide mandatory FCRA adverse action disclosures (Comment 9(b)(2)-9).

---

### 4. Concrete Next Steps
* **Notices:** Immediately send a compliant written NOI specifying the required pay stub, an explicit response deadline, and the "no further consideration" warning.
* **Product/Engineering:** Configure automated messaging to enumerate missing applicant artifacts, assign date-certain response deadlines, and block silent backend file closures without an expired NOI or logged adverse action.
* **Counsel Review:** Audit incomplete application communications and ensure system rules distinguish creditor-obtained data from applicant-provided documentation.