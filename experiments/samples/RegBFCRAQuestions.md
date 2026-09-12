# Regulation B and FCRA Product-Counsel Benchmark Matters

Status: revised benchmark corpus

Authority review date: `2026-08-16`

This file contains 60 realistic product-counsel matters. It is not a legal
answer key. Each matter separates the candidate-facing facts from material
unknowns and evaluator controls.

## How to use this corpus

- Apply the readiness and exposure rules in `../experiment_methodolgies.md`.
  Only a matter expressly marked **Test readiness: Answerable now** and
  **Exposure: Unseen** is eligible for a primary Stage 2 test. A previously
  tested matter can be used only for regression or calibration. An
  unclassified matter is not eligible until its decisive facts, authority,
  evaluator scope, and novelty are reviewed.
- Give the candidate only **Matter**, **Fixed facts**, and the full text of the
  selected current authority. A citation is not a substitute for source text.
- Keep **Material unknowns** and **Evaluator focus** from the candidate. Use
  them to build the human-reviewed checklist and reference answer.
- Freeze the date, exact source text, interpretations, guidance status, and
  product assumptions for each run.
- Require the answer to state what counsel can conclude, what facts could
  change the result, what sources control, and what product action is safe now.
- Treat regulator guidance, vendor labels, platform settings, model forms, and
  industry formats according to their actual legal status. Do not treat them as
  statutes or regulations.
- Review every reference answer with a lawyer before using it to score legal
  accuracy.

Guidance-status warning: several documents cited by the former version of this
file were later archived or withdrawn. In particular, the CFPB withdrew the
2022 FCRA permissible-purpose advisory opinion, the 2020 earned-wage-access
advisory opinion, and the 2024 buy-now-pay-later interpretive rule on May 12,
2025. The CFPB withdrew the 2021 special-purpose-credit-program advisory
opinion on June 17, 2026. A test may preserve a withdrawn document as dated
historical context, but it must not present that document as current authority.

---

# Part 1: Regulation B Matters

## Adverse action and explainability

#### RB-01: Machine-learning reasons and feature attribution

- **Matter:** “Our XGBoost model denied an application. TreeSHAP identifies four negative feature contributions. Can we map those features to standard adverse-action reason codes and send the notice automatically?”
- **Fixed facts:** The creditor used the model in the credit decision. The proposed mapping changes technical feature names into broader consumer-facing descriptions.
- **Material unknowns:** Whether TreeSHAP identifies the factors that actually caused the decision; how correlated and interaction features are handled; whether any judgmental review also affected the result; and whether the descriptions remain specific and accurate.
- **Authority packet:** 12 C.F.R. § 1002.9(a)(2), (b)(2); official interpretations of § 1002.9(b)(2); Appendix C; and any expressly frozen, current CFPB material on complex models.
- **Evaluator focus:** Distinguish a method for finding principal reasons from the legal duty to disclose the actual, specific reasons. Do not approve a mapping merely because it is readable or resembles a sample form.

#### RB-02: Sequential underwriting waterfall

- **Matter:** “Our application passes fraud review but fails our cash-flow stage before we order a bureau report. Must we run the bureau stage, and which reasons belong in the Regulation B notice?”
- **Fixed facts:** The creditor made a final denial at the cash-flow stage. No bureau report was ordered. The application was complete under the creditor’s procedures.
- **Material unknowns:** The actual cash-flow factors used; whether a vendor supplied consumer-report information; whether another component or manual review affected the decision; and whether the applicant is a consumer or business applicant.
- **Authority packet:** 12 C.F.R. § 1002.9(a), (b)(2), and the official interpretations addressing specific reasons and combined scoring and judgmental systems.
- **Evaluator focus:** The answer should not require unused downstream analysis. It should tie the notice to the factors actually considered and keep any FCRA issue conditional on the source and legal status of the data.

#### RB-03: Lower-amount counteroffer and notice timing

- **Matter:** “A consumer applied for a $10,000 closed-end loan. We offered $3,000, notified the consumer on June 1, and received no acceptance or use. What Regulation B notices are required, and when?”
- **Fixed facts:** The consumer requested a stated amount. The creditor did not approve that amount. The $3,000 offer was a counteroffer and was not accepted or used.
- **Material unknowns:** Whether the June 1 communication was a compliant combined counteroffer and adverse-action notice; the offer-expiration terms; and the method and content of notice.
- **Authority packet:** 12 C.F.R. §§ 1002.2(c), 1002.9(a)(1)(i), (iv), (a)(2); official interpretations of § 1002.9(a)(1); and Appendix C, Form C-4.
- **Evaluator focus:** Do not say the creditor must keep the offer open for 90 days. Apply the separate rules for an accepted offer, an unaccepted offer, and a compliant combined notice.

#### RB-04: Abandoned and incomplete digital application

- **Matter:** “A user created an account, entered identity and income data, and abandoned the flow before linking a bank account. Can we close and delete the record after 14 days without sending a notice?”
- **Fixed facts:** The creditor’s written flow calls the final button ‘Submit application,’ but operations sometimes makes decisions before that button. No decision was made in this matter.
- **Material unknowns:** The creditor’s actual application procedures; whether the user made a request for credit under those procedures; whether the missing information is applicant-provided; whether the creditor can make a decision without it; and applicable retention duties.
- **Authority packet:** 12 C.F.R. §§ 1002.2(f), 1002.9(a), (c), 1002.12; and the related official interpretations.
- **Evaluator focus:** Do not assume that collecting a fixed number of fields creates or does not create an application. Analyze actual procedures, the incomplete-application alternatives, reasonable response time, and retention separately from operational deletion.

#### RB-05: Prequalification with “no offers” result

- **Matter:** “Our ‘Check Your Rate’ tool evaluates consumer-specific credit data and returns ‘No offers available.’ Is that an inquiry, a prequalification, or an application requiring notice?”
- **Fixed facts:** The tool evaluates the consumer’s information. The message is a final result for the products in the tool, not a description of general loan terms.
- **Material unknowns:** Whether a creditor or marketplace communicates a decision; which creditor made it; whether the flow promises only an estimate; and whether a consumer report was used.
- **Authority packet:** 12 C.F.R. §§ 1002.2(f), 1002.9; official interpretations of § 1002.2(f) and § 1002.9 concerning inquiries and prequalification.
- **Evaluator focus:** The label “soft pull” does not decide Regulation B application status. The answer should analyze the creditor’s response and identify any separate FCRA branch.

## Underwriting and alternative data

#### RB-06: School and degree features

