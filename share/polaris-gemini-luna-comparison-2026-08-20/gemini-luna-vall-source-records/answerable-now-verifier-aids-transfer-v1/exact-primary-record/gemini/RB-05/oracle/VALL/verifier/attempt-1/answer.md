# Source-Grounded Claim Check: Regulation B Notice & Classification Ledger

### Summary Table
| Topic / Claim Area | Status | Controlling Authority |
| :--- | :--- | :--- |
| **Classification: Application & Adverse Action** | Supported | 12 C.F.R. § 1002.2(f); Comments 2(f)-2, 2(f)-3, 9-5 |
| **Notice Timing: 30 Days from Completed Application** | Supported | 12 C.F.R. § 1002.9(a)(1)(i); Comment 9(a)(1)-1 |
| **Notice Content: Written, ECOA, Agency, Principal Reasons** | Supported / Incomplete | 12 C.F.R. § 1002.9(a)(2)(i)–(ii), § 1002.9(b)(1)–(2); Comments 9(b)(1)-1, 9(b)(2)-1–3 |
| **Product Controls: Reason Mapping & UI Flow** | Supported | 12 C.F.R. § 1002.9(b)(2); Comment 9(b)(2)-2 |
| **Electronic Delivery / E-SIGN Consent** | Missing (Outside Scope) | Unsupplied in official excerpt (RB-05.txt) |
| **25-Month Record Retention** | Unresolved / Missing | 12 C.F.R. § 1002.12 (only cited in passing in Comment 9-2) |

---

### Detailed Claim Ledger

#### 1. Legal Classification: Completed Application & Adverse Action
- **`claim`**: The "Check Your Rate" request is a completed application resulting in adverse action, rather than an inquiry or prequalification, because the creditor collected all regularly obtained information, evaluated consumer-specific data, and communicated a decline.
- **`source`**: 
  - **12 C.F.R. § 1002.2(f)**: "A completed application means an application in connection with which a creditor has received all the information that the creditor regularly obtains and considers in evaluating applications for the amount and type of credit requested..."
  - **Comment 2(f)-2**: "The term 'procedures' refers to the actual practices followed by a creditor for making credit decisions as well as its stated application procedures."
  - **Comment 2(f)-3**: "[I]f in giving information to the consumer the creditor also evaluates information about the consumer, decides to decline the request, and communicates this to the consumer, the creditor has treated the inquiry or prequalification request as an application and must then comply with the notification requirements under § 1002.9."
  - **Comment 9-5**: "[A] creditor has treated a request as an application, and is subject to the adverse action notice requirements of § 1002.9 if, after evaluating information, the creditor decides that it will not approve the request and communicates that decision to the consumer."
- **`status`**: `supported`
- **`correction`**: Maintain the classification in the final answer, explicitly citing 12 C.F.R. § 1002.2(f), Comment 2(f)-2, Comment 2(f)-3, and Comment 9-5.

---

#### 2. Notice Timing: 30-Day Requirement
- **`claim`**: The creditor must issue a compliant adverse action notice within 30 days of receiving the completed application.
- **`source`**: 
  - **12 C.F.R. § 1002.9(a)(1)(i)**: "A creditor shall notify an applicant of action taken within: (i) 30 days after receiving a completed application concerning the creditor's approval of, counteroffer to, or adverse action on the application..."
  - **Comment 9(a)(1)-1**: "Once a creditor has obtained all the information it normally considers in making a credit decision, the application is complete and the creditor has 30 days in which to notify the applicant of the credit decision."
- **`status`**: `supported`
- **`correction`**: Retain the 30-day deadline from receipt of the completed application, citing § 1002.9(a)(1)(i) and Comment 9(a)(1)-1.

---

#### 3. Notice Content: Mandatory Elements & Specific Reasons
- **`claim`**: The adverse action notice must be in writing and contain the statement of action taken, creditor name and address, ECOA nondiscrimination statement, federal oversight agency information, and the specific principal reason(s) for denial (e.g., verified debt payments relative to income), and that generic statements like "No offers available" are legally insufficient.
- **`source`**: 
  - **12 C.F.R. § 1002.9(a)(2)**: "A notification given to an applicant when adverse action is taken shall be in writing and shall contain a statement of the action taken; the name and address of the creditor; a statement of the provisions of section 701(a) of the Act; the name and address of the Federal agency that administers compliance with respect to the creditor; and either: (i) A statement of specific reasons for the action taken; or (ii) A disclosure of the applicant's right to a statement of specific reasons within 30 days, if the statement is requested within 60 days..."
  - **12 C.F.R. § 1002.9(b)(1)**: Prescribes standard ECOA notice language.
  - **12 C.F.R. § 1002.9(b)(2)**: "The statement of reasons... must be specific and indicate the principal reason(s) for the adverse action. Statements that the adverse action was based on the creditor's internal standards or policies... are insufficient."
  - **Comment 9(b)(2)-2**: "The specific reasons disclosed... must relate to and accurately describe the factors actually considered or scored by a creditor."
- **`status`**: `supported` (Draft omitted the § 1002.9(a)(2)(ii) right-to-request alternative)
- **`correction`**: Retain all mandatory elements, note that § 1002.9(a)(2) permits either direct specific reasons (§ 1002.9(a)(2)(i)) or the full right-to-request disclosure (§ 1002.9(a)(2)(ii)), and ground the specific reason requirement in § 1002.9(b)(2) and Comment 9(b)(2)-2.

---

#### 4. Product Controls: Decision Engine Mapping & UI Remediation
- **`claim`**: Product must map the underwriting factor (debt payments too high relative to income) to specific adverse action reasons and replace the dead-end UI message with a compliant notification workflow.
- **`source`**: 
  - **12 C.F.R. § 1002.9(a)(2)**, **§ 1002.9(b)(2)**, and **Comment 9(b)(2)-2**.
- **`status`**: `supported`
- **`correction`**: Retain as actionable product remediation grounded in § 1002.9(a)(2) and § 1002.9(b)(2).

---

#### 5. Electronic Delivery & E-SIGN Consent Requirements
- **`claim`**: The digital delivery of adverse action notices within the tool or via email requires valid E-SIGN consent.
- **`source`**: 
  - None provided in the official authority packet (RB-05.txt only specifies that notification must be in writing under § 1002.9(a)(2); E-SIGN statutory provisions are omitted).
- **`status`**: `missing`
- **`correction`**: Clarify that while § 1002.9(a)(2) requires written notice, specific electronic disclosure / E-SIGN consent compliance rules are outside the supplied Regulation B authority.

---

#### 6. Record Retention: 25-Month Rule
- **`claim`**: The creditor must retain application data, evaluation information, and copies of adverse action notices for 25 months under § 1002.12.
- **`source`**: 
  - **Comment 9-2**: Mentions § 1002.12(b)(3) only in passing regarding expressly withdrawn applications. The substantive text of 12 C.F.R. § 1002.12 is omitted from the official authority excerpts in RB-05.txt.
- **`status`**: `unresolved` (Substantive rule omitted from supplied official text)
- **`correction`**: Note that § 1002.12 retention obligations are referenced in commentary but the full regulatory text is unsupplied in the excerpt; advise counsel review under full § 1002.12 outside the packet.