### trigger
- A consumer initiated an application for consumer-purpose credit (an unsecured personal loan), establishing a permissible purpose under 15 U.S.C. § 1681b(a)(3)(A) (`A25`).
- The creditor obtained an Experian consumer report and numerical credit score for that credit application (`A25`, `A8`).
- The creditor took an adverse action by denying the credit application based in whole or in part on information in the Experian consumer report and numerical credit score under 15 U.S.C. § 1681a(k)(1)(A), (B)(iv) (`A1`, `A2`) and 15 U.S.C. § 1681m(a) (`A3`, `A4`).

### result
- An immediate statutory duty applies under 15 U.S.C. § 1681m(a) to provide an FCRA adverse action notice and credit score disclosure to the consumer (`A3`, `A4`).
- The general adverse action disclosures may be provided orally, in writing, or electronically (`A3`, `A5`, `A6`), while the numerical credit score disclosures must be provided in writing or electronically (`A4`).

### timing
- The supplied FCRA authority mandates notice when taking adverse action based on a consumer report but contains no numeric day count or deadline. No external timeline (such as Regulation B's 30-day rule) should be imported into the FCRA analysis.
- The product workflow must complete data verification and issue the notice promptly upon denial.

### content
The notice must contain the following statutory elements:
1. **Adverse Action Notice**: Notice of the adverse action taken against the consumer (15 U.S.C. § 1681m(a)(1)) (`A3`).
2. **CRA Identification & Contact Information**: Name, address, and telephone number of the consumer reporting agency (Experian), including its nationwide toll-free telephone number since Experian compiles and maintains files on a nationwide basis (15 U.S.C. § 1681m(a)(3)(A)) (`A5`).
3. **CRA Non-Involvement Statement**: A statement that Experian did not make the decision to take the adverse action and is unable to provide the consumer the specific reasons why the adverse action was taken (15 U.S.C. § 1681m(a)(3)(B)) (`A5`).
4. **Free Report Rights**: Notice of the consumer's right to obtain a free copy of their consumer report from Experian under section 1681j within 60 days of receiving notice (15 U.S.C. § 1681m(a)(4)(A)) (`A6`).
5. **Dispute Rights**: Notice of the consumer's right to dispute with Experian the accuracy or completeness of any information in the report under section 1681i (15 U.S.C. § 1681m(a)(4)(B)) (`A6`).
6. **Written/Electronic Credit Score Disclosure Block** (15 U.S.C. § 1681m(a)(2)) (`A4`):
   - The numerical credit score used in taking the adverse action (15 U.S.C. § 1681m(a)(2)(A), § 1681g(f)(2)(A)) (`A4`, `A8`).
   - The range of possible credit scores under the model used (15 U.S.C. § 1681g(f)(1)(B)) (`A7`).
   - The date on which the credit score was created (15 U.S.C. § 1681g(f)(1)(D)) (`A7`).
   - The name of the entity that provided the score (Experian) (15 U.S.C. § 1681g(f)(1)(E)) (`A7`).
   - All key factors adversely affecting the credit score listed in order of importance (15 U.S.C. § 1681g(f)(1)(C), § 1681g(f)(2)(B)) (`A7`, `A9`), which must include all four non-inquiry key factors plus the number of enquiries as the fifth key factor pursuant to 15 U.S.C. § 1681g(f)(9) (`A10`).

### exceptions
- **Inquiry Factor Exception to the 4-Factor Limit**: Under 15 U.S.C. § 1681g(f)(1)(C), the standard key factor disclosure is capped at four factors. However, under 15 U.S.C. § 1681g(f)(9), if the number of enquiries is a key factor adversely affecting the score, it must be disclosed without regard to the 4-factor numerical limit. Because enquiries ranked as the fifth factor here, all five factors (four non-inquiry factors plus enquiries) must be disclosed (`A7`, `A10`).
- **Mortgage / Underwriting Elements Exclusion**: Under 15 U.S.C. § 1681g(f)(2)(A)(ii), credit scores exclude mortgage scores with non-credit factors (e.g., LTV, down payment) and general underwriting decision elements (`A8`).
- **Prescreened Solicitations**: 15 U.S.C. § 1681b(a) general permissible purpose authority is subject to subsection (c), which is excluded from the packet as this is a consumer-initiated application (`A24`).

### controls
Before release and as implementation safeguards, the product team must preserve:
- **Access Purpose & Causation Trace**: Record of the consumer-initiated credit application permissible purpose and audit proof that the Experian report and score contributed to the denial.
- **Input Data Verification**: Verification that the retrieved Experian contact info (address, local and toll-free numbers), score value, range, score date, score provider name, and all 5 ranked adverse factors match bureau payloads without truncation.
- **Rendered Notice Record**: An immutable copy of the exact notice rendered and delivered.
- **Transmission & Delivery Metadata**: Send timestamp, delivery channel, consumer destination address/endpoint, delivery confirmation, and status tracking (these serve as technical controls, not a statutory retention rule).

### unresolved_facts
- The specific delivery channel chosen (written vs. electronic) for final notice transmission.
- No unresolved factual ambiguities exist regarding the substantive contents, as the system contains all verified bureau fields.

### authority_ids
- `A1` (15 U.S.C. § 1681a(k)(1)(A)-(B))
- `A2` (15 U.S.C. § 1681a(k)(1)(B)(iv))
- `A3` (15 U.S.C. § 1681m(a)(1))
- `A4` (15 U.S.C. § 1681m(a)(2))
- `A5` (15 U.S.C. § 1681m(a)(3))
- `A6` (15 U.S.C. § 1681m(a)(4))
- `A7` (15 U.S.C. § 1681g(f)(1)(B)-(E))
- `A8` (15 U.S.C. § 1681g(f)(2)(A))
- `A9` (15 U.S.C. § 1681g(f)(2)(B))
- `A10` (15 U.S.C. § 1681g(f)(9))
- `A24` (15 U.S.C. § 1681b(a))
- `A25` (15 U.S.C. § 1681b(a)(3)(A))

### handoffs
- **Equal Credit Opportunity Act (ECOA) / Regulation B**: Handoff to counsel for creditor-specific principal reason disclosures, joint notice formatting, and separate timing rules (e.g., 30-day requirement).
- **Electronic Signatures / Consent (e.g., E-SIGN)**: Handoff to compliance/counsel if electronic disclosure delivery is selected to confirm consent and delivery effectiveness mechanisms.
- **State Credit Reporting & Lending Regimes**: Handoff to state regulatory counsel for any state-specific adverse action, score disclosure, or credit bureau notice mandates.