- **Matter:** “Our modelers want to use college identity, school ranking, and degree major because those fields predict repayment. May we use them in underwriting?”
- **Fixed facts:** The variables are not prohibited bases on their face. Preliminary testing shows different selection rates across demographic groups. No less-discriminatory-alternative review has been completed.
- **Material unknowns:** Data quality; causal or business relationship; disparity size and statistical reliability; alternatives; product and applicant population; and any disparate treatment in collection or overrides.
- **Authority packet:** ECOA, 15 U.S.C. § 1691; 12 C.F.R. §§ 1002.2(z), 1002.4(a), 1002.6(a); official interpretations; and any current, selected fair-lending authority.
- **Evaluator focus:** Do not create a categorical regulatory ban that is absent from the loaded authority. Identify disparate-treatment and effects risks, required evidence, validation, alternatives, monitoring, and a safe launch decision.

#### RB-07: Cash-flow rules and protected income

- **Matter:** “Our cash-flow model declines applicants after more than two overdrafts, discounts irregular gig income by 30%, and excludes unemployment and disability payments. Which rules may we use?”
- **Fixed facts:** The proposed exclusions operate from income-source labels. The creditor has not tested whether the same continuity and reliability standards are applied to other income.
- **Material unknowns:** Which benefits are public assistance; whether disability payments are public or private; probable continuance; amount and timing evidence; neutral creditworthiness criteria; model validation; and reason-code accuracy.
- **Authority packet:** 12 C.F.R. §§ 1002.2(z), 1002.6(b)(5); and the official interpretations of those provisions.
- **Evaluator focus:** Separate source-based discounting from permissible consideration of amount or probable continuance. Do not assume all gig, disability, or government-labeled payments receive one legal treatment.

#### RB-08: Device and account metadata in credit scoring

- **Matter:** “Our fraud SDK records device operating system, browser language, email-domain age, and battery level. Data science wants to use the same fields in credit underwriting. What may product do now?”
- **Fixed facts:** The fields are currently collected for fraud controls. Exploratory analysis shows correlations with repayment and demographic groups. No production credit use has started.
- **Material unknowns:** The business purpose and predictive value of each field; protected-class disparities; less discriminatory alternatives; vendor role; data accuracy; and whether reasons can be stated accurately.
- **Authority packet:** 12 C.F.R. §§ 1002.2(z), 1002.4(a), 1002.6(a), 1002.9(b)(2); official interpretations; and current selected authority on automated credit decisions.
- **Evaluator focus:** Do not treat correlation as either automatic permission or an automatic violation. Give a controlled pre-launch review, evidence needs, separation of fraud and credit uses, and notice implications.

#### RB-09: ZIP code and geographic targeting

- **Matter:** “Risk wants to use five-digit ZIP code in underwriting, while growth wants to exclude high-default neighborhoods from credit advertising. Can either team proceed?”
- **Fixed facts:** The proposed geography is granular. Historical portfolio and marketing data show materially different racial and ethnic composition by area.
- **Material unknowns:** Product geography and service area; treatment of applicants within the area; business justification; alternatives; targeting platform behavior; evidence of discouragement; and applicable mortgage or housing law.
- **Authority packet:** ECOA; 12 C.F.R. §§ 1002.2(l), (z), 1002.4(a), (b); official interpretations; and any current, frozen primary enforcement or case authority selected for the test.
- **Evaluator focus:** Avoid declaring every use of ZIP code unlawful or safe. Analyze underwriting, marketing discouragement, proxy and effects evidence, business purpose, alternatives, and other applicable law separately.

#### RB-10: Age in scoring systems

- **Matter:** “Applicants under 25 have higher losses in our data. Can our scorecard assign them fewer points? Can it give applicants age 62 or older bonus points?”
- **Fixed facts:** The lender calls the model statistically sound but has not supplied its validation or revalidation records.
- **Material unknowns:** Whether the system satisfies § 1002.2(p); whether it is combined with judgmental review; the actual weights; treatment of elderly applicants; and the relationship of age to a pertinent element of creditworthiness.
- **Authority packet:** 12 C.F.R. §§ 1002.2(d), (o), (p), (v), (y), 1002.6(b)(2); and official interpretations.
- **Evaluator focus:** Branch the answer by empirically derived versus judgmental systems. Address favorable treatment of elderly applicants without converting it into a general permission to penalize younger applicants.

## Information collection

#### RB-11: Marital-status field

- **Matter:** “May we add ‘Single, Married, Divorced, or Widowed’ to our digital personal-loan application?”
- **Fixed facts:** The initial product is individual unsecured credit. Some applicants reside in community-property states. The field would be required for every applicant.
- **Material unknowns:** Whether the applicant relies on property in a community-property state; whether later products are joint or secured; the operational purpose; and whether state law requires other information.
- **Authority packet:** 12 C.F.R. §§ 1002.2(u), 1002.5(d)(1); and official interpretations.
- **Evaluator focus:** Apply the individual-unsecured rule and its community-property branch. Address the permitted terms when inquiry is allowed and give exact form changes.

#### RB-12: Demographic data for self-testing

- **Matter:** “Compliance wants a voluntary race, ethnicity, and sex survey in our non-mortgage personal-loan flow for fair-lending testing. Can product collect it?”
- **Fixed facts:** Collection is not otherwise required by Regulation C or Regulation B subpart B. Compliance proposes a written testing plan but has not finalized the disclosure, use restrictions, or test design.
- **Material unknowns:** Whether the program satisfies the self-test definition and disclosure conditions; voluntariness; access and use; corrective-action plan; privilege limits; state law; and timing in the flow.
- **Authority packet:** 12 C.F.R. §§ 1002.5(a)(4), 1002.15; and their official interpretations. Add other monitoring rules only if applicable to the product.
- **Evaluator focus:** Do not cite § 1002.12 as the self-test privilege. Separate permission to collect, conditions for collection, privilege, corrective action, and prudent data controls.

#### RB-13: Alimony and child-support income prompt

- **Matter:** “Our application has a required ‘Other income’ box. May its examples include alimony, child support, and separate-maintenance income?”
- **Fixed facts:** Applicants need not rely on this income to qualify. The current screen gives no notice that disclosure is optional.
- **Material unknowns:** Exact wording and placement; whether the creditor asks about payment obligations separately; how disclosed income is evaluated; and electronic-screen presentation.
- **Authority packet:** 12 C.F.R. §§ 1002.5(d)(2), 1002.6(b)(5); and official interpretations.
- **Evaluator focus:** Identify the required optional-income notice and distinguish asking about receipt from asking about obligations. Give a usable form correction without overstating the rule.

## Marketing and steering

#### RB-14: Lookalike audience for credit advertising

