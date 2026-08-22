# Source-Grounded Claim Check: Claim Ledger

### Topic 1: Application Status under Actual Rather Than Written Procedures
- **claim**: Under actual operating procedures, the consumer's August 1, 2026 request (providing identity, requested amount, and income) constitutes an application triggering a 30-day notice window ending August 31, 2026, notwithstanding the front-end UI button placement.
- **source**: 12 CFR § 1002.2(f) ("Application means an oral or written request for an extension of credit that is made in accordance with procedures used by a creditor for the type of credit requested."); Supplement I to Part 1002, Comment 2(f)-2 ("The term 'procedures' refers to the actual practices followed by a creditor for making credit decisions as well as its stated application procedures."); 12 CFR § 1002.9(c)(1) ("Within 30 days after receiving an application that is incomplete regarding matters that an applicant can complete, the creditor shall notify the applicant...").
- **status**: `supported`
- **correction**: Maintain in final answer. Emphasize that because actual procedures evaluate and decide requests at the identity-and-income stage, application receipt occurred on August 1, 2026, setting the 30-day statutory clock to expire on August 31, 2026.

---

### Topic 2: Prohibition on 14-Day Abandonment Closure & Lack of Express Withdrawal
- **claim**: The creditor cannot unilaterally close the file on Day 14 (August 15) under an internal abandonment rule without providing notice, because the applicant has not expressly withdrawn the application.
- **source**: 12 CFR § 1002.9(c)(1) ("Within 30 days after receiving an application that is incomplete regarding matters that an applicant can complete, the creditor shall notify the applicant either: (i) Of action taken, in accordance with paragraph (a) of this section; or (ii) Of the incompleteness, in accordance with paragraph (c)(2) of this section."); Supplement I to Part 1002, Comment 9-2 ("When an applicant expressly withdraws a credit application, the creditor is not required to comply with the notification requirements under § 1002.9."); 12 CFR § 1002.9(e) ("When an applicant submits an application and the parties contemplate that the applicant will inquire about its status, if the creditor approves the application and the applicant has not inquired within 30 days after applying, the creditor may treat the application as withdrawn...").
- **status**: `supported`
- **correction**: Maintain in final answer. Explicitly clarify that silence/inactivity is not an "express withdrawal" under Comment 9-2, and internal stale-file/abandonment timers cannot extinguish § 1002.9 notice obligations.

---

### Topic 3: Applicant-Completable Information & Notice Alternatives (NOI vs. Adverse Action)
- **claim**: Because bank linking is applicant-completable and needed for a credit decision, the creditor must either send a written Notice of Incompleteness (NOI) under § 1002.9(c)(2) or an adverse action notice for incompleteness under § 1002.9(a) by August 31, 2026.
- **source**: 12 CFR § 1002.9(c)(1) ("Within 30 days after receiving an application that is incomplete regarding matters that an applicant can complete, the creditor shall notify the applicant either: (i) Of action taken... or (ii) Of the incompleteness..."); 12 CFR § 1002.9(c)(2) ("If additional information is needed from an applicant, the creditor shall send a written notice to the applicant specifying the information needed, designating a reasonable period of time for the applicant to provide the information, and informing the applicant that failure to provide the information requested will result in no further consideration being given to the application. The creditor shall have no further obligation under this section if the applicant fails to respond within the designated time period."); Supplement I to Part 1002, Comment 9(a)(1)-3 ("When an application is incomplete regarding information that the applicant can provide and the creditor lacks sufficient data for a credit decision, the creditor may deny the application giving as the reason for denial that the application is incomplete. The creditor has the option, alternatively, of providing a notice of incompleteness under § 1002.9(c)."); Appendix C, Form C-6.
- **status**: `supported`
- **correction**: Maintain in final answer. Ensure the final advice sets out all three mandatory elements of the written NOI under § 1002.9(c)(2) (specifying the missing bank link, designating a reasonable time period, and warning that failure to respond ends consideration with no further notice).

---

### Topic 4: Adverse Action Notice Requirements for Incompleteness
- **claim**: If Option B is chosen, the creditor must provide a written adverse action notice within 30 days stating the action taken, creditor information, ECOA disclosure, regulatory agency information, and specific reasons (incompleteness).
- **source**: 12 CFR § 1002.9(a)(1)(ii) ("30 days after taking adverse action on an incomplete application, unless notice is provided in accordance with paragraph (c) of this section;"); 12 CFR § 1002.9(a)(2) ("A notification given to an applicant when adverse action is taken shall be in writing and shall contain a statement of the action taken; the name and address of the creditor; a statement of the provisions of section 701(a) of the Act; the name and address of the Federal agency that administers compliance... and either: (i) A statement of specific reasons... or (ii) A disclosure of the applicant's right to a statement of specific reasons..."); 12 CFR § 1002.9(b)(1); Appendix C, Form C-1 ("Credit application incomplete").
- **status**: `supported`
- **correction**: Maintain in final answer. Ensure full disclosure requirements under § 1002.9(a)(2) and § 1002.9(b)(1) are documented for Option B.

---

### Topic 5: Record Retention & Prohibition on Deletion
- **claim**: Deleting the record on August 15 violates § 1002.12; the creditor is required to preserve the application and related information for at least 25 months.
- **source**: 12 CFR § 1002.12(b)(1) ("For 25 months (12 months for business credit...) after the date that a creditor notifies an applicant of action taken on an application or of incompleteness, the creditor shall retain in original form or a copy thereof: (i) Any application that it receives... and any other written or recorded information used in evaluating the application... (ii) A copy of the following documents... (A) The notification of action taken; and (B) The statement of specific reasons for adverse action..."); 12 CFR § 1002.12(b)(3) ("For 25 months... after the date that a creditor receives an application for which the creditor is not required to comply with the notification requirements of § 1002.9, the creditor shall retain all written or recorded information in its possession concerning the applicant...").
- **status**: `supported`
- **correction**: Maintain in final answer. Clarify that the 25-month retention period runs from the date the creditor notifies the applicant of action taken or incompleteness (under § 1002.12(b)(1)), strictly forbidding 14-day deletion.

---

### Topic 6: Product, Workflow, and Operational Remediations
- **claim**: The creditor must halt automated 14-day record purge routines, automate NOI triggers before Day 30, and align the intake UI/button terminology with actual evaluation practices.
- **source**: 12 CFR § 1002.12(b)(1); 12 CFR § 1002.9(c)(1)–(2); Supplement I to Part 1002, Comment 2(f)-2.
- **status**: `supported`
- **correction**: Maintain in final answer as prioritized operational and product engineering next steps.