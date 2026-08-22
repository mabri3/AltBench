### Legal Assessment & Claim Verification Ledger

**Scope & Applicable Authority:** 12 CFR Part 1002 (Regulation B), specifically §§ 1002.2(l), 2(m), 2(n), 2(z), 1002.4(a), 1002.4(b), and their corresponding Official Staff Interpretations (Supplement I).

---

### 1. Substantive Legal Conclusions

* **Permissibility of Routing Rule:** **No.** Neither the marketplace nor the partner lender may use this routing rule. 
* **Creditor Status:**
  * **Partner Lender:** A creditor under **12 CFR § 1002.2(l)** because it regularly participates in credit decisions and sets credit/offer terms.
  * **Marketplace:** A creditor for purposes of the general discrimination rule (**12 CFR § 1002.4(a)**) under **12 CFR § 1002.2(l)** and **Comment 2(l)-2**, because it regularly selects creditors to whom credit requests may be made and refers applicants. Furthermore, because the marketplace had actual prior knowledge and jointly approved the practice, it does not qualify for third-party violation shielding under **12 CFR § 1002.2(l)**.
* **Controlling Discrimination Rule:** Under **12 CFR § 1002.4(a)**, a creditor shall not discriminate against an applicant on a prohibited basis (including race, **§ 1002.2(z)**) regarding any aspect of a credit transaction (**§ 1002.2(m)**). Routing Black applicants exclusively to higher-priced credit while directing similarly situated White applicants to lower-priced credit constitutes unlawful disparate treatment (**Comment 4(a)-1**, **Comment 4(a)-2.i.A**, **Comment 4(a)-2.ii**).
* **Effect of Neutral Screen Language:** The absence of discriminatory text or statements on the consumer-facing screens does not cure or exempt the practice. While neutral screens may avoid a standalone discouragement violation under **12 CFR § 1002.4(b)**, the substantive routing mechanism violates **12 CFR § 1002.4(a)**, which covers all dealings and practices without exception (**Comment 4(a)-1**).

---

### 2. Source-Grounded Claim Verification Ledger

| # | Draft Claim | Section / Official Comment Identifier & Text Excerpt | Status | Analysis & Required Correction |
|---|---|---|---|---|
| **1** | **Decision:** Neither the marketplace nor the partner lender may use this routing rule. | **12 CFR § 1002.4(a)**: *"A creditor shall not discriminate against an applicant on a prohibited basis regarding any aspect of a credit transaction."* | **Supported** | Accurate. The rule directly conditions offer terms and creditor selection on race (**§ 1002.2(z)**). |
| **2** | **Partner Creditor Status:** Partner lender qualifies as a creditor by participating in credit decisions and setting terms. | **12 CFR § 1002.2(l)**: *"Creditor means a person who, in the ordinary course of business, regularly participates in a credit decision, including setting the terms of the credit."* | **Supported** | Accurate and grounded directly in the general definition of creditor. |
| **3** | **Marketplace Creditor Status:** Marketplace qualifies as a creditor for referral/selection and shared liability. | **12 CFR § 1002.2(l)** & **Comment 2(l)-2**: *"For purposes of §§ 1002.4(a) and (b), the term creditor also includes a person who... regularly refers applicants... or selects or offers to select creditors..."* and *"knew or had reasonable notice of the act... before becoming involved."* | **Supported** | Accurate. The marketplace regularly selects lenders and had prior knowledge/joint approval. |
| **4** | **Disparate Treatment Violation:** Steering Black applicants to higher-priced credit while routing White applicants to lower-priced credit is illegal discrimination. | **12 CFR § 1002.4(a)**; **Comment 4(a)-1**; **Comment 4(a)-2.i.A**: *"Disparate treatment would exist... [if] A creditor provides information only on 'subprime' and similar products to minority applicants... but provides information on a wider variety of mortgage products to similarly situated nonminority applicants."* | **Supported** | Directly supported by the rule and Official Staff Commentary example. |
| **5** | **Effect of Screen Content:** Neutral screens and lack of explanatory text. | **12 CFR § 1002.4(a)** & **Comment 4(a)-1**: *"The general rule... covers all dealings, without exception... whether or not addressed by other provisions..."* | **Missing in Draft** | **Correction:** Explicitly note that neutral screens do not insulate the parties from liability under § 1002.4(a), even if no oral/written statement violates § 1002.4(b). |
| **6** | **Immediate Legal Duty (Halt Rule):** Must immediately disable the race-based routing rule. | **12 CFR § 1002.4(a)**: Cease non-compliant disparate treatment in credit transactions. | **Supported** | Correctly identified as an immediate mandatory legal duty. |
| **7** | **Adverse Action Notice Review:** Requirement to review adverse action notice obligations under Regulation B. | *(Not in supplied excerpt)*: Provisions governing adverse action notices (e.g., § 1002.9) were omitted from the provided authority. | **Unresolved / Outside Supplied Authority** | **Correction:** Clarify that while evaluating adverse action notice obligations is a standard regulatory workflow, specific notice rules are outside the supplied text excerpt (RB-15). |
| **8** | **Prudent Controls:** Data firewalls, historical impact audit, and fair lending governance. | **Internal Teaching Aid / Prudent Practice**: Not explicit statutory commands in the supplied text. | **Supported (as Prudent Controls)** | Properly distinguished as recommended compliance risk controls rather than express statutory mandates in the packet. |

---

### 3. Action Plan & Next Steps

1. **Immediate Product Action:**
   * **Halt Routing Rule:** Instantly remove the race parameter from the routing logic and deploy a neutral routing model based strictly on permissible, non-prohibited creditworthiness/product criteria.
   * **Data Pipeline Disconnect:** Ensure self-reported demographic data fields are quarantined from all automated routing and pricing pipelines.
2. **Notices & Impact Assessment:**
   * Audit all past transactions routed under this rule to identify affected applicants and assess potential remediation or notification requirements under applicable credit reporting/notice rules.
3. **Counsel Review:**
   * Review partner integration contracts, data sharing protocols, and governance sign-off procedures to ensure no joint algorithm utilizes prohibited bases.