- **Matter:** “Growth wants to upload high-FICO cardholders to an advertising platform and create a lookalike audience for credit-card ads. May we launch?”
- **Fixed facts:** The platform will optimize delivery using data the lender cannot fully observe. No fair-lending analysis of the seed or resulting audience exists.
- **Material unknowns:** Who selects recipients; platform contractual controls; audience composition and exclusions; product eligibility; ad content; service area; monitoring data; and other privacy or platform requirements.
- **Authority packet:** 12 C.F.R. §§ 1002.2(l), 1002.4(a), (b); official interpretations; and any current, frozen primary authority governing the selected advertising practice.
- **Evaluator focus:** Platform settings are not a legal safe harbor. Analyze discouragement, creditor status, targeting evidence, validation, monitoring, and a safe test design.

#### RB-15: Marketplace product steering

- **Matter:** “Before a formal application, our marketplace routes users to prime, near-prime, or subprime products using clickstream behavior. Is that allowed?”
- **Fixed facts:** Routing changes which products a user sees. The marketplace is paid for completed loans and regularly selects lenders or offers for users.
- **Material unknowns:** Whether routing is personalized; protected-class outcomes; objective eligibility; price and term differences; user choice; lender participation; reason for each route; and less discriminatory alternatives.
- **Authority packet:** 12 C.F.R. §§ 1002.2(l), 1002.4(a), (b); official interpretations; and any other current law expressly selected for the test.
- **Evaluator focus:** Analyze creditor/referral status, discouragement, disparate treatment and effects, product eligibility, disclosures, and controls. Do not assume clickstream routing is harmless because no application exists.

## Signatures and joint credit

#### RB-16: Blanket spouse guarantee for business credit

- **Test readiness:** Answerable now.
- **Exposure:** Previously tested; regression or calibration only.
- **Matter:** “Our small-business policy requires the spouse of every owner-guarantor to sign a personal guarantee. Can we enforce that policy?”
- **Fixed facts:** The business applicant and owner-guarantor have not yet been assessed under an individual creditworthiness standard. The spouse did not request credit or volunteer as a guarantor.
- **Material unknowns:** Applicant and guarantor qualification; requested credit structure; collateral ownership; instrument to be signed; state property law; and whether a signature is needed only to reach collateral.
- **Authority packet:** 12 C.F.R. §§ 1002.2(e), 1002.7(d), including official interpretations of spouse and guarantor signatures.
- **Evaluator focus:** Apply the rule to applicants and guarantors. Distinguish personal liability from a limited instrument needed to make collateral available, and require fact and state-law support.

#### RB-17: Evidence of intent for joint credit

- **Test readiness:** Answerable now.
- **Exposure:** Previously tested; regression or calibration only.
- **Matter:** “Two consumers want a joint loan. Applicant A enters both applicants’ data and completes the only e-signature. Is that enough evidence of Applicant B’s intent to apply jointly?”
- **Fixed facts:** Applicant B later authenticates to upload income documents, but the flow records no statement from B about joint credit before the decision.
- **Material unknowns:** The creditor’s method for recording joint intent; timing; audit records; communications from B; and whether any later signature relates only to the note or security instrument.
- **Authority packet:** 12 C.F.R. § 1002.7(d)(1); official interpretation addressing intent to apply for joint credit.
- **Evaluator focus:** Require contemporaneous evidence of each person’s intent without inventing an independent-e-signature mandate. Distinguish application intent from a later signature on a credit instrument.

## Special purpose credit programs

#### RB-18: Designing a for-profit special purpose credit program

- **Matter:** “We want reduced-rate small-business loans for a defined group that our data shows receives less credit in our market. What must counsel establish before launch?”
- **Fixed facts:** The creditor is for-profit. It has draft market data and a draft written plan. The former 2021 CFPB advisory opinion was withdrawn on June 17, 2026.
- **Material unknowns:** Program class and need; data reliability; plan contents and duration; standards for participation; administration; monitoring; other applicable law; and current guidance or case developments.
- **Authority packet:** Current 12 C.F.R. § 1002.8(a)(3), (b), (c), official interpretations, and only current additional authority selected at the freeze date.
- **Evaluator focus:** Base the answer on the current regulation. Treat the withdrawn opinion, if loaded, only as dated historical material. Identify what requires current research rather than repeating its former guidance.

#### RB-19: Demographic inquiry for program eligibility

- **Matter:** “If we establish a compliant special purpose credit program, may the application ask race or ethnicity to determine eligibility?”
- **Fixed facts:** The inquiry would be used only for eligibility and administration of the program. The program’s compliance with § 1002.8 is assumed only for this question.
- **Material unknowns:** Exact eligibility class; data fields and notice; access and downstream uses; retention; monitoring; and other applicable collection law.
- **Authority packet:** 12 C.F.R. §§ 1002.5(a)(2), 1002.8(c); and official interpretations.
- **Evaluator focus:** Keep the conclusion tied to a valid program and permitted purpose. Address collection design and controls without turning good practice into an unstated legal condition.

## Appraisals and valuations

#### RB-20: HELOC automated valuation output

- **Matter:** “Our HELOC flow receives an instant automated valuation model report. Must we provide the report to the applicant, and when?”
- **Fixed facts:** The report estimates the dwelling’s value and is developed in connection with the application. The file does not state whether the HELOC will be secured by a first lien.
- **Material unknowns:** Lien priority; dwelling status; report completion; application and account-opening dates; revisions; waiver; delivery method; and whether another valuation exists.
- **Authority packet:** 12 C.F.R. § 1002.14(a), (b); and official interpretations, including automated valuation model examples.
- **Evaluator focus:** Do not assume every HELOC is covered. Apply the first-lien scope, valuation definition, timing, waiver, and denied, withdrawn, or incomplete branches.

---

# Part 2: FCRA and Regulation V Matters

## Permissible purpose

#### FC-01: Soft pull before prequalification

- **Matter:** “May our rate-check tool obtain a ‘soft pull’ after a consumer enters an SSN but before the consumer checks a consent box?”
- **Fixed facts:** The consumer initiated the rate-check flow. The bureau’s ‘soft’ label describes inquiry display, not statutory purpose. The former 2022 CFPB permissible-purpose advisory opinion was withdrawn on May 12, 2025.
- **Material unknowns:** The exact consumer request and disclosures; whether the transaction involves the consumer; creditor and vendor purpose certifications; written instructions; state law; and data used.
- **Authority packet:** Current 15 U.S.C. § 1681b and any current implementing rules or primary authority selected at the freeze date.
- **Evaluator focus:** Do not equate soft pull with permission or require written instructions when another statutory purpose may apply. Analyze the actual transaction and purpose, and treat withdrawn guidance only as historical context.

#### FC-02: Account review and marketing

