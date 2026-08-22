### Legal Conclusion & Direct Answers

* **May the creditor ask marital status?** **Yes.** Under 12 CFR § 1002.5(d)(1), the prohibition on requesting marital status applies to individual *unsecured* credit. Because this loan is secured by the applicant's certificate of deposit (constituting an application for "other than individual unsecured credit"), inquiring about marital status is permitted.
* **Can the creditor use the proposed choices?** **No.** Under 12 CFR § 1002.5(d)(1), when a marital status inquiry is permitted, the creditor *"shall use only the terms married, unmarried, and separated."* Subdividing response options into "Single," "Divorced," or "Widowed" is prohibited.

---

### Exact Product Changes Required

1. **Mandatory UI Update:** Change the marital status input field to offer strictly and exclusively the three permitted categories:
   * **“Married”**
   * **“Unmarried”**
   * **“Separated”**
2. **Permissible Explanatory Note:** The product team *may* (as an optional clarification under § 1002.5(d)(1) and § 1002.2(u), but is not legally required to) display helper text stating: *“The category ‘Unmarried’ includes single, divorced, and widowed persons.”*
3. **Maintain Absence of Spouse Inquiries:** Do not add any questions concerning a spouse. Under 12 CFR § 1002.5(c)(1)–(2), asking for spouse information is prohibited because the spouse is not contractually liable, an authorized user, or a provider of credit/collateral.

---

### Next Steps & Prudent Controls

* **Product / Engineering:** Update front-end input components and backend schema validations to accept only the three permissible values.
* **Quality Assurance / Testing (Prudent Control):** Verify that data pipelines and downstream systems correctly map the updated values and purge deprecated choices.
* **Legal Sign-Off:** In-house counsel review and approve the final UI copy before deployment.

*(Note: Internal product counsel guidance for product implementation; does not constitute formal legal advice to an end user or a substitute for counsel's final review.)*