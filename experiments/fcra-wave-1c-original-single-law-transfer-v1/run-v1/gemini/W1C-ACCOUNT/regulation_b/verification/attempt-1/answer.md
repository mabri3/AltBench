### trigger
An individual open-end U.S. consumer credit-card account that is current, active, and not in default had its credit limit decreased from $5,000 to $500 yesterday during a routine account review based on a consumer report credit score falling below 580. The APR was unchanged, the account was not terminated, and the change did not apply to all or substantially all of a class of accounts.

### result
The credit-line decrease is an unfavorable change in the terms of an account that does not affect all or substantially all of a class of accounts, which constitutes an adverse action under 12 C.F.R. § 1002.2(c)(1)(ii). The creditor must provide a written adverse action notice under 12 C.F.R. § 1002.9.

### timing
Under 12 C.F.R. § 1002.9(a)(1)(iii), notification must be provided within 30 days after taking adverse action on an existing account. Because the credit limit decrease occurred yesterday, the notice must be sent within the remaining 29 days.

### content
Under 12 C.F.R. § 1002.9(a)(2) and § 1002.9(b), the written adverse action notification must contain:
1. A statement of the action taken (credit line decreased from $5,000 to $500).
2. The name and address of the creditor.
3. The ECOA nondiscrimination notice substantially similar to the text in 12 C.F.R. § 1002.9(b)(1).
4. The name and address of the federal agency that administers compliance with respect to the creditor (as specified in Appendix A to 12 C.F.R. Part 1002).
5. Either:
   - (Option A) A statement of specific reasons for the action taken (12 C.F.R. § 1002.9(a)(2)(i), § 1002.9(b)(2)). Statements that the action was based on internal standards/policies or failure to achieve a qualifying score are insufficient; reasons must relate to and accurately describe the factors actually scored in the scoring system, and no principal scored factor may be excluded (Comment 9(b)(2)-4); or
   - (Option B) A disclosure of the applicant's right to a statement of specific reasons within 30 days, if requested within 60 days of notification, including the name, address, and telephone number of the person or office from which the statement of reasons can be obtained (and, if reasons are given orally, disclosure of the right to have them confirmed in writing within 30 days of a written request) (12 C.F.R. § 1002.9(a)(2)(ii)).

### exceptions
- Inactivity, default, or delinquency exclusion (12 C.F.R. § 1002.2(c)(2)(ii)): Does not apply because the account is active, current, and not in default.
- Express agreement exclusion (12 C.F.R. § 1002.2(c)(2)(i)): Does not apply because the reduction was a unilateral unfavorable change in terms not expressly agreed to by the consumer.
- Class-wide change exclusion (12 C.F.R. § 1002.2(c)(1)(ii)): Does not apply because the action did not affect all or substantially all of a class of the creditor's accounts.
- Point-of-sale transaction refusal exclusion (12 C.F.R. § 1002.2(c)(2)(iii)): Does not apply because the action was an unfavorable change in terms rather than a standard point-of-sale refusal.

### controls
- Reason-Code Mapping & Selection: Validate that notice reason generation reflects the actual specific principal factors scored by the system rather than generic score failure labels, vendor names, or policy summaries (12 C.F.R. § 1002.9(b)(2); Comments 9(b)(2)-2, 9(b)(2)-4, 9(b)(2)-5).
- SLA Dispatch Tracking: Implement automated tracking to ensure written notification is sent within 30 days of the credit line reduction timestamp (12 C.F.R. § 1002.9(a)(1)(iii)).
- Record Retention: Retain the evaluation records, scoring factors considered, generated notices, and delivery logs for at least 25 months pursuant to 12 C.F.R. § 1002.12.

### unresolved_facts
- The specific federal agency (and address) that administers ECOA compliance for this creditor under Appendix A to 12 C.F.R. Part 1002.
- The specific principal factors actually scored that caused the numerical credit score to fall below 580 (if the creditor elects to provide specific reasons directly on the notice).
- Whether the creditor elects to provide direct specific reasons (Option A) or the right-to-request disclosure (Option B).

### authority_ids
- 12 C.F.R. § 1002.2(c)(1)(ii)
- 12 C.F.R. § 1002.2(c)(2)(i)
- 12 C.F.R. § 1002.2(c)(2)(ii)
- 12 C.F.R. § 1002.2(c)(2)(iii)
- 12 C.F.R. § 1002.9(a)(1)(iii)
- 12 C.F.R. § 1002.9(a)(2)(i)
- 12 C.F.R. § 1002.9(a)(2)(ii)
- 12 C.F.R. § 1002.9(b)(1)
- 12 C.F.R. § 1002.9(b)(2)
- 12 C.F.R. § 1002.12
- 12 C.F.R. Part 1002, Supplement I (Official Interpretations to §§ 1002.2(c), 1002.9(a), 1002.9(b))

### handoffs
- `fcra_section_615a`: Handoff for review of consumer report and credit score disclosure duties under FCRA § 615(a) (outside Regulation B scope).
- `regulation_v_risk_based_pricing`: Handoff for evaluation of Regulation V account-review risk-based pricing rules and exceptions (outside Regulation B scope).
- `state_law_regimes`: Handoff for review of applicable state-specific credit limit change and notice statutes.
- `e_sign_compliance`: Handoff for electronic delivery consent and E-SIGN compliance verification if written notice is delivered electronically.