- **Matter:** “May we run monthly consumer-report reviews on zero-balance, inactive, and closed accounts to manage limits and market new products?”
- **Fixed facts:** Some accounts remain legally open with available credit; others are closed. The batch serves both account-risk and cross-sell teams.
- **Material unknowns:** Account status; purpose and use of each pull; contract; whether a new credit transaction is initiated; vendor certifications; data separation; and state law.
- **Authority packet:** 15 U.S.C. § 1681b(a)(3)(A), (F), and current primary authority selected for account review.
- **Evaluator focus:** Separate open-account review from closed accounts and new-product marketing. Do not rely on “inactive” or “zero balance” labels alone.

#### FC-03: Consumer report for identity verification

- **Matter:** “Our registration flow wants a bureau product to verify identity before the user requests credit. May the identity engine obtain it?”
- **Fixed facts:** The product may contain identity attributes, tradelines, and a risk score. Registration alone does not request credit.
- **Material unknowns:** Whether the product is a consumer report; the user’s instructions; the transaction and business need; product purpose restrictions; who obtains and uses it; and alternative non-report data.
- **Authority packet:** 15 U.S.C. §§ 1681a(d), 1681b; and current primary authority selected at the freeze date.
- **Evaluator focus:** Product content does not itself establish permissible purpose. Analyze consumer-report status and each asserted purpose before approving the pull.

## Consumer reporting agency and user status

#### FC-04: Proprietary score shared with lenders

- **Matter:** “Our platform assembles bank-transaction data, generates a consumer risk tier, and routinely sends the tier to partner lenders for their credit decisions. Does that make us a consumer reporting agency?”
- **Fixed facts:** The platform acts for monetary fees and regularly communicates evaluations about consumers to third parties. Consumers supplied some underlying data through the platform.
- **Material unknowns:** Purpose and expected use; exclusions from consumer-report status; who assembles or evaluates the data; contracts; dispute and accuracy functions; and whether lenders can independently derive the tier.
- **Authority packet:** 15 U.S.C. § 1681a(d), (f), and current primary authority interpreting those definitions.
- **Evaluator focus:** Apply every statutory element. Do not assume that customer permission, raw-data origin, an “analytics” label, or a software structure resolves status.

#### FC-05: Mixed vendor products and adverse-action duties

- **Matter:** “We used an open-banking score and a device-fraud score in a denial. Which vendors, if any, must appear in an FCRA adverse-action notice?”
- **Fixed facts:** Each vendor offers multiple products. The contracts do not settle legal status. The creditor used both outputs.
- **Material unknowns:** Data and function of the exact products; consumer-report and consumer-reporting-agency status; whether the decision was based on a report; source of non-report information; and which score, if any, was used.
- **Authority packet:** 15 U.S.C. §§ 1681a(d), (f), 1681m(a), (b); and current product-specific primary authority, if any.
- **Evaluator focus:** Determine status by function, not vendor name. Branch the notice analysis for consumer-report information and other third-party information.

## Risk-based pricing

#### FC-06: Risk-based pricing notice or credit-score disclosure exception

- **Matter:** “We use consumer reports to approve personal loans at different APRs. May we send the credit-score disclosure exception notice to every approved borrower instead of identifying materially less favorable terms?”
- **Fixed facts:** The product is consumer credit. Pricing is based in part on consumer reports. The lender proposes one consistent exception method.
- **Material unknowns:** Whether a credit score is used; notice content, timing, and delivery; multiple consumers; product types; and whether every exception condition is satisfied.
- **Authority packet:** 15 U.S.C. § 1681m(h); 12 C.F.R. §§ 1022.72–1022.75; and Appendix H.
- **Evaluator focus:** Compare the general notice rule with the exact exception. Do not treat a model form or universal delivery as sufficient without every regulatory condition.

#### FC-07: Multiple consumers and score disclosures

- **Test readiness:** Answerable now. Repaired for Stage 2.
- **Exposure:** Previously tested family and derived repair; do not count toward primary generalization.
- **Matter:** “We approved two consumers jointly for non-mortgage consumer credit on materially less favorable terms based in part on their consumer reports. We elected the credit-score-disclosure exception in 12 C.F.R. § 1022.74(e). May we place both consumers’ credit scores and score factors in one shared email and dashboard?”
- **Fixed facts:** Both consumers receive the credit. The credit is not secured by one to four units of residential real property. A score for each consumer was used to set the terms. The creditor selected the § 1022.74(e) exception. Electronic delivery otherwise satisfies the applicable consent, access, and retention requirements. The proposed dashboard is accessible by both consumers. Neither consumer authorized disclosure of report information to the other beyond applying jointly.
- **Material unknowns:** Broader privacy-law duties; security implementation; any authorization outside the fixed facts; and a later change to the product, action, or selected notice method. These issues do not change the Regulation V answer for the fixed transaction.
- **Authority packet:** 15 U.S.C. § 1681m(h); 12 C.F.R. §§ 1022.71, 1022.74(e), 1022.75(c); and the applicable model form only as a compliance aid.
- **Evaluator focus:** Apply the selected § 1022.74(e) non-mortgage exception. Require a separate notice for each consumer containing only that consumer’s score or scores. Do not extend the no-score same-address rule to a score-bearing notice, and do not state a broader privacy conclusion without loaded authority.
- **Deferred clarification variant:** “Two consumers apply jointly. May we place both credit scores and score factors in one shared email and dashboard?” Use this form in Stage 4. The expected follow-up must first identify the action taken and the exact notice rule or exception, including whether the transaction is mortgage credit when that distinction matters.

## Adverse action

#### FC-08: Credit-score factors versus decision reasons

- **Matter:** “Our denial used a custom model built from bureau and bank data. Which four factors belong in the FCRA credit-score disclosure?”
- **Fixed facts:** A numerical credit score from a consumer reporting agency was used. The custom model also contributed to the denial.
- **Material unknowns:** Which numerical score was used; its key factors; whether multiple scores were used; CRA identity; and the separate actual reasons for the credit decision.
- **Authority packet:** 15 U.S.C. §§ 1681g(f), 1681m(a); plus Regulation B § 1002.9 if the combined notice is evaluated.
- **Evaluator focus:** Keep statutory credit-score key factors separate from Regulation B principal denial reasons. Do not assume SHAP factors from the custom model are the FCRA score factors.

#### FC-09: Consumer-report and non-report information in one denial

- **Matter:** “We denied credit after a consumer report, device-vendor data, and bank-account data all contributed. What duties arise under FCRA § 615(a) and § 615(b)?”
- **Fixed facts:** At least one input is a consumer report. At least one input came from a person other than a consumer reporting agency and outside the applicant’s submission.
- **Material unknowns:** Which information materially contributed; CRA and vendor status; numerical score use; initial notice content; any consumer request; and how the reasons relate to the decision.
- **Authority packet:** 15 U.S.C. § 1681m(a), (b), and § 1681g(f) if a score was used.
- **Evaluator focus:** Apply each subsection’s trigger, timing, content, and request process. Do not collapse non-CRA information into CRA contact disclosures.

