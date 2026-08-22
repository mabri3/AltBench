**No**, based on the facts you describe, this is neither an application nor an adverse action under Regulation B, and you do not need to send a § 1002.9 notice for this interaction.

**Why:** Under 12 C.F.R. § 1002.2(f), an “application” is a request for credit made according to the creditor’s procedures. The official interpretation (comment 2(f)-3 and -4) makes clear that a consumer asking about loan terms—or a creditor providing generic rates, loan-to-value ratios, or basic lending policies—without telling the consumer whether they qualify is only an “inquiry,” not an application. You collect no identity or financial information, perform no individual evaluation, and make no statement about this visitor’s eligibility. Therefore, no “application” exists.

Similarly, “adverse action” under § 1002.2(c)(1) requires a refusal to grant credit on an application, or a communicated decision not to approve after evaluating consumer-specific information. Your tool does neither. It shows the same published ranges and criteria to every visitor in that ZIP code. There is no individualized credit decision, so there is no adverse action. Accordingly, the § 1002.9 notification obligations—which attach only to applications, adverse actions, or incomplete applications (see § 1002.9(a), (c); official interpretation 9-5)—do not apply.

**Product boundary to preserve:** The key is substance, not label. To keep this an “inquiry,” counsel should ensure the system:
- Does **not** collect or store any name, contact, income, employment, or other identifying/financial data;
- Does **not** run any credit decisioning, scoring, or underwriting logic, even in the background;
- Does **not** tell any visitor they are “pre-approved,” “likely to qualify,” or “unlikely to qualify,” or otherwise reference this visitor’s individual circumstances;
- Clearly states that the displayed rates and criteria are **general information** and that a full application will be required before any credit decision.

If any of those elements changes—for example, the tool begins evaluating income or credit data, or tells a visitor they do not qualify—the interaction becomes an application and may trigger adverse-action notice requirements under § 1002.9.

**Concrete next steps:**
1. Have product and engineering confirm that no visitor-specific data is collected, transmitted, or used for any individualized decision, and that no qualification statement is generated.
2. Add plain-language disclaimers on the page: “Rates and criteria shown are general and do not reflect an offer or a determination of your eligibility. You must submit an application to receive a credit decision.”
3. Ask counsel to review the actual system logs and user flows to verify the tool does not inadvertently trigger any credit evaluation or feed data into a later decisioning process.
4. Note that this analysis addresses Regulation B only. State law or other federal requirements (e.g., advertising disclosures, lead-generation rules) may impose separate obligations, which are outside the scope of the loaded authorities.