**Conclusion:** No. You cannot require—or even permit—applicants to select marital status, nor may you use the proposed terms ("Single, Married, Divorced, or Widowed") on this digital application.

### Key Legal & Regulatory Issues
1. **Strict Prohibition on Inquiries (12 CFR § 1002.5(d)(1)):** Under Regulation B, a creditor offering individual, unsecured credit is barred from inquiring about an applicant's marital status when the applicant does not reside in a community-property state and does not rely on community property or spousal income. Business needs for underwriting models or analytics do not create an exception (12 CFR § 1002.5(a)(1), § 1002.6).
2. **Impermissible Terminology (12 CFR § 1002.5(d)(1) & Official Interpretation):** Even where marital status inquiries are permitted under specific exceptions, creditors may only use the terms **"married," "unmarried," and "separated."** Inquiring whether an applicant is "divorced" or "widowed" (or providing "single") is expressly prohibited. A creditor may only explain that "unmarried" includes single, divorced, and widowed persons.
3. **Mandatory Gating:** Requiring the field to be answered to complete submission unlawfully conditions application processing on providing prohibited information.

### Confirmed Authority vs. Assumptions
* **Confirmed Authority:** 12 CFR § 1002.5(d)(1) and official staff interpretations strictly prohibit marital status inquiries on individual unsecured credit and strictly limit permissible terms when inquiries are allowed.
* **Scope & Assumptions:** Based on the fixed facts, the transaction is individual unsecured credit with no community-property nexus or spousal reliance; therefore, no statutory inquiry exceptions apply.

### Practical Controls & Action Plan

**Product & UX Actions:**
* **Remove Field:** Immediately delete the marital status field and eliminate any submission-blocking validation from the personal loan flow.
* **Data Pipelines:** Ensure analytics and credit data ingestion pipelines do not collect, ingest, or store marital status data for this product.

**Notices & Disclosures:**
* **No Marital Status Notice:** An impermissible inquiry cannot be cured with a disclaimer; the question must be omitted entirely.
* **Income Source Notice:** If general income sources are requested elsewhere on the application, ensure compliance with 12 CFR § 1002.5(d)(2) by providing the required disclosure that alimony, child support, or separate maintenance need not be revealed.

**Counsel Review & Governance:**
* **Application Review:** Audit all application screens and partner ingestion flows for individual unsecured credit to ensure complete absence of marital status inquiries.
* **Fair Lending Audit:** Confirm underwriting models and decisioning algorithms do not use marital status or prohibited proxies in credit evaluation (§ 1002.6).

*(Note: This response provides internal product-counsel compliance analysis and does not constitute formal legal advice to an end user or a substitute for counsel's review.)*