### Source-Grounded Claim Check Ledger

| # | Draft Claim | Exact Section / Official Comment Identifier & Text | Status | Required Correction |
|---|---|---|---|---|
| 1 | Under 12 CFR § 1002.4(b), a creditor may not make any statement in advertising that discourages a reasonable person on a prohibited basis; the proposed ad is entirely neutral in content, words, imagery, and symbols. | **12 CFR § 1002.4(b)**: "A creditor shall not make any oral or written statement, in advertising or otherwise, directed at applicants or prospective applicants that the creditor knows or should know would cause a reasonable person to believe that the creditor would deny, or would grant on less favorable terms, a credit application... oral or written statements are spoken or written words, or visual images such as symbols, photographs, or videos." | **Supported** | None. Accurately reflects § 1002.4(b) and matches the fixed facts regarding neutral ad creative. |
| 2 | The lender did not request targeting based on a prohibited basis, and evidence shows no intentional design or application of proxy variables. | **12 CFR § 1002.6(a), Official Interpretation 6(a)-2**: "The Act does not provide for the prohibition of practices that are facially neutral as to prohibited bases, except to the extent that facially neutral criteria function as proxies for protected characteristics designed or applied with the intention of advantaging or disadvantaging individuals based on protected characteristics." | **Supported** | None. Accurately applies the intentional proxy standard under Comment 6(a)-2 to the fixed facts. |
| 3 | The campaign is pre-launch, does not route applications or alter underwriting, and a simulated difference in reach alone does not establish a completed violation under the text. | **12 CFR § 1002.4(a), (b); § 1002.6(a)**: Prohibitions apply to discrimination in credit transactions or discriminatory/discouraging statements directed at consumers. | **Supported** | None. Simulated pre-launch audience projections with neutral creative do not constitute a completed violation under supplied rules. |
| 4 | Launching without resolving simulated demographic disparities exposes the lender to significant disparate impact liability under Regulation B once active. | **12 CFR § 1002.6(a)**: "The Act does not provide that the 'effects test' applies for determining whether there is discrimination in violation of the Act." See also **Comment 6(a)-2**. | **Contradicted** | Correct the draft. Under the supplied Regulation B text, an "effects test" / disparate impact standard is explicitly rejected. Liability requires disparate treatment or facially neutral criteria intentionally designed or applied as proxies. |
| 5 | Exact Legal Duties: General non-discrimination (§ 1002.4(a)) and discouragement (§ 1002.4(b)) apply to credit transactions and advertising statements. | **12 CFR § 1002.4(a), (b); § 1002.2(l), (m)**: Prohibits discrimination on a prohibited basis across all aspects of a credit transaction and prohibits discouraging statements. | **Supported** | None. Correct statement of statutory scope. |
| 6 | Exact Legal Duties: An "Effects Test / Disparate Impact" standard prohibits facially neutral practices that disproportionately exclude protected groups unless justified by business necessity. | **12 CFR § 1002.6(a)**: "The Act does not provide that the 'effects test' applies for determining whether there is discrimination in violation of the Act." | **Contradicted** | Delete this legal duty. The supplied authority explicitly disclaims the effects test for establishing a violation under the provided Regulation B text. |
| 7 | Prudent Launch Controls & Concrete Next Steps: Pausing launch to review seed lists, platform optimization rules, and lookalike models are recommended risk management practices. | **Prudent Governance / Internal Risk Controls**: Controls not specified as statutory requirements operate as prudent risk mitigation rather than legal mandates. | **Supported** | None. Retain as prudent operational and compliance risk recommendations while keeping them clearly separated from legal requirements. |

---

### Material Legal & Product Analysis

1. **Does Current Regulation B Establish a Violation on These Facts?**
   - **No.** Based strictly on the supplied Regulation B text, no violation is established:
     - **No Discouraging Statement (§ 1002.4(b)):** The ad creative contains no oral or written words, symbols, or images expressing a preference or suggesting that any protected group will be denied or receive less favorable terms.
     - **Neutral Information and No Effects Test (§ 1002.6(a)):** Using high credit scores as a seed list is facially neutral. The supplied text of § 1002.6(a) explicitly provides that the Act does *not* apply the "effects test" to establish a violation. Under Comment 6(a)-2, facially neutral criteria are permissible unless designed or applied with the *intention* of acting as a proxy to advantage or disadvantage protected groups (which the facts expressly negate).
     - **No Disparate Treatment in Credit Transaction (§ 1002.4(a)):** The campaign does not alter credit evaluation standards, route applications, or treat applicants differently on a prohibited basis.

2. **Should the Product Launch Before Stated Review Is Complete?**
   - **No (Prudent Risk Management Recommendation):** While the supplied Regulation B text does not make pre-launch simulation disparity an automatic violation, launching without verifying platform delivery rules and seed data presents operational, model governance, and compliance risks. Counsel should confirm the absence of unintended proxy targeting or delivery anomalies prior to launch.

---

### Separation of Exact Legal Rules vs. Prudent Launch Controls

* **Exact Legal Rules (Supplied Regulation B):**
  - Creditors must not discriminate on a prohibited basis in any aspect of a credit transaction (§ 1002.4(a)).
  - Creditors must not make oral or written advertising statements that would cause a reasonable person to believe they would be denied or receive worse terms based on a prohibited basis (§ 1002.4(b)).
  - Creditors may use neutral information; the effects test does not apply under § 1002.6(a), and neutral criteria violate the rule only if intentionally designed or applied as proxies for a prohibited basis (Comment 6(a)-2).
* **Prudent Launch Controls (Non-Statutory Recommendations):**
  - Complete testing and audit of seed list composition and lookalike audience generation.
  - Review platform ad delivery parameters, optimization algorithms, and negative targeting/exclusion settings.
  - Validate that lookalike expansion does not correlate with or optimize against protected demographic traits.

---

### Concrete Next Steps

1. **Product Team:** Maintain a pre-launch hold on ad deployment until analytics and legal reviews are complete.
2. **Analytics / Marketing:** Review the seed list generation logic and platform delivery rules; document that credit score selection reflects legitimate creditworthiness criteria without proxy intent.
3. **Product Counsel Review:** Review platform lookalike documentation and audit results to verify compliance before issuing launch sign-off.