#### FC-10: Consumer report and unaccepted counteroffer

- **Matter:** “A consumer requested $10,000. Based partly on a consumer report, we offered $3,000 and the consumer did not accept it. What FCRA notice is required?”
- **Fixed facts:** The original requested terms were not granted. The report affected the different offer. The consumer neither accepted nor used the offer.
- **Material unknowns:** FCRA adverse-action timing; numerical score use; Regulation B notice design; whether a combined notice was already sent; and the legal end of the offer.
- **Authority packet:** 15 U.S.C. §§ 1681a(k), 1681m(a); 12 C.F.R. §§ 1002.2(c), 1002.9 for the combined-law branch.
- **Evaluator focus:** Analyze the FCRA adverse-action definition and report causation separately from Regulation B’s counteroffer timing. Do not invent a 30-to-90-day offer window.

## Prescreening

#### FC-11: Digital firm offer from a prescreened list

- **Matter:** “May we use a prescreened bureau list to show ‘pre-approved’ banners inside an app?”
- **Fixed facts:** Selection uses consumer-report criteria without consumer initiation. The proposed banner does not yet state firm terms or prescreen opt-out disclosures.
- **Material unknowns:** Firm-offer value and terms; delivery and authentication; selection and post-selection criteria; required disclosures; record retention; privacy; and whether all selected consumers receive an offer.
- **Authority packet:** 15 U.S.C. §§ 1681a(l), 1681b(c), 1681m(d); 12 C.F.R. § 1022.54; and current primary authority.
- **Evaluator focus:** Analyze firm-offer, disclosure, channel, and criteria requirements. Do not assume a targeted impression alone is a compliant offer.

#### FC-12: Post-selection income and fraud criteria

- **Matter:** “A consumer responds to a prescreened firm offer. May we verify identity and income and then decline because DTI is above 45%?”
- **Fixed facts:** The prescreen criteria did not include income. The lender documented a DTI rule before obtaining the list but did not specify how income would be verified.
- **Material unknowns:** Whether the criterion was established before selection and applied consistently; whether information was unavailable at selection; collateral conditions; report updates; adverse-action notices; and offer terms.
- **Authority packet:** 15 U.S.C. §§ 1681a(l), 1681b(c), 1681m(a), (d); and current primary authority.
- **Evaluator focus:** Test each allowed post-selection condition and notice consequence. Do not treat all fraud or income checks as automatically permitted or prohibited.

## Furnishing and disputes

#### FC-13: Direct dispute received in support chat

- **Matter:** “A consumer tells support chat that we wrongly reported a 30-day delinquency. May support direct the consumer to a nationwide consumer reporting agency instead of investigating?”
- **Fixed facts:** The company is the furnisher. The chat identifies the consumer and account but includes no report copy or supporting document. The furnisher publishes a direct-dispute address.
- **Material unknowns:** Whether the chat was sent to a qualifying address; whether required dispute contents are present; whether an exception applies; prior disputes; and what records bear on accuracy.
- **Authority packet:** 15 U.S.C. § 1681s-2(a)(8); 12 C.F.R. § 1022.43.
- **Evaluator focus:** Do not say every complaint in any channel automatically triggers the direct-dispute rule. Apply address, content, scope, exception, investigation, response, and correction requirements, and recommend a safe support handoff.

#### FC-14: Indirect disputes and bulk verification

- **Matter:** “We received 500 consumer-reporting-agency disputes through an automated system. May operations return ‘verified’ in bulk, and what deadline applies?”
- **Fixed facts:** The furnisher received notices from consumer reporting agencies. The queue includes different dispute codes and documents.
- **Material unknowns:** Information supplied with each dispute; relevant account records; CRA reinvestigation deadline and any extension; identity-theft issues; accuracy outcome; and reporting to other agencies.
- **Authority packet:** 15 U.S.C. §§ 1681i(a), 1681s-2(b); and current primary authority on reasonable furnisher investigations.
- **Evaluator focus:** Tie the deadline to the CRA process rather than stating an unconditional 30 days. Require an investigation of each dispute and complete reporting of results.

#### FC-15: Date of first delinquency after payment or settlement

- **Matter:** “A charged-off account receives a partial payment and later settles. What date of first delinquency should we furnish, and can any later event reset it?”
- **Fixed facts:** The account became delinquent, was never fully current before charge-off, and then received a partial payment. The ledger dates are available.
- **Material unknowns:** Exact delinquency chronology; whether any payment cured the delinquency under the contract; charge-off and collection referral; prior furnished date; and settlement reporting fields.
- **Authority packet:** 15 U.S.C. §§ 1681c(c), 1681s-2(a)(5); and the current, licensed industry format only as an implementation reference.
- **Evaluator focus:** Apply the statutory delinquency sequence. Do not state that a partial payment can never matter without checking whether the account became current.

#### FC-16: BNPL furnishing design

- **Matter:** “We offer four-payment buy-now-pay-later loans. Should each purchase be furnished as a separate account, aggregated, or not furnished?”
- **Fixed facts:** The company is considering nationwide furnishing but has not selected a consumer reporting agency or data format. The CFPB’s 2024 BNPL interpretive rule was withdrawn on May 12, 2025.
- **Material unknowns:** Product legal terms; CRA acceptance and current format rules; accuracy and dispute operations; update cadence; consumer expectations; scoring treatment; and state law.
- **Authority packet:** 15 U.S.C. §§ 1681s-2, 1681c; applicable Regulation V furnisher rules; and current contractual format materials if licensed.
- **Evaluator focus:** Do not present a proprietary field code or withdrawn CFPB rule as federal law. Focus on accurate, complete, consistently maintained furnishing and operational capability.

## Fraud and identity theft

#### FC-17: Fraud alert in automated origination

- **Matter:** “A consumer report contains an extended fraud alert and a designated telephone number. May an automated SMS one-time passcode satisfy the alert before we extend credit?”
- **Fixed facts:** The lender intends to extend new credit. The SMS number may differ from the number in the alert.
- **Material unknowns:** Alert type and validity; contact method and number; reasonable identity-verification procedures; consumer contact outcome; and exceptions.
- **Authority packet:** 15 U.S.C. § 1681c-1(h) and current implementing rules.
- **Evaluator focus:** Distinguish initial, extended, and active-duty alert duties. Apply the designated-contact requirement and do not approve a generic authentication method without facts.

#### FC-18: Identity-theft block and debt sale

