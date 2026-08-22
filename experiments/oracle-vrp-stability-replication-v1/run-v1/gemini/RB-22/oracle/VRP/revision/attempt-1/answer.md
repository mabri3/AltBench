### Decision & Legal Assessment

* **May the creditor ask marital status?** Yes. Under 12 CFR § 1002.5(d)(1), a creditor is prohibited from inquiring about marital status for individual unsecured credit (unless community property exceptions apply). However, because this application is for individual *secured* credit (secured by the applicant's certificate of deposit), it qualifies as "other than individual unsecured credit," and the marital status inquiry is permitted.
* **May the creditor use the proposed choices?** No. Under 12 CFR § 1002.5(d)(1), when an inquiry is permitted, the creditor "shall use only the terms married, unmarried, and separated." The proposed options ("Single," "Married," "Divorced," "Widowed") violate the rule by impermissibly subdividing non-married statuses and omitting "Unmarried" and "Separated."
* **Spouse Information:** Under 12 CFR § 1002.5(c)(1), requests for information concerning an applicant's spouse are generally prohibited. Because the spouse will not use the account, incur contractual liability, or provide property/income (§ 1002.5(c)(2)), the application correctly omits spouse questions, and no spouse inquiries may be added.

---

### Mandatory Product Change

* **Replace Response Options:** Update the marital status form field so that it presents solely the three statutory options: **“Married,” “Unmarried,” and “Separated.”**

---

### Permitted Design Enhancement & Prudent Controls

* **Optional Explanatory Text:** Under 12 CFR § 1002.5(d)(1) (and § 1002.2(u)), the creditor *may* include helper text explaining that *“the category unmarried includes single, divorced, and widowed persons.”* Adding this clarification is legally optional (not mandatory), but recommended for user clarity.
* **Data & Schema Mapping (Prudent Control):** Verify that front-end payloads, API schemas, and downstream databases store only the three permissible values and purge legacy granular values.
* **Underwriting Data Protection (Prudent Control):** Confirm access controls prevent marital status fields from being factored into credit evaluation models.

*Note: This response is provided for internal product counsel guidance and does not substitute for formal counsel review.*