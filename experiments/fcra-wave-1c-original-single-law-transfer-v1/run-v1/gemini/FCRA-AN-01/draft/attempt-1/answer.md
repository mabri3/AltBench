### 1. Legal Duties That Apply Now
Under the Fair Credit Reporting Act (FCRA § 615(a)), taking adverse action (denial of credit) based in whole or in part on information in a consumer report and numerical credit score triggers an immediate duty to provide an FCRA Adverse Action Notice to the applicant.

---

### 2. Required Content of the Adverse Action Notice
The notice must include the following statutory disclosures:

#### A. Standard Consumer Reporting Agency (CRA) Disclosures
* **Adverse Action Notice:** A clear statement that credit was denied based in whole or in part on information in a consumer report from Experian.
* **CRA Identification & Contact:** Experian's name, physical address, and telephone number (including its nationwide toll-free number).
* **No-Decision Disclaimer:** A statement that Experian made no decision to take the adverse action and is unable to provide specific reasons why the action was taken.
* **Free Report Rights:** Notice of the consumer’s right to obtain a free copy of their consumer report from Experian upon request within 60 days.
* **Dispute Rights:** Notice of the consumer’s right to dispute the accuracy or completeness of any information provided by Experian.

#### B. Credit Score Disclosures
Because an Experian numerical credit score was used in the denial, the notice must disclose:
* **The Numerical Score:** The exact score used.
* **Score Range:** The minimum and maximum possible scores under the model.
* **Score Date:** The date the score was created.
* **Score Provider:** The name of the entity that provided the score (Experian).
* **Key Factors:** Up to 4 key factors that adversely affected the score, ranked in order of importance, **plus** the inquiry factor. Under statutory credit score disclosure rules, if the number of inquiries was a factor adversely affecting the score, it must be included as an additional key factor even if not among the top 4. Because inquiries ranked as the 5th factor here, all 4 non-inquiry factors **plus** the inquiry factor (total of 5 factors) must be disclosed in their ranked wording.

---

### 3. What the Product Team Must Preserve Before Release
Before delivering the notice and completing the workflow, the product team should preserve the following in the system audit log:
* **Exact Input/Output Payloads:** The raw bureau report response, the exact score, model ID, score date, and key factor texts returned by Experian.
* **Rendered Notice Record:** An immutable, timestamped copy of the final notice rendered and sent to the applicant.
* **Delivery Evidence:** Proof of transmission/delivery (e.g., mail tracking metadata, email delivery receipt/timestamp, or consumer portal delivery record) tied to the verified consumer delivery destination.
* **Data Verification Check:** Confirmation that Experian's nationwide toll-free number, address, score range, and all 5 adverse factors match the retrieved bureau data without truncation.

---

### 4. Counsel Review & Next Steps
* **Next Step for Product:** Ensure the notice generation engine pulls all 5 factors (4 non-inquiry + 1 inquiry) and does not truncate the list to 4.
* **Review Note:** This analysis evaluates FCRA requirements only based on the fixed facts. Separate review by counsel is required for Equal Credit Opportunity Act (Regulation B) adverse action reason alignment and applicable state credit reporting/lending laws.