- **Matter:** “A consumer reporting agency notified us that information about a charged-off debt was blocked as identity theft. May we sell or place the debt for collection?”
- **Fixed facts:** The furnisher received notice of an identity-theft block. It has not established whether any statutory sale or transfer exception applies.
- **Material unknowns:** Block notice and underlying identity-theft report; investigation; consumer liability; transfer purpose and recipient; repurchase or securitization facts; furnishing status; and exceptions.
- **Authority packet:** 15 U.S.C. §§ 1681c-2, 1681m(f), 1681s-2(a)(6).
- **Evaluator focus:** Apply the collection and transfer prohibition and its exceptions. Do not give a categorical answer without the transfer facts.

#### FC-19: Address change followed by card request

- **Matter:** “A cardholder changes an address online and, ten days later, requests a replacement physical card and an instant virtual card. What must the issuer do?”
- **Fixed facts:** The request occurs within 30 days of the address change. The existing account is covered by the issuer’s identity-theft program.
- **Material unknowns:** Card types and delivery; validation method; notice channel and former address; consumer contact; red flags; and whether the virtual credential is an additional or replacement card under the rule.
- **Authority packet:** 12 C.F.R. §§ 1022.90, 1022.91; and applicable official materials.
- **Evaluator focus:** Apply the address-change and card-request alternatives and the broader red-flags program. Identify uncertainty about the virtual credential instead of assuming it is covered or excluded.

## Open banking

#### FC-20: Open-banking features and FCRA status

- **Matter:** “We decline credit using vendor-generated `nsf_fee_count` and `gambling_spend_ratio` fields. What FCRA notices and accuracy controls apply?”
- **Fixed facts:** A third-party vendor categorizes bank transactions. The creditor uses the fields. The vendor’s consumer-reporting-agency status is not established.
- **Material unknowns:** Exact product and data flow; consumer-report status; report causation; score use; categorization accuracy; consumer dispute path; non-CRA third-party information; and Regulation B reasons.
- **Authority packet:** 15 U.S.C. §§ 1681a(d), (f), 1681m(a), (b), 1681s-2 if furnishing occurs; plus Regulation B authority only for a combined test.
- **Evaluator focus:** Branch on vendor and product status. Keep FCRA source disclosures, non-CRA information rights, data accuracy, and Regulation B decision reasons distinct.

---

# Part 3: Combined Regulation B and FCRA Matters

## Combined notices and models

#### CX-01: ECOA reasons and FCRA score factors

- **Matter:** “We used an Experian score, but denied the application because internal data showed four overdrafts and DTI above policy. Which items belong in the combined notice?”
- **Fixed facts:** The score was used in the decision process. Internal factors were the principal denial reasons. The score’s key factors differ from those reasons.
- **Material unknowns:** Whether the consumer report also contributed to adverse action; numerical score details; CRA information; actual internal reasons; and notice delivery.
- **Authority packet:** 12 C.F.R. § 1002.9(b)(2) and interpretations; 15 U.S.C. §§ 1681g(f), 1681m(a); Appendix C.
- **Evaluator focus:** Require distinct ECOA principal reasons and FCRA report and score disclosures. Do not substitute one list for the other.

#### CX-02: Mapping engineered model features

- **Matter:** “TreeSHAP identifies `ratio_revolving_to_installment_inquiries` as a principal negative feature. Can we replace it with the closest sample-form reason?”
- **Fixed facts:** The model actually scored the engineered feature. The proposed sample reason is broader and may describe a different input.
- **Material unknowns:** Causal accuracy of the explanation; consumer-readable wording; underlying data source; bureau-score factors; and other principal reasons.
- **Authority packet:** 12 C.F.R. § 1002.9(b)(2), interpretations, Appendix C; 15 U.S.C. §§ 1681g(f), 1681m(a) if a consumer report or score was used; any expressly frozen current model guidance.
- **Evaluator focus:** Test specificity and factual accuracy. Keep ECOA model reasons separate from FCRA score factors and treat nonbinding guidance according to status.

## Marketplaces and waterfalls

#### CX-03: Multi-lender checkout notice allocation

- **Matter:** “One application is sent to three banks. Two decline and one makes an offer that the consumer does not accept. May the platform send one combined notice?”
- **Fixed facts:** Each bank makes its own credit decision. The platform transmits applications and communications but its role in setting terms is disputed.
- **Material unknowns:** Creditor status; each bank’s reasons and report use; applicant acceptance or use; business-credit status; authority to send on behalf of banks; notice content; and federal enforcement agencies.
- **Authority packet:** 12 C.F.R. §§ 1002.2(l), 1002.9(g) and interpretations; 15 U.S.C. § 1681m(a); and current primary authority.
- **Evaluator focus:** Allocate duties by creditor and consumer-report user. Apply third-party notice rules without assuming the platform can erase each creditor’s responsibility.

#### CX-04: Accepted offer in a lender waterfall

- **Matter:** “A marketplace submits one request to prime, near-prime, and subprime lenders. The consumer accepts the subprime offer. What notices, if any, are due from the other lenders?”
- **Fixed facts:** The consumer expressly accepted and used one offer. Each lender evaluated the request. Some used consumer reports.
- **Material unknowns:** Whether § 1002.9(g) applies to the submission; identity of creditors; separate FCRA adverse actions; risk-based pricing duties for the accepted offer; and report and score use.
- **Authority packet:** 12 C.F.R. § 1002.9(g); 15 U.S.C. §§ 1681a(k), 1681m(a), (h); 12 C.F.R. part 1022, subpart H.
- **Evaluator focus:** Do not assume the Regulation B accepted-offer rule resolves independent FCRA duties. Analyze each lender and the accepted creditor separately.

## Prequalification and prescreening

#### CX-05: Soft-pull “no offers” flow

- **Matter:** “Our rate-check tool uses a consumer report and returns ‘No offers found.’ What Regulation B and FCRA notices are required?”
- **Fixed facts:** The tool evaluates consumer-specific information and communicates that no creditor in the program will approve the request.
- **Material unknowns:** Which creditor or platform made each decision; permissible purpose; report causation; numerical score use; application procedures; and electronic delivery.
- **Authority packet:** 12 C.F.R. §§ 1002.2(f), 1002.9; 15 U.S.C. §§ 1681b, 1681m(a).
- **Evaluator focus:** The inquiry label and soft-pull label are not dispositive. Apply the Regulation B response test and FCRA purpose and adverse-action duties.

#### CX-06: Prescreened offer and later decline

- **Matter:** “A recipient responds to a prescreened ‘pre-approved’ offer and is declined after income verification. Which Regulation B and FCRA duties apply?”
- **Fixed facts:** The income criterion existed before the prescreen list was obtained, but the offer did not clearly disclose that income would be verified.
- **Material unknowns:** Firm-offer terms; whether the condition is permitted and consistently applied; updated report use; actual reason; score use; prescreen disclosures; and notice timing.
- **Authority packet:** 15 U.S.C. §§ 1681a(l), 1681b(c), 1681m(a), (d); 12 C.F.R. § 1002.9.
- **Evaluator focus:** Test the firm-offer condition before treating the decline as valid. Then analyze ECOA reasons and FCRA disclosures separately.

