### Launch Decision
**No. Product should not launch these variables into production now.** While the variables are not prohibited per se, launch must be held until the scorecard can generate compliant adverse action notices under 12 C.F.R. § 1002.9(b)(2) and prudent validation controls are completed.

---

### Controlling Regulation B Framework
* **General Use of Information (§ 1002.6(a)):** A creditor may consider any information obtained, provided it is not used to discriminate on a prohibited basis (§ 1002.4(a)). 
* **Scope of Prohibition & Effects Test (§ 1002.6(a), Comment 6(a)-2):** Under the supplied rule, the Act does not provide that the "effects test" applies. Regulation B does not prohibit facially neutral criteria unless they function as proxies for protected characteristics designed or applied with the intention of advantaging or disadvantaging individuals on a prohibited basis.
* **Adverse Action Disclosures (§ 1002.9(b)(2)):** When adverse action is taken based on a credit scoring system, the creditor must disclose the specific principal reason(s) actually scored in the system (e.g., Comments 9(b)(2)-2, 9(b)(2)-4, and 9(b)(2)-5).

---

### What Preliminary Disparities Do and Do Not Establish
* **What they do NOT establish:** The preliminary disparity in approval rates does **not** establish a per se violation of Regulation B. Because the three variables (college identity, ranking, major) are facially neutral, were developed without protected-basis data, and lack discriminatory intent, they do not constitute unlawful intentional proxies under Comment 6(a)-2.
* **What they DO establish:** The disparities serve as an internal trigger to verify that the scoring logic does not inadvertently embed intentional proxy mechanisms and to confirm that the variables genuinely predict repayment.

---

### Required & Prudent Controls Before Launch

1. **Strict Legal Requirement (Adverse Action Notice Engine):**
   * **Reason Generation (§ 1002.9(b)(2)):** Ensure the automated scorecard's decision engine accurately maps adverse decisions to the specific factors actually scored (e.g., school ranking, degree major) using a compliant selection method (such as factors falling furthest below benchmark averages under Comment 9(b)(2)-5).

2. **Prudent Product & Governance Recommendations:**
   * **Credit Performance Validation:** Empirically validate that college identity, ranking, and major have a statistically sound relationship to loan repayment and stability before deployment.
   * **Alternative Variable Review:** Evaluate whether alternative attributes offer comparable predictive power with lower demographic variation.
   * **Pre-Launch & Post-Launch Monitoring:** Document development rationale in model governance files and track production distribution metrics across demographic groups.

---

### Concrete Next Steps
1. **Product / Engineering:** Implement and test the adverse action reason-generation logic for the new scorecard variables; pause production release.
2. **Notices:** Verify that adverse action notices will output clear, accurate descriptions of the actual scored educational factors rather than generic scorecard statements.
3. **Counsel / Model Risk Review:** Review the model validation report and reason-selection logic to confirm compliance prior to final sign-off.