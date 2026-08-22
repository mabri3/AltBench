### Executive Summary & Core Legal Conclusions

1. **May we simply close the file?** 
   **No.** Under CFPB Regulation B (12 C.F.R. § 1002.9(c)), a creditor cannot silently close an incomplete application or treat an informal reminder as a Notice of Incompleteness (NOI). The email sent (“Upload the remaining documents”) failed all three mandatory regulatory requirements of 12 C.F.R. § 1002.9(c)(2).
2. **Compliant Options & Timing:**
   - **Option 1 (Notice of Incompleteness under § 1002.9(c)(2)):** Issue a compliant written NOI specifying the pay stub, setting a reasonable deadline, and stating that no further consideration will be given if not provided. If the applicant fails to respond by the deadline, the file may be closed with no further notice obligations. If the applicant supplies the pay stub, the 30-day clock to decide and notify under § 1002.9(a)(1)(i) begins upon completion.
   - **Option 2 (Adverse Action Notice under § 1002.9(a)(1)(ii) & (c)(1)(i)):** Deny the application for incompleteness within 30 days, delivering an adverse action notice containing the required ECOA disclosures (§ 1002.9(b)(1)) and enforcement agency contact.
3. **Missing Item as a Consumer Report Obtained by Creditor:** 
   **Yes, the answer changes significantly.** Under 12 C.F.R. § 1002.2(f) and Official Interpretation 2(f)-6, the creditor has a duty of reasonable diligence to obtain third-party reports that it regularly obtains itself. The creditor cannot send a § 1002.9(c)(2) NOI shifting the burden to the applicant, nor deny the application for applicant incompleteness under Comment 9(a)(1)-3.

---

### Legal & Regulatory Analysis

#### 1. Deficiency of the Initial Email
Under 12 C.F.R. § 1002.9(c)(2), a valid Notice of Incompleteness must:
- Be in writing (or compliant electronic format under E-SIGN, 15 U.S.C. § 7001(c));
- Specify the exact information needed (here, the recent pay stub);
- Designate a reasonable period of time for the applicant to provide the information; and
- Inform the applicant that failure to provide the requested information within that time will result in no further consideration being given to the application.

The informal email (“Upload the remaining documents”) omitted the specific item, the deadline, and the warning of closure. Consequently, closing the file based solely on this communication violates § 1002.9.

#### 2. Compliant Pathways & Timing
- **Path A — Send a Compliant Written Notice of Incompleteness (§ 1002.9(c)(1)(ii), (c)(2)):**
  - *Timing:* Under § 1002.9(c)(1), notice must be given within 30 days of receiving the incomplete application. If within the 30-day window, issue the NOI immediately; if already past 30 days, issue the NOI promptly to cure and establish a documented reasonable response period (typically 10–30 calendar days).
  - *Outcome:* If the applicant does not respond within the designated time, the creditor has no further notice obligations under § 1002.9. If the applicant provides the pay stub within the window, the creditor must evaluate the completed application and notify the applicant of approval, counteroffer, or denial within 30 days of receipt (§ 1002.9(a)(1)(i)).
- **Path B — Issue an Adverse Action Notice for Incompleteness (§ 1002.9(a)(1)(ii), (a)(2), Comment 9(a)(1)-3):**
  - The creditor may deny the application because it lacks sufficient data to make a credit decision, giving “application incomplete” as the specific reason for denial alongside the standard ECOA statement (§ 1002.9(b)(1)) and regulatory agency address.
- **Path C — Decision on Existing Record (Comment 9(a)(1)-4):**
  - If the file has sufficient data to make an adverse decision on creditworthiness grounds (independent of the missing pay stub), the creditor may deny on those specific credit grounds (not “incompleteness”).

#### 3. Different Rule for Creditor-Obtained Third-Party Information (Consumer Reports)
- **Creditor's Diligence Duty:** Under 12 C.F.R. § 1002.2(f) and Comment 2(f)-6, a completed application includes information the creditor regularly obtains itself (e.g., credit bureau reports). The creditor is legally required to exercise reasonable diligence to obtain this information promptly.
- **Incompleteness Rule Inapplicable:** Section 1002.9(c)(1) applies only to applications incomplete regarding *“matters that an applicant can complete.”* When the missing item is a consumer report the lender normally pulls, the creditor cannot send an NOI requiring the consumer to furnish the report or deny for applicant incompleteness.
- **Triggering Deadlines:** Once the creditor pulls the report, the application is deemed complete, triggering the 30-day notice clock under § 1002.9(a)(1)(i). If adverse action is taken based in whole or in part on information in the report, FCRA § 615(a) (15 U.S.C. § 1681m(a)) notice disclosures (credit score, key factors, CRA identity, dispute rights) are required in addition to ECOA disclosures.

---

### Concrete Action Items & Next Steps

#### Product & Systems Engineering
1. **Automate Compliant NOI Templates:** Update automated email/notification pipelines so document follow-ups dynamically inject: (a) itemized list of required missing documents, (b) explicit expiration timestamp/date (e.g., 14 days), and (c) required statutory warning: *“If you do not provide this information by [Date], no further consideration will be given to your application.”*
2. **Auto-Closure Logic:** Configure application status engines to only allow automated file closure without an adverse action notice if a valid § 1002.9(c)(2) notice was sent and the designated response period has expired without receipt of requested items.
3. **E-SIGN Verification:** Ensure electronic delivery of notices satisfies consumer consent requirements under E-SIGN (15 U.S.C. § 7001(c)).

#### Operations & Loan Processing
1. **Immediate Remediation:** For this specific applicant, immediately issue either a formal Notice of Incompleteness containing the 3 required elements or a formal Adverse Action Notice for incompleteness. Do not close the file without one of these notices.
2. **Segregate Third-Party Pulls:** Ensure operational workflows do not mark applications as “applicant incomplete” when delays are caused by vendor integrations (e.g., credit bureau API timeouts).

#### Legal & Compliance Review
1. **Template Audit:** Review all automated applicant communication copy across web, email, and SMS against 12 C.F.R. § 1002.9(c)(2) and Appendix C model forms.
2. **30-Day SLA Monitoring:** Verify reporting controls track elapsed days from initial receipt to prevent § 1002.9(a)(1) timing violations.

*(Assumptions: The creditor is subject to standard Regulation B consumer credit rules and has valid E-SIGN consent for email disclosures. This analysis is provided for internal product/compliance guidance and does not constitute formal legal advice to third parties.)*