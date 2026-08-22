# Source-Grounded Claim Check Ledger

### Topic 1: Legal Classification (Inquiry / Prequalification Label vs. Application / Adverse Action)
- **claim**: Under Regulation B, the transaction is a completed application that resulted in an adverse action rather than an inquiry or prequalification, because the consumer submitted all information regularly considered and the creditor evaluated consumer-specific data and communicated a final refusal to grant credit.
- **source**: 12 CFR § 1002.2(f); 12 CFR Part 1002, Supp. I, Comment 2(f)-2, Comment 2(f)-3 ("...if in giving information to the consumer the creditor also evaluates information about the consumer, decides to decline the request, and communicates this to the consumer, the creditor has treated the inquiry or prequalification request as an application and must then comply with the notification requirements under § 1002.9."); Comment 9-5; 12 CFR § 1002.2(c)(1)(i).
- **status**: `supported`
- **correction**: Maintain the classification in the final answer: under Comment 2(f)-3 and Comment 9-5, actual practices govern regardless of marketing labels ("Check Your Rate"), and communicating a decline after evaluating consumer data converts the request into an application resulting in adverse action under § 1002.2(c)(1)(i).

---

### Topic 2: Timing of Adverse Action Notice (Completed Application)
- **claim**: The creditor must issue a compliant adverse action notice within 30 days of receiving the completed application.
- **source**: 12 CFR § 1002.9(a)(1)(i) ("30 days after receiving a completed application concerning the creditor's approval of, counteroffer to, or adverse action on the application;"); Supp. I, Comment 9(a)(1)-1.
- **status**: `supported`
- **correction**: Retain the 30-day deadline anchored to the date of receipt of the completed application under § 1002.9(a)(1)(i).

---

### Topic 3: Required Notice Contents and Actual Specific Reasons
- **claim**: The notice must be in writing, contain a statement of action taken, creditor name and address, ECOA nondiscrimination statement, federal enforcement agency information, and specific principal reasons for denial (e.g., excessive debt relative to income), and generic statements like "No offers available" are legally insufficient.
- **source**: 12 CFR § 1002.9(a)(2)(i)–(ii); § 1002.9(b)(1); § 1002.9(b)(2) ("Statements that the adverse action was based on the creditor's internal standards or policies... are insufficient."); Supp. I, Comment 9(b)(2)-2 ("must relate to and accurately describe the factors actually considered or scored"); Appendix C, Form C-1 ("Excessive obligations in relation to income"), Form C-2.
- **status**: `supported`
- **correction**: Reaffirm all required notice elements under § 1002.9(a)(2) and § 1002.9(b). Clarify that while direct provision of specific reasons is standard under § 1002.9(a)(2)(i), § 1002.9(a)(2)(ii) alternatively permits disclosing the applicant's right to request specific reasons within 60 days.

---

### Topic 4: Product and UI Controls (Reason-Code Mapping & Workflow)
- **claim**: Product must implement automated mapping of the actual underwriting failure (debt-to-income / excessive obligations) to compliant ECOA reason codes and replace the current dead-end "No offers available" UI screen with a compliant written notification workflow.
- **source**: 12 CFR § 1002.9(a)(2); § 1002.9(b)(2); Supp. I, Comment 9(b)(2)-2, Comment 9(b)(2)-6; Appendix C.
- **status**: `supported`
- **correction**: Maintain product recommendations to automate capturing and mapping actual decision factors to valid ECOA reason descriptions (e.g., "Excessive obligations in relation to income").

---

### Topic 5: Electronic Disclosures and E-SIGN Consent
- **claim**: Digital delivery via web app or email requires valid E-SIGN consent gates prior to intake.
- **source**: 12 CFR § 1002.9(a)(2) requires written notice; Supp. I, Comment 9-3 addresses delivery/mailing. Specific E-SIGN statutory and consent provisions are not contained in the supplied Regulation B text.
- **status**: `missing`
- **correction**: Ground the delivery requirement in § 1002.9(a)(2) (written notification). Clarify that general electronic signature/consent statutes (E-SIGN) fall outside the supplied Regulation B authorities and scope boundary.

---

### Topic 6: Record Retention Requirements
- **claim**: The creditor must retain the application, evaluated consumer information, decision criteria, and copies of adverse action notices for at least 25 months from the date the applicant is notified of action taken.
- **source**: 12 CFR § 1002.12(b)(1)(i)–(ii) (requiring retention for 25 months after notification of action taken for applications, written/recorded information used in evaluation, notification of action taken, and statement of specific reasons).
- **status**: `supported`
- **correction**: Retain the 25-month record retention requirement under § 1002.12(b)(1), specifying that the 25-month clock runs from the date notice of action taken is provided.

---

### Topic 7: Counsel Action Items (Remediation & Template Review)
- **claim**: Counsel should audit past "Check Your Rate" decline logs for unnotified applicants and review/approve adverse action notice templates and reason taxonomies.
- **source**: 12 CFR § 1002.9(a)(1)–(2); § 1002.12(b)(1); Appendix C.
- **status**: `supported`
- **correction**: Maintain counsel action items focused on Regulation B compliance (lookback audit of historical declines, notice template sign-off, and reason mapping validation). Remove references to non-supplied legal regimes.