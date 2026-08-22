### Legal Classification (Regulation B / ECOA)

* **Inquiry, Not an Application:** Under 12 C.F.R. § 1002.2(f) and Official Interpretation 2(f)-4, providing general loan terms, published rate ranges, and basic lending criteria in response to consumer inputs constitutes an inquiry rather than an application, provided the creditor does not evaluate individual creditworthiness or make a credit decision. Entering only a desired loan purpose and ZIP code to view standard regional rate tables does not initiate an application.
* **No Adverse Action:** Under 12 C.F.R. § 1002.2(c)(1), adverse action requires a refusal to grant credit on an application or an unfavorable change/termination of an account. Because no application exists, no personal evaluation occurs, and no denial is communicated, no adverse action has occurred.

### Notice Obligations

* **No Notice Required:** Because the interaction is an inquiry with no adverse action taken, no notice of adverse action or notice of incompleteness is triggered under 12 C.F.R. § 1002.9. 
* **Trigger for Notice:** Under Official Interpretation 2(f)-3 and Comment 9-5, an inquiry converts into an application requiring § 1002.9 notices only if the creditor evaluates information about the consumer, decides to decline the request, and communicates that decline to the consumer.

### Product Boundaries to Preserve

To ensure this workflow remains an inquiry and does not inadvertently cross into an application or adverse action:
1. **No Individual Evaluation:** Do not collect applicant-identifying or financial data (e.g., SSN, income, debts) to run backend credit scoring or eligibility filtering.
2. **No Evaluative Messaging:** Do not state or imply whether the specific visitor qualifies (e.g., avoid messaging like "You are pre-approved" or "You do not qualify"). Under Comment 2(f)-3, how the creditor responds controls the legal classification.
3. **Generic Presentation:** Ensure rate ranges and criteria reflect general published offerings for that geographic market rather than personalized, risk-adjusted terms.
4. **Clear Disclaimers:** Display prominent informational disclaimers stating that published ranges are general estimates, not an offer of credit or a lending commitment.

### Concrete Next Steps

* **Product:** Confirm that the ZIP code and purpose fields only route to static regional rate tables and do not pass parameters to automated underwriting or screening algorithms.
* **Notices:** Verify that no adverse-action generation or tracking logic is wired to this informational rate-lookup flow.
* **Lawyer Review:** Audit the transition point where a user moves from browsing rate tables to formal credit intake (e.g., clicking "Apply Now") to ensure formal application procedures, required consents, and Regulation B 30-day notice timing rules attach at that boundary.