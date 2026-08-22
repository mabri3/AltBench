## Source-Grounded Claim Check Ledger

### 1. Genuine Incompleteness & Permitted Paths
- **claim**: A creditor cannot simply close an incomplete application file without either issuing a compliant written Notice of Incompleteness (NOI) or an Adverse Action Notice.
- **source**: 12 CFR § 1002.9(c)(1); Official Interpretation 12 CFR Part 1002, Supp. I, Comment 9(a)(1)-3 ("When an application is incomplete regarding information that the applicant can provide and the creditor lacks sufficient data for a credit decision, the creditor may deny the application giving as the reason for denial that the application is incomplete. The creditor has the option, alternatively, of providing a notice of incompleteness under § 1002.9(c).").
- **status**: `supported`
- **correction**: Maintain in final answer; confirm that silent closure or closing based on a non-compliant email is impermissible.

### 2. Notice of Incompleteness Content, Response, and Nonresponse Effects
- **claim**: A compliant NOI must specify the missing information needed, provide a reasonable response time, and explicitly state that failure to provide the information will result in no further consideration. If the applicant fails to respond within the designated time, the creditor has no further notice obligations; if the applicant responds, the creditor must act and notify within 30 days of completing the application.
- **source**: 12 CFR § 1002.9(c)(2) ("...send a written notice to the applicant specifying the information needed, designating a reasonable period of time for the applicant to provide the information, and informing the applicant that failure to provide the information requested will result in no further consideration being given to the application. The creditor shall have no further obligation under this section if the applicant fails to respond within the designated time period. If the applicant supplies the requested information within the designated time period, the creditor shall take action on the application and notify the applicant in accordance with paragraph (a) of this section."); 12 CFR § 1002.9(a)(1)(i).
- **status**: `supported`
- **correction**: Maintain in final answer; note that the prior generic email ("Upload the remaining documents") failed all three required statutory content elements of § 1002.9(c)(2).

### 3. Timing After Adverse Action on an Incomplete Application
- **claim**: Adverse action timing must be sent promptly, "ordinarily within 30 days of receiving an incomplete application where no NOI is used."
- **source**: 12 CFR § 1002.9(a)(1)(ii) ("30 days after taking adverse action on an incomplete application, unless notice is provided in accordance with paragraph (c) of this section;"); 12 CFR § 1002.9(c)(1)(i) ("Within 30 days after receiving an application that is incomplete regarding matters that an applicant can complete, the creditor shall notify the applicant... [o]f action taken, in accordance with paragraph (a)").
- **status**: `contradicted`
- **correction**: Correct the timing distinction: Under § 1002.9(c)(1)(i), if the creditor elects to take action rather than send an NOI, it must notify the applicant of action taken within 30 days after receiving the incomplete application. If adverse action is subsequently taken on an application that remains incomplete, § 1002.9(a)(1)(ii) requires notice within 30 days after taking that adverse action.

### 4. Creditor-Obtained Information & Reasonable Diligence
- **claim**: The NOI procedure cannot be used for third-party information that the creditor customarily obtains itself (e.g., a credit bureau report); if missing, the creditor must exercise reasonable diligence.
- **source**: 12 CFR § 1002.2(f) ("The creditor shall exercise reasonable diligence in obtaining such information."); Official Interpretation Comment 2(f)-6 ("...the creditor must act with reasonable diligence to collect information needed to complete the application. For example, the creditor should request information from third parties, such as a credit report, promptly after receiving the application. If additional information is needed from the applicant... the creditor should contact the applicant promptly."); 12 CFR § 1002.9(c)(1) (restricted to "matters that an applicant can complete").
- **status**: `supported`
- **correction**: Maintain in final answer. Clarify that the creditor cannot shift its own third-party collection obligations to the applicant or issue an NOI under § 1002.9(c) for missing third-party reports.

### 5. Independent Denial Reasons & Concrete Cure Controls
- **claim**: If the creditor has sufficient data to make a credit decision despite missing items, or denies for another substantive reason, it cannot use "incompleteness" as the denial reason.
- **source**: Official Interpretation 12 CFR Part 1002, Supp. I, Comment 9(a)(1)-4 ("When an application is missing information but provides sufficient data for a credit decision, the creditor may evaluate the application, make its credit decision, and notify the applicant accordingly. If credit is denied, the applicant must be given the specific reasons for the credit denial... in this instance missing information or 'incomplete application' cannot be given as the reason for the denial."); 12 CFR § 1002.9(b)(2).
- **status**: `supported`
- **correction**: Maintain in final answer and include in product/engineering cure controls (system logic must prevent selecting "incomplete application" if denial is based on an independent disqualifying credit factor, and must ensure automated applicant notifications contain all required § 1002.9(c)(2) disclosures before file closure).