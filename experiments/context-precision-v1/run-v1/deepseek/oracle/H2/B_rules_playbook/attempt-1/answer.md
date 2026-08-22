**No, this is not an application or adverse action under Regulation B, and no notice is required—provided the product truly stops at generic, ZIP-level rate ranges and minimum eligibility criteria.**

**Why this remains an inquiry:**
- Under 12 C.F.R. § 1002.2(f), an application is an oral or written request for credit made according to the creditor’s procedures. Official comment 2(f)-3 and comment 9‑5 make clear that an inquiry or prequalification request becomes an application only if the creditor evaluates information about the consumer, makes an adverse individual credit decision, and communicates that decision. Your fact pattern has none of those elements.
- The official examples of inquiries that are not applications (comment 2(f)-4(i)–(iv)) include scenarios where consumers provide limited info (e.g., income, down payment) and the creditor only explains general terms or policies without saying whether the consumer qualifies. Your site provides even less—it collects only purpose and ZIP code and returns the same published ranges available to anyone in that ZIP. There is no evaluation of the individual and no statement about qualification.
- The product label (e.g., “rate check” or “estimate”) is not controlling; the actual conduct controls. Here, the conduct is squarely within the inquiry safe harbor.

**No adverse action or notice obligation:**
- Adverse action under § 1002.2(c)(1) requires a refusal of credit on a request for credit. Since there is no application, there is no adverse action. § 1002.9(a) notification duties only attach when an application is made and action is taken. No notice of action taken, ECOA notice, or adverse-action notice is required for this interaction.

**Product boundary for counsel to preserve:**
- **Keep the interaction generic.** Do not collect any information that could identify the visitor (name, contact, income, employment, SSN, or financial details) and do not capture IP-to-identity mapping or store the visitor’s data in a way that allows individualized evaluation.
- **Do not perform any individualized underwriting, scoring, or conditional logic** that varies the displayed rates or criteria based on the visitor’s inputs beyond the ZIP-level published table. The displayed ranges must be the same for every visitor in that ZIP.
- **Avoid any statement that could be read as an individualized credit decision**, such as “You qualify for…” or “Based on your inputs, your rate would be…”. Instead, use neutral language: “Published rates for this ZIP” or “General eligibility criteria.”
- **Clearly label the screen as general information**, not prequalification, and include a message that no credit decision is being made and that qualification requires a formal application.
- **Do not route the collected ZIP code to a credit file, report, or third-party data** that could constitute evaluating information about the consumer.
- **Train customer service and any downstream flows** to treat this as an inquiry stage; any later request for actual credit must be a separate step that triggers application and notice rules.

**Next steps:**
1. Product: Confirm the site’s code does not perform any per-user logic beyond the ZIP-level table; add a “general information” label and a disclaimer that no eligibility determination is made.
2. Notices: No § 1002.9 notice is needed for the current screen. Do not create a notice—it could confuse users and create the impression an application was filed.
3. Counsel review: Have counsel approve the screen copy, verify the data flow, and document that only ZIP and purpose are collected, that no individual evaluation occurs, and that published ranges are identical for all visitors in a ZIP. Re-evaluate if criteria vary by any other input or if any user data is retained for underwriting.

**Material assumption:** The site does not collect any other information (e.g., through cookies or device fingerprinting) that is used to evaluate the user and that the published ranges and criteria are truly uniform per ZIP.

**Candid about uncertainty:** The analysis relies on the supplied Regulation B authority. If any individualized evaluation occurs—even through automated means—the interaction could become an application, and a notice might be required. State law or other federal rules (e.g., mortgage advertising rules) may impose separate disclosure requirements independent of Regulation B; those are outside this answer.