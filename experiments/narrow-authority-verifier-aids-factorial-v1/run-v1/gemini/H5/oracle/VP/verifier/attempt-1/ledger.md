# Source-Grounded Claim Check Ledger

### Topic 1: Genuine Incompleteness and Permitted Paths
* **claim**: Under Regulation B (12 CFR § 1002.9(c)), when an application is incomplete regarding information the applicant must provide, the creditor cannot simply close the file; it must either issue a compliant Notice of Incompleteness (NOI) or a Notice of Adverse Action.
* **source**: 12 CFR § 1002.9(c)(1) ("Within 30 days after receiving an application that is incomplete regarding matters that an applicant can complete, the creditor shall notify the applicant either: (i) Of action taken, in accordance with paragraph (a) of this section; or (ii) Of the incompleteness, in accordance with paragraph (c)(2) of this section."); Official Interpretation 9(a)(1)-3 ("When an application is incomplete regarding information that the applicant can provide and the creditor lacks sufficient data for a credit decision, the creditor may deny the application giving as the reason for denial that the application is incomplete. The creditor has the option, alternatively, of providing a notice of incompleteness under § 1002.9(c).").
* **status**: `supported`
* **correction**: None. Maintain the binary choice of notice paths.

---

### Topic 2: Deficiencies of Initial Communication
* **claim**: The prior email ("Upload the remaining documents") was legally deficient because it failed to specify the required pay stub, designate a reasonable response deadline, and warn that failure to respond will result in no further consideration.
* **source**: 12 CFR § 1002.9(c)(2) ("...the creditor shall send a written notice to the applicant specifying the information needed, designating a reasonable period of time for the applicant to provide the information, and informing the applicant that failure to provide the information requested will result in no further consideration being given to the application.").
* **status**: `supported`
* **correction**: None. Clearly confirm that the generic email fails all three statutory elements of a written NOI under § 1002.9(c)(2).

---

### Topic 3: Notice of Incompleteness (NOI) Content, Response, and Nonresponse Effects
* **claim**: A written NOI must specify the needed pay stub, designate a reasonable time period, and give the "no further consideration" warning. If the applicant fails to provide the information within the designated period, the creditor has no further obligation under § 1002.9 and may close the file without further notice. If the applicant timely provides the pay stub, the creditor must decide and notify within 30 days.
* **source**: 12 CFR § 1002.9(c)(2) ("The creditor shall have no further obligation under this section if the applicant fails to respond within the designated time period. If the applicant supplies the requested information within the designated time period, the creditor shall take action on the application and notify the applicant in accordance with paragraph (a) of this section."); Official Interpretation 9(a)(1)-1 ("Once a creditor has obtained all the information it normally considers in making a credit decision, the application is complete and the creditor has 30 days in which to notify the applicant of the credit decision.").
* **status**: `supported`
* **correction**: None. Retain the detailed breakdown of statutory content and operational consequences.

---

### Topic 4: Timing and Triggers for Adverse Action on an Incomplete Application
* **claim**: As an alternative to an NOI, the creditor may deny the incomplete application for incompleteness, with notice sent within 30 days of receiving the incomplete application or 30 days after taking adverse action.
* **source**: 12 CFR § 1002.9(a)(1)(ii) ("30 days after taking adverse action on an incomplete application, unless notice is provided in accordance with paragraph (c) of this section;"); 12 CFR § 1002.9(c)(1)(i); Official Interpretation 9(a)(1)-3.
* **status**: `supported`
* **correction**: State both statutory timing anchors precisely: § 1002.9(c)(1) requires initiating notice within 30 days of receiving the incomplete application, and § 1002.9(a)(1)(ii) requires sending notice within 30 days after taking adverse action on the incomplete file.

---

### Topic 5: Creditor-Obtained Information and Reasonable Diligence
* **claim**: If the missing item is a third-party consumer report that the creditor customarily obtains, the § 1002.9(c) NOI procedure cannot be used; the creditor has a regulatory duty of reasonable diligence to obtain the report promptly.
* **source**: 12 CFR § 1002.9(c)(1) (limits NOI option to an application that is "incomplete regarding matters that an applicant can complete"); 12 CFR § 1002.2(f) ("The creditor shall exercise reasonable diligence in obtaining such information."); Official Interpretation 2(f)-6 ("...the creditor must act with reasonable diligence to collect information needed to complete the application. For example, the creditor should request information from third parties, such as a credit report, promptly after receiving the application.").
* **status**: `supported`
* **correction**: Cite 12 CFR § 1002.2(f) and Official Interpretation 2(f)-6 explicitly to ground the diligence standard and emphasize that third-party collection burdens cannot be shifted to the applicant via an NOI.

---

### Topic 6: Independent Denial Reasons and Evaluation of Available Data
* **claim**: When an application contains sufficient information for a credit decision despite missing data, or if third-party information cannot be obtained, the creditor must evaluate available data and provide specific principal reasons; "incomplete application" cannot be used if sufficient data existed to decide the file.
* **source**: Official Interpretation 9(a)(1)-4 ("When an application is missing information but provides sufficient data for a credit decision, the creditor may evaluate the application, make its credit decision, and notify the applicant accordingly. If credit is denied, the applicant must be given the specific reasons for the credit denial... in this instance missing information or 'incomplete application' cannot be given as the reason for the denial."); 12 CFR § 1002.9(b)(2).
* **status**: `supported`
* **correction**: None. Maintain the distinction between genuine incompleteness preventing a decision and denying an application that has sufficient data.

---

### Topic 7: Combined ECOA and FCRA Adverse Action Disclosures
* **claim**: If a consumer report is obtained and contributes to an adverse credit decision, FCRA adverse action disclosures (bureau identity, score, key factors) must be provided, but disclosing FCRA factors does not satisfy the Regulation B requirement to disclose specific principal reasons.
* **source**: Official Interpretation 9(b)(2)-9 ("Disclosing that a credit report was obtained and used in the denial of the application, as the FCRA requires, does not satisfy the ECOA requirement to disclose specific reasons... Disclosing the key factors that adversely affected the consumer's credit score does not satisfy the ECOA requirement to disclose specific reasons for denying or taking other adverse action...\").
* **status**: `supported`
* **correction**: Ensure the final answer maintains the strict regulatory separation between ECOA substantive reasons (§ 1002.9(b)(2)) and companion FCRA credit score / bureau disclosures.

---

### Topic 8: Concrete Product and Notice Remediation Steps
* **claim**: Product must immediately issue a compliant written NOI specifying the pay stub and a reasonable deadline with the required warning, update automated triggers to prevent file closure without compliant notice, and audit messaging workflows.
* **source**: 12 CFR § 1002.9(c)(2); Official Interpretation 9(c)(3)-1 ("If an applicant fails to provide the information in response to an oral request, a creditor must send a written notice to the applicant within the 30-day period specified in §§ 1002.9(c)(1) and (2).").
* **status**: `supported`
* **correction**: Highlight that because the initial 30-day clock is running from application receipt, the compliant written NOI must be issued immediately.