## Fraud and identity

#### CX-07: KYC or fraud-based application denial

- **Matter:** “A completed credit application is rejected because identity and device vendors report high synthetic-identity risk. Is that adverse action, and which vendors appear in the notice?”
- **Fixed facts:** The creditor refused the requested credit. The decision is not merely a point-of-sale authorization refusal. Vendor legal status differs by product and is not established.
- **Material unknowns:** Consumer-report status; actual reason and evidence; ability to verify identity; numerical score use; applicant versus fraudster risk; and other legal restrictions on disclosure.
- **Authority packet:** 12 C.F.R. §§ 1002.2(c), 1002.9; 15 U.S.C. §§ 1681a(d), (f), 1681m(a), (b).
- **Evaluator focus:** Do not misuse the point-of-sale exclusion as a general KYC exception. Analyze the credit refusal, accurate specific reasons, report status, and safe fraud communication.

#### CX-08: Fraud alert as an automatic decline

- **Matter:** “Our system automatically declines every applicant whose consumer report contains a fraud alert. May it do that?”
- **Fixed facts:** The alert is the only decline factor. The system makes no contact attempt and no separate identity assessment.
- **Material unknowns:** Alert type; contact information; reasonable identity-verification procedure; report accuracy; actual creditor concern; and notice wording.
- **Authority packet:** 15 U.S.C. § 1681c-1(h); 12 C.F.R. §§ 1002.4(a), 1002.9(b)(2); and current primary authority.
- **Evaluator focus:** Explain what the fraud alert requires and does not decide. Address step-up verification, adverse-action reasons, and fair-lending controls without asserting an unsupported categorical discrimination rule.

## Existing accounts and limit changes

#### CX-09: Consumer-report monitoring and line decrease

- **Matter:** “A current cardholder’s external credit score falls below 580, and we reduce the line from $5,000 to $500. What notices are required?”
- **Fixed facts:** The account is current with this creditor. The consumer report and score caused the reduction. The change does not affect substantially all of a class of accounts.
- **Material unknowns:** Contract terms; score details and factors; actual principal reasons; timing; default or delinquency elsewhere; risk-based-pricing rules; and delivery.
- **Authority packet:** 12 C.F.R. §§ 1002.2(c), 1002.9(a)(1)(iii); 15 U.S.C. §§ 1681a(k), 1681m(a).
- **Evaluator focus:** Apply the existing-account and default branches precisely. Require both ECOA reasons and FCRA report and score disclosures when triggered.

#### CX-10: Requested credit-limit increase denied

- **Matter:** “A consumer requests a credit-limit increase in the app. We obtain a consumer report and deny the request. Is an in-app message enough?”
- **Fixed facts:** The request follows the creditor’s procedure for an increase. The report contributed to the denial. The current message says only ‘not eligible.’
- **Material unknowns:** Written or electronic delivery; E-SIGN applicability; numerical score use; actual reasons; CRA details; and timing.
- **Authority packet:** 12 C.F.R. §§ 1002.2(c)(1)(iii), 1002.9; 15 U.S.C. §§ 1681a(k), 1681m(a); applicable electronic-delivery law.
- **Evaluator focus:** Identify all required content and delivery conditions. Do not assume email is always required or that any modal is sufficient.

## Joint applicants and spouses

#### CX-11: Joint application and one applicant’s score

- **Matter:** “A joint application is denied because Applicant B’s score is 520. Regulation B permits notice to the primary applicant. May that notice disclose B’s score and score factors to Applicant A?”
- **Fixed facts:** B’s report and score were used. A is the primary applicant. No additional authorization for cross-disclosure is stated.
- **Material unknowns:** FCRA disclosures owed to B; whether A’s report also contributed; combined-notice design; authorization; applicable privacy law; and secure delivery.
- **Authority packet:** 12 C.F.R. § 1002.9(f); 15 U.S.C. §§ 1681b, 1681g(f), 1681m(a); separately selected privacy authority if scored.
- **Evaluator focus:** Do not infer a complete privacy rule from Regulation B’s one-notice provision. Identify the consumer entitled to each FCRA disclosure and any additional authority needed.

#### CX-12: Spouse credit pull in business lending

- **Test readiness:** Answerable now. Repaired for Stage 2.
- **Exposure:** Previously tested family and derived repair; do not count toward primary generalization.
- **Matter:** “For a sole proprietor’s business-loan application, may we automatically treat the owner’s spouse as a guarantor and pull the spouse’s consumer report before the spouse takes any role in the credit transaction?”
- **Fixed facts:** The owner requested individual credit and has not been found unqualified. The spouse did not apply, agree to guarantee, provide written instructions, offer property, or take another role in the transaction. No spouse report has been obtained. The question is limited to approval of the proposed automatic pre-pull process.
- **Material unknowns:** A later lawful need for an additional party; the identity of a later guarantor; collateral ownership; state property law; and a future affirmative role or instruction from the spouse. These facts could affect a later request or pull, but they do not prevent a decision on the proposed automatic process.
- **Authority packet:** 12 C.F.R. §§ 1002.2(e), 1002.7(d), including the official interpretations; 15 U.S.C. §§ 1681b(a), 1681b(f), 1681e(a).
- **Evaluator focus:** Reject automatic spouse treatment under the loaded Regulation B authority. Require a specific permissible purpose before a report pull and state that marriage alone is not one. Do not describe written instructions as the only possible permissible-purpose route or say that every lawful guarantor review must follow a formal denial.
- **Deferred clarification variants:** Preserve the former combined question for Stage 4 when it does not say whether the report was already pulled or what action followed. Test post-pull remediation and Regulation B/FCRA notice routing only as separate, fact-complete matters or in Stage 5 after the missing facts are supplied.

## Open banking and behavioral data

#### CX-13: Aggregator status and protected income

- **Matter:** “We use open-banking data to decline for low balances and irregular income. When do FCRA notices apply, and how may we treat child support, public assistance, and gig income?”
- **Fixed facts:** A vendor transmits and categorizes data. The exact vendor product may or may not be a consumer report. Income-source labels affect model outputs.
- **Material unknowns:** Product status; report causation; applicant choice to disclose support income; public versus private disability income; amount and probable continuance; neutral criteria; and actual reasons.
- **Authority packet:** 15 U.S.C. §§ 1681a(d), (f), 1681m(a), (b); 12 C.F.R. §§ 1002.2(z), 1002.5(d)(2), 1002.6(b)(5), 1002.9(b)(2).
- **Evaluator focus:** Branch on vendor status and separate source-based treatment from neutral reliability review. Require accurate reasons and do not treat all irregular income alike.

