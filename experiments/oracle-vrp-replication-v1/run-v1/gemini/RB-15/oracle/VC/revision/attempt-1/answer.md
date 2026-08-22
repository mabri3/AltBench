**Decision**
No. Neither the marketplace nor the partner lender may use this routing rule.

**Creditor Status Under Regulation B**
- **Partner Lender:** Qualifies as a creditor under 12 CFR § 1002.2(l) because it regularly participates in credit decisions, sets credit terms, and establishes routing/offer criteria.
- **Marketplace:** Qualifies as a creditor under 12 CFR § 1002.2(l) and Official Interpretation 2(l)-2 specifically for purposes of §§ 1002.4(a) and 1002.4(b) because it regularly refers applicants and selects creditors to whom credit requests may be made.
- **Shared Liability:** Because both entities knew and approved the routing rule before becoming involved in the transactions, neither is protected by § 1002.2(l)'s lack-of-knowledge standard.

**Controlling Discrimination Rule**
Under 12 CFR § 1002.4(a), a creditor shall not discriminate against an applicant on a prohibited basis regarding any aspect of a credit transaction:
- **Disparate Treatment on a Prohibited Basis:** Discrimination is defined as treating an applicant less favorably (§ 1002.2(n)), and race is an explicit prohibited basis (§ 1002.2(z)). Routing Black applicants solely to higher-price credit while routing similarly situated White applicants to lower-price credit constitutes direct, unlawful disparate treatment (see Comment 4(a)-2.i.A).
- **Neutral Screen Content:** The absence of discriminatory statements on screens avoids an oral/written discouragement violation under § 1002.4(b), but neutral messaging does not cure or defend substantive disparate treatment under § 1002.4(a) (Comment 4(a)-1).

**Immediate Product Actions & Legal Duties**
1. **Immediate Legal Duty (Halt Rule):** Instantly disable and remove the race-based routing rule in production. Ensure credit request routing and term-setting rely strictly on permissible, non-prohibited criteria.
2. **Notices & Counsel Review:** Product counsel must evaluate potential notice obligations for applicants routed to higher-price terms (noting specific adverse action mechanics arise outside the supplied text) and review partner agreements. *(Assumption: The rule was active in production; if caught pre-deployment, formally document rejection before release.)*

**Prudent Controls (Recommended)**
- **Data Firewalls:** Implement strict technical barriers separating self-reported demographic data from credit routing, pricing, and decisioning engines.
- **Portfolio Impact Audit:** Review historical routing to quantify affected applicants, assess differential pricing impacts, and determine remediation.
- **Fair Lending Governance:** Require formal compliance and legal sign-off for all credit routing logic, partner criteria, and algorithm updates.