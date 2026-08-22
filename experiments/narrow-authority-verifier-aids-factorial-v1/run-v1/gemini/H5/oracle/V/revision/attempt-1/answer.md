### 1. May We Close the File?
**No.** You cannot simply close the file. Under 12 CFR § 1002.9(c)(1), when an application is incomplete regarding information the applicant must provide, the creditor must either send a compliant Notice of Incompleteness (NOI) or give notice of adverse action.

The prior email was legally deficient under 12 CFR § 1002.9(c)(2) because it failed to: (1) specify the required information (the pay stub), (2) designate a reasonable response period, and (3) inform the applicant that failure to provide it will result in no further consideration.

---

### 2. Compliant Options & Timing

* **Option 1: Issue a Compliant Written Notice of Incompleteness (12 CFR § 1002.9(c)(2))**
  * **Content:** Send a written notice specifying the missing pay stub, designating a reasonable response deadline, and explicitly stating that failure to provide the information will result in no further consideration.
  * **Outcome & Timing:** If the applicant fails to provide the pay stub within the designated time, the creditor has no further notification obligation and may close the file. If the applicant supplies the pay stub within the deadline, the creditor must decide the application and notify the applicant of approval, counteroffer, or denial within 30 days of receiving the completed application (12 CFR § 1002.9(a)(1)(i), (c)(2)).

* **Option 2: Deny for Incompleteness (12 CFR § 1002.9(a)(1)(ii), (a)(2); cmt. 9(a)(1)-3)**
  * **Content:** Issue a written adverse action notice stating the reason for denial is an incomplete application, including the statutory ECOA notice (§ 1002.9(b)(1)) and required regulatory agency/creditor contact details (or disclosure of the right to request reasons under § 1002.9(a)(2)(ii)).
  * **Timing:** Notification must be provided within 30 days after taking adverse action (§ 1002.9(a)(1)(ii)), initiated within 30 days of receiving the incomplete application (§ 1002.9(c)(1)(i)).

---

### 3. Missing Consumer Report
**Yes, the analysis changes.**
* **NOI Inapplicable:** The § 1002.9(c) NOI procedure is limited to items the *applicant* can provide. For third-party information the creditor regularly obtains (such as a credit bureau report), the creditor must exercise reasonable diligence to obtain the information promptly (12 CFR § 1002.2(f); cmt. 2(f)-6).
* **Decision & Reason Rules:** Once the report is received and the application is complete, the creditor has 30 days to notify the applicant of action taken (§ 1002.9(a)(1)(i)). If the creditor has sufficient data to make a decision without the report, it cannot deny for incompleteness; it must evaluate the request and provide the specific substantive reasons (cmt. 9(a)(1)-4). Under ECOA, stating that a credit report was obtained/used does not satisfy the specific reason requirement (cmt. 9(b)(2)-9).

---

### 4. Concrete Next Steps
* **Notices:** Immediately send a compliant written NOI with a date-certain deadline and the "no further consideration" warning, or issue an adverse action notice for incompleteness.
* **Product/Engineering:** Update automated document-request flows to dynamically name missing applicant items, assign fixed expiration deadlines, include mandatory warning disclosures, and hard-block automated file closures without a valid NOI expiration.
* **Counsel Review:** Audit automated communication triggers and adverse action templates against 12 CFR § 1002.9(a) and (c).