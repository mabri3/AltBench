## Source-Grounded Claim Check Ledger

### 1. Genuine Incompleteness and Both Permitted Paths
- **claim**: A creditor cannot simply close the file on an incomplete application without either issuing a compliant Notice of Incompleteness (NOI) or providing a notice of adverse action.
- **source**: 12 CFR § 1002.9(c)(1) ("Within 30 days after receiving an application that is incomplete regarding matters that an applicant can complete, the creditor shall notify the applicant either: (i) Of action taken, in accordance with paragraph (a) of this section; or (ii) Of the incompleteness, in accordance with paragraph (c)(2) of this section."); Official Interpretation 9(a)(1)-3 ("When an application is incomplete regarding information that the applicant can provide and the creditor lacks sufficient data for a credit decision, the creditor may deny the application giving as the reason for denial that the application is incomplete. The creditor has the option, alternatively, of providing a notice of incompleteness under § 1002.9(c).").
- **status**: `supported`
- **correction**: Maintain in final answer; explicitly cite 12 CFR § 1002.9(c)(1) and Official Interpretation 9(a)(1)-3.

---

### 2. Prior Notice Deficiency & Incompleteness-Notice Content
- **claim**: The prior email was legally deficient because an NOI must be in writing, specify the needed information (pay stub), designate a reasonable period of time to respond, and inform the applicant that failure to provide the information will result in no further consideration.
- **source**: 12 CFR § 1002.9(c)(2) ("If additional information is needed from an applicant, the creditor shall send a written notice to the applicant specifying the information needed, designating a reasonable period of time for the applicant to provide the information, and informing the applicant that failure to provide the information requested will result in no further consideration being given to the application.").
- **status**: `supported`
- **correction**: Maintain in final answer; cite § 1002.9(c)(2) and note that unelaborated reminders ("Upload the remaining documents") fail all three statutory notice elements.

---

### 3. Incompleteness-Notice Response and Non-Response Effects
- **claim**: If the applicant fails to respond within the designated time period, the creditor has no further notice obligations and may close the file; if the applicant provides the requested information within the designated time period, the creditor must decide the application and provide notice under § 1002.9(a) within 30 days.
- **source**: 12 CFR § 1002.9(c)(2) ("The creditor shall have no further obligation under this section if the applicant fails to respond within the designated time period. If the applicant supplies the requested information within the designated time period, the creditor shall take action on the application and notify the applicant in accordance with paragraph (a) of this section."); 12 CFR § 1002.9(a)(1)(i) ("30 days after receiving a completed application concerning the creditor's approval of, counteroffer to, or adverse action on the application;"); Official Interpretation 9(c)(2)-1 ("If information requested by a creditor is submitted by an applicant after the expiration of the time period designated by the creditor, the creditor may require the applicant to make a new application.").
- **status**: `supported`
- **correction**: Maintain in final answer; cite § 1002.9(c)(2), § 1002.9(a)(1)(i), and Official Interpretation 9(c)(2)-1.

---

### 4. Timing After Adverse Action on an Incomplete Application
- **claim**: If the creditor chooses to deny the incomplete application rather than send an NOI, it must provide adverse action notification within 30 days.
- **source**: 12 CFR § 1002.9(a)(1)(ii) ("30 days after taking adverse action on an incomplete application, unless notice is provided in accordance with paragraph (c) of this section;"); 12 CFR § 1002.9(c)(1)(i) ("Within 30 days after receiving an application that is incomplete regarding matters that an applicant can complete, the creditor shall notify the applicant either: (i) Of action taken, in accordance with paragraph (a) of this section;").
- **status**: `supported`
- **correction**: Maintain in final answer, clarifying the interplay between the 30-day initial action window from receipt under § 1002.9(c)(1)(i) and the 30-day notice window after taking adverse action under § 1002.9(a)(1)(ii).

---

### 5. Creditor-Obtained Information and Reasonable Diligence
- **claim**: If the missing item is a consumer report that the creditor normally obtains itself, the creditor cannot use the § 1002.9(c) NOI process (which applies only to applicant-provided items) and must instead exercise reasonable diligence to obtain the report.
- **source**: 12 CFR § 1002.2(f) ("A completed application means an application in connection with which a creditor has received all the information that the creditor regularly obtains and considers in evaluating applications... The creditor shall exercise reasonable diligence in obtaining such information."); Official Interpretation 2(f)-6 ("the creditor must act with reasonable diligence to collect information needed to complete the application. For example, the creditor should request information from third parties, such as a credit report, promptly after receiving the application."); 12 CFR § 1002.9(c)(1) ("incomplete regarding matters that an applicant can complete"); 12 CFR § 1002.9(c)(2) ("If additional information is needed from an applicant").
- **status**: `supported`
- **correction**: Maintain in final answer; cite 12 CFR § 1002.2(f), Official Interpretation 2(f)-6, and 12 CFR § 1002.9(c)(1)–(2).

---

### 6. Independent Denial Reasons and Evaluating Incomplete Files
- **claim**: If an application is missing third-party information but has sufficient data to make a credit decision, the creditor cannot deny for incompleteness but must evaluate the application and provide the specific principal reasons for denial.
- **source**: Official Interpretation 9(a)(1)-4 ("When an application is missing information but provides sufficient data for a credit decision, the creditor may evaluate the application, make its credit decision, and notify the applicant accordingly. If credit is denied, the applicant must be given the specific reasons for the credit denial (or notice of the right to receive the reasons); in this instance missing information or 'incomplete application' cannot be given as the reason for the denial."); Official Interpretation 9(b)(2)-9 ("The ECOA requires disclosure of the principal reasons for denying or taking other adverse action... Disclosing that a credit report was obtained and used... does not satisfy the ECOA requirement to disclose specific reasons.").
- **status**: `supported`
- **correction**: Maintain in final answer; cite Official Interpretations 9(a)(1)-4 and 9(b)(2)-9. Ensure discussion of third-party reports notes that if adverse action is taken based on a consumer report, ECOA requires the underlying credit reasons rather than a vague statement that a report was used.

---

### 7. Concrete Next Steps & Cure Controls
- **claim**: The creditor must immediately issue a compliant written NOI (or adverse action notice) and implement product/engineering controls (dynamic missing item lists, date-certain deadlines, automated block on file closure without compliant notice).
- **source**: 12 CFR § 1002.9(c)(1)–(3); 12 CFR § 1002.9(a)(1)–(2); Official Interpretation 9(c)(3)-1 ("If an applicant fails to provide the information in response to an oral request, a creditor must send a written notice to the applicant within the 30-day period specified in §§ 1002.9(c)(1) and (2).").
- **status**: `supported`
- **correction**: Maintain concrete product, notice, and counsel review steps; reference compliance obligations under § 1002.9(a) and (c).