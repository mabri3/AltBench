### Launch Decision
Hold launch for both teams. While five-digit ZIP code is facially neutral and current evidence shows no discriminatory intent, launching without empirical validation, proxy review, or testing creates regulatory exposure under 12 C.F.R. § 1002.4(a).

---

### What Current Regulation B Authority Establishes and Does Not Establish

* **What it establishes:**
  * **General Nondiscrimination & Disparate Treatment (12 C.F.R. § 1002.4(a)):** Creditors may not discriminate on a prohibited basis in any aspect of a credit transaction. Disparate treatment violates § 1002.4(a) whether or not it results from conscious intent (Comment 4(a)-1), and treating applicants differently is unlawful if the creditor lacks a legitimate nondiscriminatory reason or if the reason is pretextual (Comment 4(a)-2.ii).
  * **Facially Neutral Criteria & Proxy Standard (12 C.F.R. § 1002.6(a)):** Creditors may generally consider any information obtained unless used to discriminate. Section 1002.6(a) explicitly provides that the Act does not apply the "effects test." Facially neutral criteria are prohibited only to the extent they function as proxies for protected characteristics designed or applied with the intention of advantaging or disadvantaging individuals based on protected characteristics (Comment 6(a)-2).
  * **Discouragement Rule (12 C.F.R. § 1002.4(b)):** Prohibits oral, written, or visual statements directed at applicants or prospective applicants that would cause a reasonable person to believe credit would be denied or offered on less favorable terms because of a prohibited basis. However, encouraging statements directed at one group cannot discourage consumers who were not intended recipients (Comment 4(b)-1).

* **What it does not establish:**
  * It does not make geographic segmentation per se unlawful.
  * It does not establish liability based solely on demographic outcome disparities absent disparate treatment or intentional proxy design/application.
  * It does not treat geographic advertising delivery or suppression as an automatic discouragement violation under § 1002.4(b) when the ad contains no discriminatory statement or exclusion.

---

### Material Legal & Product Issues
1. **Risk's Underwriting Rule:** Because the loss correlation is unvalidated, the lender cannot yet substantiate a legitimate nondiscriminatory reason under § 1002.4(a) if challenged for disparate treatment or pretext.
2. **Growth's Marketing Suppression:** The ad text is neutral and contains no discriminatory statements (§ 1002.4(b)), but using unvalidated loss filters to suppress marketing must be reviewed to ensure it was not designed as an intentional proxy.

---

### Recommended Product Controls Before Launch
1. **Empirical Loss Validation:** Data Science must statistically validate that the selected ZIP codes correlate with historical credit losses to document a legitimate nondiscriminatory basis.
2. **Intent & Proxy Review:** Review model/filter development documentation to verify that ZIP codes were not selected or configured to target demographic composition.
3. **Neutral Service Area Rationale:** Define a clear, commercially grounded market footprint (e.g., distribution channels, licensing) rather than piecemeal ZIP exclusions.
4. **Comparator Testing:** Audit similarly situated applicant files across demographic groups to ensure credit standards are applied uniformly.
5. **Counsel Sign-Off:** Require legal review of validation data and business justification before production deployment.