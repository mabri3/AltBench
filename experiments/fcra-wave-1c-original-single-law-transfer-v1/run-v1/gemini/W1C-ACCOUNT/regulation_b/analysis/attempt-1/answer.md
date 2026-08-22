### trigger
An individual open-end consumer credit card account that is current, active, and not in default had its credit line decreased from $5,000 to $500 during a routine account review based on a consumer report score falling below 580, where the action did not affect all or substantially all of a class of accounts.

### result
The credit line decrease is an unfavorable change in terms on an existing account and constitutes an **adverse action** under 12 C.F.R. § 1002.2(c)(1)(ii). The creditor must provide a written adverse action notice under 12 C.F.R. § 1002.9.

### timing
Written notification must be provided within **30 days after taking adverse action on an existing account** (12 C.F.R. § 1002.9(a)(1)(iii)). Because the line reduction occurred yesterday, the notice must be sent within the remaining 29 days.

### content
Under 12 C.F.R. § 1002.9(a)(2) and § 1002.9(b), the written notice must contain:
1. **Statement of Action Taken:** A clear statement of the action (reduction of credit line from $5,000 to $500).
2. **Creditor Information:** The name and address of the creditor.
3. **ECOA Nondiscrimination Statement:** The standard ECOA disclosure substantially similar to the statutory text in 12 C.F.R. § 1002.9(b)(1).
4. **Federal Agency Information:** The name and address of the federal agency administering compliance for the creditor.
5. **Statement of Reasons or Right to Request:**
   - *Option A:* A statement of the specific principal reason(s) for the action taken (12 C.F.R. § 1002.9(a)(2)(i), (b)(2)). Statements simply indicating that the applicant failed to achieve a qualifying score or that internal standards were not met are insufficient. Reasons must relate to the factors actually considered/scored.
   - *Option B:* A disclosure of the applicant's right to receive a statement of specific reasons within 30 days if requested within 60 days of notification, including the name, address, and telephone number of the person or office from which reasons can be obtained (12 C.F.R. § 1002.9(a)(2)(ii)).

### exceptions
- **Inactivity, Default, or Delinquency Exclusion (12 C.F.R. § 1002.2(c)(2)(ii)):** Does not apply because the account was active, current, and not in default.
- **Express Agreement (12 C.F.R. § 1002.2(c)(2)(i)):** Does not apply because the reduction was unilateral and not expressly agreed to by the consumer.
- **Class-wide Change (12 C.F.R. § 1002.2(c)(1)(ii)):** Does not apply because the change did not affect all or substantially all of a class of the creditor's accounts.

### controls
- **Reason-Code Mapping:** Ensure the model or rules engine maps the credit evaluation to the actual specific principal factors scored, rather than generating generic failure labels or vendor descriptions.
- **Notice Generation & SLA Dispatch:** Implement automated dispatch within the 30-day timeline anchored to the credit limit reduction timestamp.
- **Record Retention:** Retain records of the account review evaluation, score factors considered, notice generated, and delivery confirmation pursuant to 12 C.F.R. § 1002.12.

### unresolved_facts
- The identity of the creditor's primary federal enforcement agency required for the ECOA notice.
- The specific principal scored factors underlying the score reduction needed if the creditor elects to provide specific reasons directly on the notice.
- Whether the creditor elects direct reason disclosure (Option A) or right-to-request disclosure (Option B).

### authority_ids
- 12 C.F.R. § 1002.2(c)(1)(ii)
- 12 C.F.R. § 1002.2(c)(2)(i)
- 12 C.F.R. § 1002.2(c)(2)(ii)
- 12 C.F.R. § 1002.9(a)(1)(iii)
- 12 C.F.R. § 1002.9(a)(2)(i)-(ii)
- 12 C.F.R. § 1002.9(b)(1)
- 12 C.F.R. § 1002.9(b)(2)
- 12 C.F.R. Part 1002, Supplement I (Official Interpretations to §§ 1002.2(c), 1002.9(a), 1002.9(b))

### handoffs
- `fcra_section_615a`: Handoff for review of adverse action duties triggered by the use of a consumer report and credit score under FCRA § 615(a) (CRA disclosures, dispute rights, free report right, credit score, score scale, scoring date, and key factors).
- `regulation_v_risk_based_pricing`: Handoff for analysis of whether Regulation V account-review pricing rules (12 C.F.R. § 1022.72(e)) apply (or are exempted under § 1022.74(a)).
- `state_law_regimes`: Handoff for review of state-level notice and credit limit adjustment requirements.
- `e_sign_compliance`: Handoff for electronic delivery consent verification if the notice is transmitted electronically.