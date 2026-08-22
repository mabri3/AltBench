# Source-Grounded Claim Check & Legal Analysis

## Claim Verification Ledger

| # | Draft Claim | Authority Identifier & Excerpt | Status | Required Correction / Note |
|---|---|---|---|---|
| 1 | **Neither marketplace nor partner lender may use the race-based routing rule.** | **12 C.F.R. § 1002.4(a)**: "A creditor shall not discriminate against an applicant on a prohibited basis regarding any aspect of a credit transaction." | **Supported** | None. The rule violates § 1002.4(a). |
| 2 | **Partner Lender qualifies as a creditor.** | **12 C.F.R. § 1002.2(l)**: "'Creditor' means a person who, in the ordinary course of business, regularly participates in a credit decision, including setting the terms of the credit." | **Supported** | None. Partner lender sets terms and participates in credit decisions. |
| 3 | **Marketplace qualifies as a creditor for discrimination rules.** | **12 C.F.R. § 1002.2(l)** & **Comment 2(l)-2**: "For purposes of §§ 1002.4(a) and (b), the term creditor also includes a person who, in the ordinary course of business, regularly refers applicants... or selects or offers to select creditors..." | **Supported** | Explicitly clarify that marketplace is a creditor specifically for purposes of §§ 1002.4(a) and (b). |
| 4 | **Both entities share liability due to prior knowledge.** | **12 C.F.R. § 1002.2(l)**: "A person is not a creditor regarding any violation... committed by another creditor unless the person knew or had reasonable notice of the act, policy, or practice... before becoming involved..." | **Supported** | Fixed facts state both companies knew and approved the rule before using it, satisfying the knowledge standard. |
| 5 | **Routing Black applicants to higher-price offers and White applicants to lower-price offers is unlawful discrimination.** | **12 C.F.R. §§ 1002.2(n), 1002.2(z), 1002.4(a)**; **Comment 4(a)-1 & 4(a)-2.i.A**: Disparate treatment exists where a creditor provides less favorable terms/products to minority applicants than similarly situated nonminority applicants. | **Supported** | Direct disparate treatment on a prohibited basis (race) across credit transaction aspects (§ 1002.2(m)). |
| 6 | **Neutral screen language / absence of race statements does not shield the practice.** | **12 C.F.R. § 1002.4(a)** & **Comment 4(a)-1**: Covers all dealings without exception. **§ 1002.4(b)** governs discouragement statements. | **Supported** | The lack of discriminatory statements under § 1002.4(b) does not cure illegal disparate treatment in routing under § 1002.4(a). |
| 7 | **Adverse action notice review under Regulation B.** | *Omitted from supplied authority (RB-15)*. | **Unresolved / Outside Scope** | Note that adverse action rules (§ 1002.9) are outside the supplied text; label notice review as an unsupplied/prudent issue rather than confirmed supplied authority. |
| 8 | **Prudent controls vs. Legal duties.** | **12 C.F.R. § 1002.4(a)** mandates non-discrimination; technical controls (firewalls, audits, sign-offs) are recommendations. | **Supported** | Distinguish strict legal duty (halting race routing) from prudent risk management (audits, firewalls). |

---

## Synthesized Legal Counsel Response

### 1. Legal Conclusion & Permissibility
Neither the marketplace nor the partner lender may use this routing rule. The rule constitutes direct disparate treatment on a prohibited basis (race) in violation of **12 C.F.R. § 1002.4(a)**.

### 2. Creditor Status & Allocation of Responsibility
- **Partner Lender:** A general **creditor** under **§ 1002.2(l)** because it regularly participates in credit decisions and sets credit/routing terms.
- **Marketplace:** A **creditor for purposes of §§ 1002.4(a) and (b)** under **§ 1002.2(l)** and **Official Interpretation 2(l)-2** because it regularly selects creditors and refers applicants.
- **Knowledge & Joint Liability:** Under **§ 1002.2(l)**, a person is liable for another creditor's violation if they knew or had reasonable notice of the practice before becoming involved. Because both parties jointly developed, approved, and knew of the race-based rule prior to implementation, both face direct liability under § 1002.4(a).

### 3. Controlling Discrimination Standard
- **Direct Disparate Treatment:** Under **§ 1002.4(a)** and **§ 1002.2(n)**, treating applicants less favorably based on race across any aspect of a credit transaction (**§ 1002.2(m)**) is illegal. Steering Black applicants to higher-priced lenders while directing similarly situated White applicants to lower-priced offers directly parallels the disparate treatment prohibited in **Comment 4(a)-2.i.A**.
- **Neutral Screen Language:** The absence of discriminatory text or explanations on user-facing screens does not insulate the parties. While § 1002.4(b) separately prohibits discriminatory oral/written statements, § 1002.4(a) applies to all credit practices and transactions regardless of screen messaging (**Comment 4(a)-1**).

### 4. Action Plan: Legal Duties vs. Prudent Controls
- **Immediate Legal Duty:**
  - **Deactivate Rule:** Immediately disable the race-based routing parameter in production. Route applicants solely on legitimate, non-prohibited creditworthiness and product eligibility criteria.
- **Prudent Product & Compliance Controls:**
  - **Data Segregation:** Remove self-reported race inputs from all routing and pricing logic pipelines.
  - **Remediation & Portfolio Audit:** Audit historical transaction logs to identify impacted consumers who received higher-priced offers due to the rule.
  - **Notices & Legal Review:** Outside the supplied excerpts, counsel should review whether steering/differential routing triggered adverse action notice duties and review partner contractual indemnities.