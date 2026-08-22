### trigger
Adverse action (final denial) taken on a completed consumer credit application at an automated cash-flow underwriting stage (following automated fraud approval and prior to an unused credit bureau stage) based on recurring negative month-end balances and two recent nonsufficient-funds (NSF) events, with no manual or judgmental review.

### result
1. **Unused Bureau Stage:** No, the creditor is not required to run the unused bureau stage. Under Regulation B, when an application is evaluated in a sequential workflow and fails a substantive underwriting stage, the evaluation is complete upon denial; the creditor does not need to execute downstream stages or pull unneeded third-party reports.
2. **Regulation B Notice Reasons:** The notice must disclose the specific principal reasons that actually caused the adverse action from the component the applicant failed. Specifically, disclose: (a) recurring negative month-end balances (or low/negative deposit balances) and (b) recent nonsufficient-funds (NSF) / overdraft activity. Do not include credit bureau-related reasons, score explanations, or generic policy failure statements.
3. **Product Recording Requirements:** The product must log and retain the complete application, the input transaction/cash-flow evaluation data, decision rules/models and thresholds applied, audit logs showing the pipeline halted prior to the bureau stage, the mapped reason codes/descriptions, and a copy or delivery record of the written adverse action notice.

### timing
Under 12 C.F.R. § 1002.9(a)(1)(i) and Official Interpretation 9(a)(1)-1, written notification of adverse action must be provided within 30 days after receiving the completed application.

### content
Under 12 C.F.R. § 1002.9(a)(2) and § 1002.9(b)(1)–(2), the written adverse action notice must contain:
1. A statement of the action taken (credit denied);
2. The name and address of the creditor;
3. The statutory ECOA notice regarding section 701(a) of the Act (substantially similar to 12 C.F.R. § 1002.9(b)(1));
4. The name and address of the appropriate federal agency administering compliance for the creditor; and
5. Either:
   - A statement of specific principal reasons for the action taken (accurately describing the cash-flow factors: recurring negative balances and NSF events; generally no more than four reasons per Comment 9(b)(2)-1); or
   - A disclosure of the applicant's right to receive a statement of specific reasons within 30 days of a request submitted within 60 days of notification, including the contact details of the responsible office and right to written confirmation of oral statements (12 C.F.R. § 1002.9(a)(2)(ii)).

### exceptions
No exceptions apply to eliminate or alter notice requirements under the fixed facts (e.g., this is not an incomplete application under § 1002.9(c), a telephone application with uncollectible address details under Comment 9(a)(1)-7, an unaccepted counteroffer under § 1002.9(a)(1)(iv), or a business credit application).

### controls
1. **Reason Mapping & Translation Validation:** Validate that automated cash-flow rule triggers reliably map to precise, accurate consumer-facing adverse action descriptions (e.g., negative balances and NSF events) without defaulting to uninformative labels (e.g., "internal score failure" or "policy decline") (12 C.F.R. § 1002.9(b)(2), Comment 9(b)(2)-2).
2. **Pipeline Stage Guardrails:** Maintain automated execution stops ensuring that once an application is denied at the cash-flow stage, downstream bureau pulls and credit score inquiries are systematically suppressed.
3. **Record Retention Controls:** In accordance with 12 C.F.R. § 1002.12, retain application records, cash-flow inputs, stage-stop logs, reason mappings, and notice delivery logs for at least 25 months after notification, ensuring application closure in the workflow does not purge compliance records.

### unresolved_facts
- Whether the creditor's notice template directly provides the specific reasons or provides the statutory right-to-request disclosure option under § 1002.9(a)(2)(ii).
- The specific federal supervisory agency name and address applicable to the creditor for inclusion in the ECOA notice.

### authority_ids
- 12 C.F.R. § 1002.9(a)(1)(i)
- 12 C.F.R. § 1002.9(a)(2)
- 12 C.F.R. § 1002.9(b)(1)
- 12 C.F.R. § 1002.9(b)(2)
- 12 C.F.R. pt. 1002, Supp. I, Comment 9(a)(1)-1
- 12 C.F.R. pt. 1002, Supp. I, Comment 9(b)(2)-1
- 12 C.F.R. pt. 1002, Supp. I, Comment 9(b)(2)-2
- 12 C.F.R. pt. 1002, Supp. I, Comment 9(b)(2)-4
- 12 C.F.R. pt. 1002, Supp. I, Comment 9(b)(2)-7
- 12 C.F.R. pt. 1002, Supp. I, Comment 9(b)(2)-8
- 12 C.F.R. § 1002.12

### handoffs
- **Fair Credit Reporting Act (FCRA) Review:** Confirm that no consumer reporting agency data or credit score was ordered, ingested, or used, ensuring no FCRA § 615(a) or risk-based pricing disclosures are required.
- **State Law & Fair Lending Review:** Refer to counsel to confirm any state-specific adverse action disclosure requirements and ensure cash-flow algorithmic metrics undergo standard fair lending testing.