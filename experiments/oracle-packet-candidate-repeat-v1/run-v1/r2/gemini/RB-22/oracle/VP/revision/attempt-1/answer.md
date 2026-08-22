**Decision Summary**
1. **May the creditor ask marital status?** Yes. Because the loan is secured by the applicant's certificate of deposit (making it "other than individual unsecured credit"), Regulation B permits the inquiry (12 CFR § 1002.5(d)(1)).
2. **May the creditor use the proposed choices?** No. Offering "Single," "Married," "Divorced," or "Widowed" violates Regulation B, which mandates using only three specific terms (12 CFR § 1002.5(d)(1)).

---

### Legal Authority & Analysis
* **Permissibility of Inquiry (12 CFR § 1002.5(d)(1)):** A creditor may not inquire about marital status for individual unsecured credit (unless community property rules apply). However, for credit other than individual unsecured credit—such as this individual secured loan—a creditor is permitted to ask marital status.
* **Mandated Terminology (12 CFR § 1002.5(d)(1)):** When inquiring, the creditor *shall use only the terms married, unmarried, and separated*. The proposed form impermissibly splits "unmarried" into granular statuses.
* **Spouse Inquiries (12 CFR § 1002.5(c)(1), (2)):** Under the general rule, requesting spouse information is prohibited unless an exception applies (e.g., account use, contractual liability, reliance on spouse income/property, or community property). Because none apply here, the creditor must not add any spouse-information questions.

---

### Required Product Changes
* **Application Options:** Replace the four proposed choices with strictly:
  * **Married**
  * **Unmarried**
  * **Separated**
* **Spouse Information:** Keep the application free of spouse inquiries; no spouse fields are permitted under these fixed facts.

---

### Legal Duties vs. Prudent Recommendations
* **Legal Duty (Mandatory):** Limit selectable marital status options exclusively to "Married," "Unmarried," and "Separated" (12 CFR § 1002.5(d)(1)).
* **Prudent Recommendation (Permitted):** Add helper text clarifying that *"Unmarried includes single, divorced, and widowed persons,"* as explicitly authorized by 12 CFR § 1002.5(d)(1) and defined in 12 CFR § 1002.2(u).

---

### Concrete Next Steps
1. **Product / Engineering:** Update the form UI selection and API payload schema to accept only `Married`, `Unmarried`, and `Separated`.
2. **Microcopy / UX:** Add helper text defining what "Unmarried" encompasses to minimize applicant confusion.
3. **Legal Review:** Have counsel verify staging build inputs/schemas and confirm that no separate spouse information collection triggers exist in this flow.

*(Internal legal discussion for product counsel; not legal advice to an end user or substitute for formal legal review.)*