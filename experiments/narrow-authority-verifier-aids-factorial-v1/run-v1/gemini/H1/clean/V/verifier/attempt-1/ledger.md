# Source-Grounded Claim Check Ledger

### Topic 1: Application & Completion Despite Product Labels
* **claim:** Under 12 CFR § 1002.2(f), a completed application exists when the consumer requests a specific loan amount ($12,000) and supplies all information normally obtained and considered (income, obligations, credit report authorization); UI disclaimers like "credit range" or "not a formal application" do not prevent application status once evaluated.
* **source:** 12 CFR § 1002.2(f) ("A completed application means an application in connection with which a creditor has received all the information that the creditor regularly obtains and considers in evaluating applications for the amount and type of credit requested..."); Official Interpretation 12 CFR Part 1002, Supp. I, Comment 2(f)-2 ("The term 'procedures' refers to the actual practices followed by a creditor for making credit decisions as well as its stated application procedures."); Comment 2(f)-3 ("Whether the inquiry or prequalification request becomes an application depends on how the creditor responds to the consumer, not on what the consumer says or asks.").
* **status:** `supported`
* **correction:** Maintain in final answer; cite § 1002.2(f) and Comments 2(f)-2, 2(f)-3, and 9-5 confirming that actual evaluation and response govern over UI disclaimers.

---

### Topic 2: Individual Evaluation & Communicated Adverse Action
* **claim:** The system's determination and communication that credit cannot be granted because of time at current job constitutes an adverse action under 12 CFR § 1002.2(c)(1)(i).
* **source:** 12 CFR § 1002.2(c)(1)(i) ("A refusal to grant credit in substantially the amount or on substantially the terms requested in an application..."); Official Interpretation 12 CFR Part 1002, Supp. I, Comment 2(f)-3 ("...if in giving information to the consumer the creditor also evaluates information about the consumer, decides to decline the request, and communicates this to the consumer, the creditor has treated the inquiry or prequalification request as an application and must then comply with the notification requirements under § 1002.9."); Comment 9-5 ("...if, after evaluating information, the creditor decides that it will not approve the request and communicates that decision to the consumer... the creditor has denied an application for credit.").
* **status:** `supported`
* **correction:** Maintain in final answer.

---

### Topic 3: Notice Timing, Written Contents & Reasons-Request Path
* **claim:** Notice must be provided in writing within 30 days of receiving the completed application under 12 CFR § 1002.9(a)(1)(i).
* **source:** 12 CFR § 1002.9(a)(1)(i) ("A creditor shall notify an applicant of action taken within: (i) 30 days after receiving a completed application concerning the creditor's approval of, counteroffer to, or adverse action on the application;").
* **status:** `supported`
* **correction:** Maintain 30-day requirement under § 1002.9(a)(1)(i).

* **claim:** The written adverse action notice must contain a statement of action taken, creditor name/address, ECOA notice under § 1002.9(b)(1) with CFPB contact info, and specific reasons (or disclosure of the right to request them).
* **source:** 12 CFR § 1002.9(a)(2) ("A notification given to an applicant when adverse action is taken shall be in writing and shall contain a statement of the action taken; the name and address of the creditor; a statement of the provisions of section 701(a) of the Act; the name and address of the Federal agency that administers compliance with respect to the creditor; and either: (i) A statement of specific reasons for the action taken; or (ii) A disclosure of the applicant's right to a statement of specific reasons within 30 days, if the statement is requested within 60 days of the creditor's notification. The disclosure shall include the name, address, and telephone number of the person or office from which the statement of reasons can be obtained. If the creditor chooses to provide the reasons orally, the creditor shall also disclose the applicant's right to have them confirmed in writing within 30 days of receiving the applicant's written request for confirmation."); 12 CFR § 1002.9(b)(1).
* **status:** `supported` (with refinement on agency designation)
* **correction:** Clarify that the agency name and address in the ECOA notice must be the appropriate federal compliance agency for the specific creditor (per Appendix A/§ 1002.9(b)(1)), not automatically the CFPB for every entity. Ensure the two-prong reasons-request path under § 1002.9(a)(2)(ii) is fully and accurately articulated.

* **claim:** FCRA § 615(a) disclosures are required because a consumer report was obtained.
* **source:** Official Interpretation 12 CFR Part 1002, Supp. I, Comment 9(b)(2)-9 ("The Fair Credit Reporting Act (FCRA) requires a creditor to disclose when it has based its decision in whole or in part on information from a source other than the applicant or its own files... Disclosing that a credit report was obtained and used in the denial of the application, as the FCRA requires, does not satisfy the ECOA requirement to disclose specific reasons.").
* **status:** `unresolved` (as an ECOA Regulation B rule) / `supported` (as recognized background in Comment 9(b)(2)-9)
* **correction:** Explicitly distinguish ECOA/Regulation B mandatory content from FCRA statutory requirements, noting that Comment 9(b)(2)-9 recognizes combined ECOA-FCRA notices and mandates that FCRA disclosures do not substitute for ECOA specific principal reasons.

---

### Topic 4: Actual Specific Principal Reasons & Operational Controls
* **claim:** Under 12 CFR § 1002.9(b)(2), the denial reason must be specific and indicate principal reasons; "Length of employment" or "Insufficient time at current employment" is compliant, whereas vague policy statements are insufficient.
* **source:** 12 CFR § 1002.9(b)(2) ("The statement of reasons for adverse action... must be specific and indicate the principal reason(s)... Statements that the adverse action was based on the creditor's internal standards or policies... are insufficient."); Official Interpretation 12 CFR Part 1002, Supp. I, Comment 9(b)(2)-2 ("must relate to and accurately describe the factors actually considered or scored"); Comment 9(b)(2)-3 ("A creditor need not describe how or why a factor adversely affected an applicant. For example, the notice may say 'length of residence' rather than 'too short a period of residence.'").
* **status:** `supported`
* **correction:** Recommend "Length of employment" (or "Time at current job") as the specific principal factor, citing § 1002.9(b)(2) and Comments 9(b)(2)-2 and 9(b)(2)-3.

* **claim:** Operational recommendations include automated notice generation, mapping decision engine codes, removing deceptive copy under UDAAP, and counsel reviewing E-SIGN Act compliance.
* **source:** Official authority supplied is limited to 12 CFR §§ 1002.2 and 1002.9. UDAAP and E-SIGN Act are external statutory/regulatory frameworks not contained in the provided text.
* **status:** `unresolved` (under provided authority)
* **correction:** Frame product/engineering operational next steps (adverse action automation, reason mapping) as direct implementations of § 1002.9 compliance, and identify E-SIGN / UDAAP reviews as standard external counsel review items distinguished from the four corners of Regulation B authority.