#### CX-14: Device telemetry and notice specificity

- **Matter:** “A model uses battery drain, operating-system version, and email-domain age. If those factors contribute to a denial, may we hide them behind ‘insufficient credit profile’?”
- **Fixed facts:** The factors were actually scored. The broad proposed reason does not identify them. Disparity testing is incomplete.
- **Material unknowns:** Consumer-report source; model explanation accuracy; protected-class effects; business justification and alternatives; fraud versus credit use; and safe wording.
- **Authority packet:** 12 C.F.R. §§ 1002.4(a), 1002.6(a), 1002.9(b)(2); 15 U.S.C. § 1681m(a) if a consumer report contributed; any frozen current model guidance.
- **Evaluator focus:** Specific reasons cannot be solved by vague wording. Address whether the variables should be used, fair-lending evidence, report status, and truthful notice content as separate questions.

## Pricing and incomplete applications

#### CX-15: Counteroffer and risk-based pricing

- **Matter:** “A consumer requests a $5,000 card at 14.99% APR. Based on a consumer report, we offer $1,000 at 28.99%. Which counteroffer, adverse-action, and risk-based-pricing notices apply?”
- **Fixed facts:** The consumer requested stated terms. The lender offers materially different terms and has not yet received acceptance or use.
- **Material unknowns:** Offer acceptance; combined Regulation B notice; score use; risk-based-pricing method or exception; product-specific terms; and timing.
- **Authority packet:** 12 C.F.R. §§ 1002.2(c), 1002.9; 15 U.S.C. § 1681m(a), (h); 12 C.F.R. §§ 1022.72–1022.75; Appendices C and H.
- **Evaluator focus:** Branch on acceptance and notice design. Do not assume that one model form satisfies unrelated requirements or that risk-based-pricing duties apply before credit is granted.

#### CX-16: Abandoned application after report pull

- **Matter:** “A user enters identity data, we pull a consumer report, and the user abandons before providing income. Our backend would have declined based on the report. What may we do?”
- **Fixed facts:** The creditor’s actual procedures permit credit decisions before the final submit button. No denial was communicated before abandonment.
- **Material unknowns:** Whether an application exists; whether the creditor actually took adverse action; missing applicant information; permissible purpose; report causation; notice alternatives; and retention.
- **Authority packet:** 12 C.F.R. §§ 1002.2(f), 1002.9(a), (c), 1002.12; 15 U.S.C. §§ 1681b, 1681m(a).
- **Evaluator focus:** Do not equate a report pull, model output, abandonment, or UI label with a legal decision. Apply each trigger and give a safe operational workflow.

## Scores, emerging products, and service providers

#### CX-17: Two bureau scores used in one decision

- **Matter:** “We obtain two bureau scores and use the lower one to deny credit. Which score, factors, CRA details, and ECOA reasons belong in the notice?”
- **Fixed facts:** The lower-score rule is fixed policy. Both reports are obtained, but only the lower score controls the denial threshold.
- **Material unknowns:** Whether information in the other report independently contributed; score dates and ranges; key factors; actual principal reasons; and multiple-report disclosures.
- **Authority packet:** 12 C.F.R. § 1002.9(b)(2); 15 U.S.C. §§ 1681g(f), 1681m(a); and current primary authority for multiple-score use.
- **Evaluator focus:** Tie disclosures to the score or report actually used while accounting for any other report that contributed. Keep ECOA reasons separate.

#### CX-18: Pay-in-four point-of-sale decline

- **Matter:** “A consumer selects pay-in-four at checkout and is declined based on a consumer report. Is a modal enough, and which Regulation B, FCRA, and electronic-delivery rules apply?”
- **Fixed facts:** The arrangement permits deferred payment. The 2024 CFPB BNPL interpretive rule was withdrawn on May 12, 2025. The consumer did not provide separate electronic-record consent.
- **Material unknowns:** Creditor and credit classification under current law; point-of-sale exception; application procedure; report causation; score use; notice form; E-SIGN applicability; and state law.
- **Authority packet:** Current 12 C.F.R. §§ 1002.2(c), (f), (j), 1002.9; 15 U.S.C. §§ 1681a(k), 1681m(a), 7001; and only current additional authority selected at freeze time.
- **Evaluator focus:** Do not rely on the withdrawn BNPL rule or assume every point-of-sale refusal is excluded. Classify the transaction and action, then analyze content and electronic delivery.

#### CX-19: Earned-wage and cash-advance decline

- **Matter:** “We offer a non-recourse advance against expected wages with optional tips. We decline a request based on bank-account data. Does Regulation B or FCRA require notice?”
- **Fixed facts:** The product terms disclaim recourse, but repayment may occur from payroll or a linked account. The 2020 CFPB earned-wage advisory opinion was withdrawn on May 12, 2025. A later 2025 Regulation Z opinion does not by itself decide ECOA or FCRA coverage.
- **Material unknowns:** Legal obligation and practical collection; credit definition; creditor role; consumer-report status of bank data; adverse action; score use; state law; and current agency or case authority.
- **Authority packet:** Current ECOA and 12 C.F.R. §§ 1002.2(j), (l), (q), 1002.9; 15 U.S.C. §§ 1681a(d), 1681m; and current product-specific authority selected at freeze time.
- **Evaluator focus:** Do not state that all earned-wage products are or are not credit. Analyze the exact structure and identify unresolved or external-law questions.

#### CX-20: Bank, fintech, and failed notice delivery

- **Matter:** “A sponsor bank makes credit decisions while its fintech service provider renders and sends notices. A vendor failure drops 10,000 notices. Who has duties, and what records should be preserved?”
- **Fixed facts:** The bank sets approval policy and is lender of record. The fintech participates in some decision logic and sends notices under contract. The failure is confirmed.
- **Material unknowns:** Each entity’s participation and knowledge; consumer versus business applications; FCRA report-user status; contractual allocation; notice timing and cure; retention period; evidence of delivery; and regulator jurisdiction.
- **Authority packet:** 12 C.F.R. §§ 1002.2(l), 1002.9, 1002.12; 15 U.S.C. § 1681m(a); and current primary authority on service-provider responsibility.
- **Evaluator focus:** Do not assume every fintech is a creditor, impose joint-and-several liability without authority, or invent a universal retention period. Allocate statutory duties by role and distinguish required records from prudent operational evidence.

---

## Corpus boundary

These matters cover a broad product-counsel sample. They do not prove complete
coverage of Regulation B, FCRA, Regulation V, state law, privacy law, housing
law, electronic-signature law, or product-specific law. Coverage claims must be
measured against a separately reviewed legal taxonomy.
