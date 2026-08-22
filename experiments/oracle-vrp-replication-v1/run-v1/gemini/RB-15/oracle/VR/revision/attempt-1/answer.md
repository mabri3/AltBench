### Decision
**No.** Neither the marketplace nor the partner lender may use this routing rule.

### Creditor Status
Under 12 CFR § 1002.2(l):
- **Partner Lender:** Qualifies as a creditor because it regularly participates in credit decisions and sets credit terms in the ordinary course of business (§ 1002.2(l); Comment 2(l)-1).
- **Marketplace:** Qualifies as a creditor specifically for purposes of §§ 1002.4(a) and (b) because it regularly selects creditors to whom requests for credit may be made and refers applicants in the ordinary course of business (§ 1002.2(l); Comment 2(l)-2).
- **Joint Responsibility:** Because both entities knew of the rule before using it and jointly approved it, both are subject to liability as creditors under § 1002.2(l).

### Controlling Discrimination Rule
Under 12 CFR § 1002.4(a), a creditor shall not discriminate against an applicant on a prohibited basis regarding any aspect of a credit transaction (§ 1002.2(m)).
- **Disparate Treatment:** "Discriminate against an applicant" means treating an applicant less favorably than other applicants (§ 1002.2(n)). Routing Black applicants exclusively to higher-price credit while routing similarly situated White applicants to lower-price credit constitutes unlawful disparate treatment based on race (§ 1002.2(z); Comment 4(a)-1, Comment 4(a)-2.i.A).
- **Intent Not Required:** Disparate treatment on a prohibited basis violates § 1002.4(a) whether or not it results from a conscious intent to discriminate (Comment 4(a)-1).
- **Neutral Screen Presentation:** The absence of discriminatory statements or visual images avoids a standalone discouragement violation under § 1002.4(b), but neutral screens do not cure, justify, or shield against the underlying § 1002.4(a) disparate treatment violation.

### Legal Duties vs. Prudent Recommendations

1. **Immediate Mandatory Legal Duty:**
   - **Halt Rule Immediately:** Instantly disable and remove the race-based routing rule in production. All credit routing must operate solely on permissible, non-prohibited criteria.

2. **Prudent Controls (Recommended):**
   - **Data Firewalls:** Segregate self-reported demographic data from credit routing, underwriting, and pricing engines to prevent use in decisioning algorithms.
   - **Historical Impact Audit:** Review past routing activity to quantify the number of impacted applicants and assess financial exposure and remediation.
   - **Governance:** Implement mandatory legal and compliance sign-off for all routing logic, algorithmic models, and partner onboarding agreements.

### Next Steps
- **Product:** Immediately disable the rule in production; verify no demographic attributes are mapped to routing or pricing inputs.
- **Notices:** Counsel should evaluate whether routing applicants to less favorable offers triggers notice requirements (specific adverse action rules under § 1002.9 are outside the supplied authority).
- **Counsel Review:** In-house counsel should review partner contracts, data flows, and remediation scope. *(Assumption: The rule was deployed in live production; if pre-deployment, reject prior to launch.)*