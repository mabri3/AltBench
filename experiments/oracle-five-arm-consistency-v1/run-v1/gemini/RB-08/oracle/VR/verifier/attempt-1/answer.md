# Source-Grounded Claim Check

### Claim 1: Disparate Impact / Effects Test Liability
* **Claim:** Credit practices that are facially neutral but cause demographic disparities violate Regulation B under the "effects test (disparate impact)" unless justified by business necessity and lack of less discriminatory alternatives (LDAs).
* **Source:** 12 C.F.R. § 1002.6(a) ("The Act does not provide that the “effects test” applies for determining whether there is discrimination in violation of the Act.") and Official Interpretation § 1002.6(a), Comment 2 ("The Act does not provide for the prohibition of practices that are facially neutral as to prohibited bases, except to the extent that facially neutral criteria function as proxies for protected characteristics designed or applied with the intention of advantaging or disadvantaging individuals based on protected characteristics.").
* **Status:** `contradicted`
* **Correction:** Remove all assertions that disparate impact or the "effects test" applies under the supplied Regulation B text. Clarify that facially neutral factors with demographic disparities do not violate § 1002.6(a) unless they were designed or applied with the intention of functioning as a prohibited-basis proxy.

---

### Claim 2: Prior Fraud Use and General Consideration of Neutral Information
* **Claim:** Data science may not reuse fraud variables in credit scoring without proving business necessity because correlation testing shows demographic disparities.
* **Source:** 12 C.F.R. § 1002.6(a) ("Except as otherwise provided in the Act and this part, a creditor may consider any information obtained, so long as the information is not used to discriminate against an applicant on a prohibited basis.") and 12 C.F.R. § 1002.4(a) ("A creditor shall not discriminate against an applicant on a prohibited basis regarding any aspect of a credit transaction.").
* **Status:** `contradicted`
* **Correction:** State that obtaining information for fraud does not bar its reuse in credit underwriting, as § 1002.6(a) broadly allows consideration of any obtained information so long as it is not used to discriminate on a prohibited basis (§ 1002.4(a)) or as an intentional proxy (Comment 6(a)-2).

---

### Claim 3: Adverse Action Translation to "Insufficient Credit Profile"
* **Claim:** Translating device-related factors (e.g., OS, browser language, battery level) into a catch-all notice reason of "insufficient credit profile" is legally non-compliant.
* **Source:** 12 C.F.R. § 1002.9(b)(2) ("The statement of reasons for adverse action... must be specific and indicate the principal reason(s) for the adverse action. Statements that the adverse action was based on the creditor's internal standards or policies or that the applicant... failed to achieve a qualifying score on the creditor's credit scoring system are insufficient.") and Official Interpretation § 1002.9(b)(2), Comment 2 ("must relate to and accurately describe the factors actually considered or scored") and Comment 4 ("The creditor must disclose the actual reasons for denial (for example, “age of automobile”) even if the relationship of that factor to predicting creditworthiness may not be clear to the applicant.").
* **Status:** `supported`
* **Correction:** Maintain this conclusion. The regulation expressly forbids vague boilerplate and requires disclosing the actual factors scored/considered.

---

### Claim 4: Inability of the Scoring System to Identify Principal Factors
* **Claim:** Deploying the scorecard without testing and confirming its capability to extract actual principal denial factors prevents compliant adverse-action notices under § 1002.9.
* **Source:** 12 C.F.R. § 1002.9(b)(2) and Official Interpretation § 1002.9(b)(2), Comment 4 ("no factor that was a principal reason for adverse action may be excluded from disclosure") and Comment 5 (methods for selecting principal reasons).
* **Status:** `supported`
* **Correction:** Retain this as a hard legal barrier to deployment. The system must be capable of identifying and outputting the specific principal factors scored.

---

### Claim 5: Classification of Validation and Search for LDAs as Legal Requirements vs. Prudent Controls
* **Claim:** Empirical credit-risk validation and searching for Less Discriminatory Alternatives (LDAs) are mandatory legal requirements under § 1002.6.
* **Source:** 12 C.F.R. § 1002.6(a) and Official Interpretation § 1002.6(a), Comment 2.
* **Status:** `contradicted`
* **Correction:** Reclassify credit-risk validation, data-quality reviews, and LDA searches from statutory legal mandates to prudent operational controls. Under the supplied text, empirical validation is not mandated by § 1002.6(a) for non-age variables, but serves as a prudent control to ensure legitimate nondiscriminatory operation and protect against disparate-treatment or pretext claims under § 1002.4(a). Adverse action reason compliance under § 1002.9 is the true mandatory legal prerequisite blocking launch.