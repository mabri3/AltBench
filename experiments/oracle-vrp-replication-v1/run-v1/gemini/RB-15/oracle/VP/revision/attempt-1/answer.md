**Decision**
No. Neither the marketplace nor the partner lender may use this routing rule.

**Creditor Status Under Regulation B (§ 1002.2(l))**
- **Partner Lender:** Qualifies as a creditor under 12 CFR § 1002.2(l) because it regularly participates in credit decisions and sets credit and offer terms.
- **Marketplace:** Qualifies as a creditor for purposes of the general discrimination rule under 12 CFR § 1002.2(l) and Official Staff Interpretation 2(l)-2 because it regularly selects creditors to whom requests for credit may be made and refers applicants. Because the marketplace had actual prior knowledge and jointly approved the rule, it does not qualify for third-party violation shielding under § 1002.2(l).

**Controlling Discrimination Rule (§ 1002.4(a))**
- **Unlawful Disparate Treatment:** Under 12 CFR § 1002.4(a), a creditor shall not discriminate against an applicant on a prohibited basis (including race under § 1002.2(z)) regarding any aspect of a credit transaction (§ 1002.2(m)). Steering Black applicants exclusively to a higher-price lender while routing similarly situated White applicants to lower-price terms constitutes unlawful disparate treatment on a prohibited basis (see Comment 4(a)-1, Comment 4(a)-2.i.A, and Comment 4(a)-2.ii).
- **Neutral Screen Content:** The absence of discriminatory statements on consumer-facing screens does not cure or shield this practice. While neutral text avoids a standalone discouragement violation under 12 CFR § 1002.4(b), the general discrimination rule under § 1002.4(a) covers all dealings without exception.

**Immediate Product Action & Legal Duties**
1. **Halt Rule Immediately:** Instantly disable and remove the race-based routing rule in production. Route applicants solely on permissible, non-prohibited criteria.
2. **Disconnect Demographic Inputs:** Remove race and all self-reported demographic data fields from routing, pricing, and decisioning pipelines.

**Prudent Controls (Recommendations)**
- **Data Quarantining:** Implement architectural firewalls ensuring demographic data cannot be accessed by routing or pricing engines.
- **Historical Portfolio Audit:** Audit past applications routed under this rule to identify affected consumers, calculate price differentials, and determine remediation scope.
- **Fair Lending Governance:** Require formal compliance and legal sign-off for all routing algorithms, partner rules, and integration contracts.

**Next Steps & Review**
- **Product:** Verify complete decommissioning of the rule in production and test routing logic with neutral parameters.
- **Notices:** Evaluate whether steering applicants to less favorable terms triggers notice obligations (specific adverse action notice rules are outside the supplied text excerpt).
- **Counsel Review:** In-house counsel must review partner agreements, data sharing arrangements, and regulatory remediation exposure. *(Assumption: The rule was active in production; if caught prior to release, document the rejection and update deployment controls.)*