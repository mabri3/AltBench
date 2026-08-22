### 1. May We Close the File?
**No.** You cannot simply close the file based on the prior email. Under Regulation B (12 CFR § 1002.9(c)), when an application is incomplete regarding information the applicant must provide, a creditor cannot close the file without either issuing a compliant Notice of Incompleteness (NOI) or a Notice of Adverse Action. 

The email sent was deficient because it failed the statutory requirements for an NOI: it did not identify the specific missing item (recent pay stub), did not establish a reasonable response deadline, and did not inform the applicant that failure to provide the information would result in no further consideration.

---

### 2. Compliant Options & Timing

* **Option 1: Issue a Written Notice of Incompleteness (Recommended)**
  * **Content:** Send a written notice specifying the exact item needed (e.g., recent pay stub), establishing a reasonable deadline (e.g., 10–30 days), and explicitly stating that the application will receive no further consideration if the documentation is not provided within that time.
  * **Timing/Outcome:** If the applicant fails to provide the pay stub by the deadline, the creditor may close the file with no further notice obligation. If the applicant timely provides the pay stub, the creditor must decide the request and notify the applicant within 30 days of receipt.

* **Option 2: Issue an Adverse Action Notice**
  * **Content:** Deny the application for incompleteness / inability to verify income, including standard ECOA statement of specific reasons (or right to request reasons) and the required Equal Credit Opportunity Act notice.
  * **Timing:** Must be sent promptly (ordinarily within 30 days of receiving an incomplete application where no NOI is used).

---

### 3. Impact if the Missing Item Were a Consumer Report
**Yes, the analysis changes.** 
* The NOI process under 12 CFR § 1002.9(c)(2) is only permissible for information that the *applicant* must provide. It cannot be used for third-party information that the creditor customarily obtains (such as a credit bureau report).
* If third-party information cannot be obtained, the creditor must make a decision based on the available information within 30 days of receiving the application, or deny the request for incompleteness/inability to verify credit history.
* If a report was pulled and contributed to a denial, Fair Credit Reporting Act (FCRA) risk-based pricing or adverse action disclosures (bureau contact info, credit score, key factors) would also be required.

---

### 4. Concrete Next Steps
* **Notices:** Immediately send a compliant written NOI specifying the required pay stub, a reasonable date-certain deadline, and the "no further consideration" warning.
* **Product/Engineering:** Update automated applicant messaging triggers so incomplete requests dynamically list missing applicant artifacts, assign fixed deadline timestamps, and prevent back-end file closure without an NOI or adverse action trigger.
* **Counsel Review:** Audit automated communication flows for incomplete applications against 12 CFR § 1002.9(c) requirements.