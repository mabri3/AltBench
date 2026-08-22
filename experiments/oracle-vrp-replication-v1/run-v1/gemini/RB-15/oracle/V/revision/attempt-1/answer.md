**Decision**
No. Neither the marketplace nor the partner lender may use this routing rule.

**Creditor Status**
Under Regulation B (12 CFR § 1002.2(l)):
- **Partner Lender:** Qualifies as a creditor because it regularly participates in credit decisions and sets the terms of credit.
- **Marketplace:** Qualifies as a creditor for purposes of §§ 1002.4(a) and (b) because it regularly selects creditors to whom credit requests may be made and refers applicants.
- **Joint Liability:** Because both entities knew of and approved the rule before becoming involved in the transactions, both meet the statutory knowledge standard under § 1002.2(l).

**Controlling Discrimination Rule**
Under 12 CFR § 1002.4(a), a creditor shall not discriminate against an applicant on a prohibited basis (including race, § 1002.2(z)) regarding any aspect of a credit transaction (§ 1002.2(m)).
- **Disparate Treatment:** Treating an applicant less favorably than other applicants constitutes discrimination (§ 1002.2(n)). Steering Black applicants exclusively to higher-price credit while routing similarly situated White applicants to lower-price credit is unlawful disparate treatment under § 1002.4(a) (see Comment 4(a)-1 & Comment 4(a)-2.i.A).
- **Neutral Screen Copy:** The fact that screens contain no discriminatory statements under § 1002.4(b) and do not explain offer differences does not excuse or cure substantive disparate treatment under § 1002.4(a).

**Legal Duties vs. Prudent Recommendations**

1. **Immediate Legal Duty:**
   - **Cease Routing Rule Immediately:** Instantly disable and remove the race-based routing rule across production systems. Route credit requests solely on permissible, non-prohibited criteria.

2. **Prudent Controls (Recommended):**
   - **Data Firewalls:** Decouple and isolate demographic data from credit routing, pricing, and matching logic.
   - **Historical Impact Audit:** Conduct a fair lending audit of past routed requests to quantify affected consumers and determine potential remediation.
   - **Governance Controls:** Establish mandatory legal and compliance pre-approval workflows for all routing rules, partner criteria, and algorithm changes.

**Concrete Next Steps**
- **Product:** Disable the rule immediately; verify that no demographic fields feed into routing/decision engines.
- **Notices & Counsel Review:** Counsel must evaluate remediation exposure, partner contracts, and any applicable notice obligations. (*Assumption:* The rule was active in production; if identified in pre-launch testing, document the rejection prior to release.)