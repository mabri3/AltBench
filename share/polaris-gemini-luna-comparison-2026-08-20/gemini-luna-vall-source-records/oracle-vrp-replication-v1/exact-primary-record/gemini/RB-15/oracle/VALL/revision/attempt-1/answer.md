**Decision**
No. Neither the marketplace nor the partner lender may use this routing rule.

**Creditor Status Under Regulation B**
* **Partner Lender:** Qualifies as a creditor under 12 CFR § 1002.2(l) because it regularly participates in credit decisions in the ordinary course of business, including setting credit terms and routing rules (Official Interpretation 2(l)-1).
* **Marketplace:** Qualifies as a creditor for purposes of §§ 1002.4(a) and (b) under 12 CFR § 1002.2(l) because it regularly selects creditors to whom requests for credit may be made and refers applicants (Official Interpretation 2(l)-2). Because the marketplace knew and jointly approved the rule before becoming involved, it does not qualify for the lack-of-knowledge shield in § 1002.2(l).

**Controlling Discrimination Rule**
* **12 CFR § 1002.4(a) (General Discrimination Rule):** A creditor shall not discriminate against an applicant on a prohibited basis regarding any aspect of a credit transaction (§ 1002.2(m)). Race is an express prohibited basis (§ 1002.2(z)).
* **Disparate Treatment:** Under § 1002.2(n), discrimination means treating an applicant less favorably than other applicants. Steering Black applicants exclusively to a higher-priced lender while routing similarly situated White applicants with identical credit facts to a lower-priced offer constitutes unlawful direct disparate treatment on a prohibited basis (Official Interpretation 4(a)-1, 4(a)-2.i.A).
* **Neutral Screens Do Not Cure Liability:** The absence of discriminatory or discouraging statements on the consumer-facing screens (§ 1002.4(b)) does not cure or relieve liability. Section 1002.4(a) applies to all dealings and credit practices without exception, regardless of whether a separate § 1002.4(b) violation exists (Official Interpretation 4(a)-1).

**Immediate Legal Duties vs. Prudent Controls**
1. **Immediate Legal Duty:**
   * **Cease Unlawful Routing:** Instantly disable and permanently remove the race-based routing logic across all production systems; route applications solely on permissible, non-prohibited criteria.
2. **Prudent Controls (Recommendations):**
   * **Data Segregation:** Implement data firewalls to ensure self-reported demographic information is isolated from routing, underwriting, and pricing engines.
   * **Governance & Testing:** Institute mandatory legal/compliance review and pre-deployment testing for all credit routing logic and partner integrations.

**Concrete Next Steps**
* **Product:** Immediately decouple demographic fields from routing rules and confirm the partner offer is available to all eligible applicants regardless of race.
* **Notices & Counsel Review:** In-house counsel should review historical transaction logs to evaluate exposure and determine whether notice obligations or remediation are required (assuming the rule ran in production).