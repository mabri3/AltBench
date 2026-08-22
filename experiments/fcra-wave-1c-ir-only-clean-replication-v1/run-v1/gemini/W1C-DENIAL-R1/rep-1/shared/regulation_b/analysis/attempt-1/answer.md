# Internal Markdown Record: Regulation B Analysis

### trigger
Completed application for a U.S. consumer-purpose, unsecured, closed-end personal loan received on July 1, followed by an internal denial decision on July 10 without a counteroffer (12 CFR § 1002.2(c)(1)(i)).

### result
The creditor must provide a written adverse action notice under 12 CFR § 1002.9(a)(1)(i) and (a)(2). The statement of reasons must accurately describe the actual principal reasons for the denial—specifically: (1) deposit-account history reflecting four overdrafts in six months, and (2) verified debt-to-income ratio of 48% (12 CFR § 1002.9(b)(2); Supplement I, comments 9(b)(2)-1, 9(b)(2)-2, 9(b)(2)-7). Disclosing or substituting the disparate Experian credit score key factors in place of the actual principal denial reasons is prohibited under Regulation B.

### timing
Under 12 CFR § 1002.9(a)(1)(i) and Supplement I, comment 9(a)(1)-1, notification of adverse action must be given within 30 days after receiving a completed application. Because the completed application was received on July 1, the notice deadline is July 31.

### content
Under 12 CFR § 1002.9(a)(2) and (b), the written notice must contain:
1. A statement of the action taken (credit denial).
2. The name and address of the creditor.
3. The ECOA anti-discrimination notice substantially similar to the statutory text in 12 CFR § 1002.9(b)(1).
4. The name and address of the creditor's primary Federal compliance administration agency.
5. Either:
   - (a) A statement of specific principal reasons for the denial (four overdrafts in six months and 48% debt-to-income ratio) (12 CFR § 1002.9(a)(2)(i), (b)(2)); or
   - (b) A disclosure of the applicant's right to receive a statement of specific reasons within 30 days if requested within 60 days of notification, including the name, address, and telephone number of the office providing the statement, and the right to written confirmation within 30 days if provided orally (12 CFR § 1002.9(a)(2)(ii)).

### exceptions
None. The application is complete, not an unaccepted counteroffer, not an existing account, not business credit, and not subject to incomplete application notice procedures under 12 CFR § 1002.9(c).

### controls
1. **Underwriting & Notice Traceability:** Validate and log that the adverse action notice pipeline maps to the actual decision components (deposit account overdrafts and verified DTI) rather than bureau score factors.
2. **Record Retention:** Under 12 CFR § 1002.12(b)(1), preserve for at least 25 months from the notice date: the application, all evaluation materials (deposit records, DTI verification, consumer report/score), copies of the written action notice and statement of specific reasons, and any applicant statements alleging a violation.

### unresolved_facts
- The specific identity and address of the creditor's primary Federal supervisory agency (required for the § 1002.9(b)(1) disclosure).
- The intended delivery channel (e.g., postal mail vs. electronic delivery).

### authority_ids
- 12 CFR § 1002.2(c)(1)(i)
- 12 CFR § 1002.9(a)(1)(i)
- 12 CFR § 1002.9(a)(2)
- 12 CFR § 1002.9(b)(1)
- 12 CFR § 1002.9(b)(2)
- 12 CFR Part 1002, Supplement I, Paragraph 9(a)(1), Comment 1
- 12 CFR Part 1002, Supplement I, Paragraph 9(b)(1), Comment 1
- 12 CFR Part 1002, Supplement I, Paragraph 9(b)(2), Comments 1, 2, 7
- 12 CFR § 1002.12(b)(1)

### handoffs
- `fcra_regime`: Handoff for FCRA § 615(a) adverse action notice duties, including Experian CRA contact information, free consumer report and dispute rights, and credit score disclosures (numerical score, score range, score date, top 4 key factors plus enquiries as the 5th factor, and scoring entity name).
- `e_sign_regime`: Handoff for electronic delivery compliance and consumer consent validation under the E-SIGN Act if delivering notices digitally.