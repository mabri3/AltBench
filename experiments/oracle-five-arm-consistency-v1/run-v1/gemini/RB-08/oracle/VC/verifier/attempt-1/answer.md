# Source-Grounded Claim Check Ledger

### Claim 1: Pausing Deployment for Factor Attribution & Governance
- **claim**: Product may not deploy the proposed fraud fields into the production credit scorecard at this time; deployment must be held until adverse-action factor attribution is resolved.
- **source**: 12 C.F.R. § 1002.9(b)(2) ("The statement of reasons for adverse action... must be specific and indicate the principal reason(s) for the adverse action."); Official interpretation 9(b)(2)-4 ("If a creditor bases the denial or other adverse action on a credit scoring system, the reasons disclosed must relate only to those factors actually scored in the system. Moreover, no factor that was a principal reason for adverse action may be excluded from disclosure.").
- **status**: `supported`
- **correction**: Maintain the recommendation to pause launch, explicitly basing the mandatory legal hold on § 1002.9 factor-attribution incapacity rather than disparate impact.

---

### Claim 2: Applicability of the Effects Test / Disparate Impact Under § 1002.6(a)
- **claim**: Under Regulation B (§ 1002.6(a)), facially neutral criteria that disproportionately burden demographic groups violate ECOA under the effects test (disparate impact) unless justified by business necessity and lack of less discriminatory alternatives.
- **source**: 12 C.F.R. § 1002.6(a) ("The Act does not provide that the 'effects test' applies for determining whether there is discrimination in violation of the Act."); Official interpretation 6(a)-2 ("The Act does not provide for the prohibition of practices that are facially neutral as to prohibited bases, except to the extent that facially neutral criteria function as proxies for protected characteristics designed or applied with the intention of advantaging or disadvantaging individuals based on protected characteristics.").
- **status**: `contradicted`
- **correction**: Remove all references to the effects test, disparate impact, business necessity defense under § 1002.6, and searches for less discriminatory alternatives (LDAs). Correct the legal standard: under supplied § 1002.6(a) and Comment 6(a)-2, a creditor generally may consider any information obtained unless it constitutes intentional disparate treatment or a facially neutral proxy designed or applied with the intention of discriminating on a prohibited basis.

---

### Claim 3: Disparity and Unvalidated Fraud Variables as an Immediate Legal Violation
- **claim**: Because correlation testing shows demographic disparity and credit-risk validation is incomplete, deploying these unvalidated variables creates immediate fair lending liability under discrimination rules.
- **source**: 12 C.F.R. § 1002.6(a) ("...a creditor may consider any information obtained, so long as the information is not used to discriminate against an applicant on a prohibited basis."); Official interpretation 6(a)-2 (practices are not prohibited "except to the extent that facially neutral criteria function as proxies for protected characteristics designed or applied with the intention of advantaging or disadvantaging individuals based on protected characteristics.").
- **status**: `contradicted`
- **correction**: Clarify that because the fixed facts establish that the fields are not prohibited bases, are not yet used for credit, and lack evidence of being designed or applied as intentional protected-basis proxies, demographic disparity alone does not establish unlawful discrimination under the supplied authority. Reclassify credit-risk validation as a prudent product control rather than a statutory § 1002.6 legal prerequisite.

---

### Claim 4: Adverse Action Specificity and "Insufficient Credit Profile" Catch-All
- **claim**: 12 C.F.R. § 1002.9(b)(2) requires specific, accurate principal reasons actually scored; collapsing device attributes (e.g., battery level, browser language) into "insufficient credit profile" violates § 1002.9.
- **source**: 12 C.F.R. § 1002.9(b)(2) ("Statements that the adverse action was based on the creditor's internal standards or policies or that the applicant... failed to achieve a qualifying score... are insufficient."); Official interpretation 9(b)(2)-2 ("The specific reasons disclosed... must relate to and accurately describe the factors actually considered or scored by a creditor."); Official interpretation 9(b)(2)-4 ("The creditor must disclose the actual reasons for denial (for example, 'age of automobile') even if the relationship of that factor to predicting creditworthiness may not be clear to the applicant.").
- **status**: `supported`
- **correction**: Retain this holding. The final answer must emphasize that the creditor must disclose the specific, actual factors scored (even obscure device/telemetry factors), and generic catch-alls or surrogate summaries fail § 1002.9(b)(2).

---

### Claim 5: Inability of the Scoring System to Identify Principal Factors
- **claim**: Because the scorecard system has not been tested to identify the actual principal factors driving a denial, compliant adverse action notices cannot be generated.
- **source**: Official interpretation 9(b)(2)-4 ("no factor that was a principal reason for adverse action may be excluded from disclosure"); Official interpretation 9(b)(2)-5 ("One method is to identify the factors for which the applicant's score fell furthest below the average score... Any other method that produces results substantially similar... is also acceptable...").
- **status**: `supported`
- **correction**: Retain this claim. Highlight that implementing and verifying a compliant principal factor selection method under Comment 9(b)(2)-5 is a strict legal requirement before launch.

---

### Claim 6: Classification of Legal Requirements vs. Prudent Controls
- **claim**: Credit-risk validation and LDA searches are legal requirements under § 1002.6, while data-quality reviews and pipeline segregation are prudent controls.
- **source**: 12 C.F.R. § 1002.6(a); 12 C.F.R. § 1002.9(b)(2); Official interpretation 6(a)-2; Official interpretation 9(b)(2)-2, 4.
- **status**: `contradicted`
- **correction**: Recalibrate the distinction:
  - **Mandatory Legal Requirements:** (1) Generating specific, accurate principal denial reasons reflecting factors actually scored (§ 1002.9(b)(2), Comments 9(b)(2)-2, 9(b)(2)-4); (2) Implementing a functional reason-selection methodology (Comment 9(b)(2)-5); (3) Ensuring variables are not designed or applied with the intention of proxying protected characteristics (§ 1002.4(a), § 1002.6(a), Comment 6(a)-2).
  - **Prudent Product Controls (Non-Statutory Recommendations):** (1) Empirical credit-risk validation and predictive relevance testing; (2) Data-quality reviews; (3) Governance segregation between fraud detection and credit underwriting pipelines; (4) Ongoing monitoring for demographic correlations. Remove LDA searches.