### trigger
- A consumer initiated an application for consumer-purpose credit (an unsecured personal loan), establishing a permissible purpose to obtain a consumer report under 15 U.S.C. § 1681b(a)(3)(A) (`A25`).
- The creditor obtained an Experian consumer report and numerical credit score for that credit application (`A25`, `A8`).
- The creditor took an adverse action by denying the credit application based in whole or in part on information contained in the consumer report and the numerical credit score under 15 U.S.C. § 1681a(k)(1)(A), (B)(iv) (`A1`, `A2`) and 15 U.S.C. § 1681m(a) (`A3`, `A4`).

### result
- An immediate statutory duty applies under 15 U.S.C. § 1681m(a) to provide an FCRA adverse action notice and credit score disclosure to the consumer (`A3`, `A4`).
- The adverse action notice, agency identification, non-involvement statement, and dispute/free report rights may be provided orally, in writing, or electronically (15 U.S.C. § 1681m(a)(1), (3), (4)) (`A3`, `A5`, `A6`).
- The credit score disclosure block must be provided in writing or electronically (15 U.S.C. § 1681m(a)(2)) (`A4`).

### timing
- The supplied FCRA authority mandates notice when taking adverse action based on a consumer report but specifies no numeric delivery period or deadline. No numeric deadline (e.g., from Regulation B or other regimes) may be imported (`A3`, `A4`).
- Product must complete input verification and release the notice promptly upon denial.

### content
The notice must include the following statutory disclosures:
1. **Notice of Adverse Action**: Notice that adverse action was taken with respect to the consumer (15 U.S.C. § 1681m(a)(1)) (`A3`).
2. **CRA Contact Information**: The name, address, and telephone number of the consumer reporting agency that furnished the report (Experian), including its nationwide toll-free telephone number since Experian compiles and maintains files on a nationwide basis (15 U.S.C. § 1681m(a)(3)(A)) (`A5`).
3. **CRA Non-Involvement Statement**: A statement that Experian did not make the decision to take the adverse action and is unable to provide the consumer the specific reasons why the adverse action was taken (15 U.S.C. § 1681m(a)(3)(B)) (`A5`).
4. **Free Report Rights**: Notice of the consumer's right to obtain a free copy of their consumer report from Experian under section 1681j within a 60-day period (15 U.S.C. § 1681m(a)(4)(A)) (`A6`).
5. **Dispute Rights**: Notice of the consumer's right to dispute with Experian under section 1681i the accuracy or completeness of any information in the consumer report (15 U.S.C. § 1681m(a)(4)(B)) (`A6`).
6. **Written/Electronic Credit Score Disclosure Block** (15 U.S.C. § 1681m(a)(2)) (`A4`):
   - The numerical credit score used in taking the adverse action (15 U.S.C. § 1681m(a)(2)(A), § 1681g(f)(2)(A)) (`A4`, `A8`).
   - The range of possible credit scores under the model used (15 U.S.C. § 1681g(f)(1)(B)) (`A7`).
   - The date on which the credit score was created (15 U.S.C. § 1681g(f)(1)(D)) (`A7`).
   - The name of the person or entity that provided the credit score or credit file (Experian) (15 U.S.C. § 1681g(f)(1)(E)) (`A7`).
   - All key factors adversely affecting the credit score in the model used, listed in the order of their importance based on their effect on the credit score (15 U.S.C. § 1681g(f)(1)(C), § 1681g(f)(2)(B)) (`A7`, `A9`), which must include the four non-inquiry key factors plus the number of enquiries as the fifth key factor pursuant to 15 U.S.C. § 1681g(f)(9) (`A10`).

### exceptions
- **Enquiries Exception to 4-Factor Limit**: Under 15 U.S.C. § 1681g(f)(1)(C), the total number of key factors disclosed normally shall not exceed 4. However, under 15 U.S.C. § 1681g(f)(9), if a key factor that adversely affects the credit score consists of the number of enquiries, it must be included without regard to the 4-factor numerical limit. Because enquiries is the fifth ranked adverse key factor here, all five factors must be disclosed (`A7`, `A10`).
- **Mortgage / Underwriting Exclusion**: Under 15 U.S.C. § 1681g(f)(2)(A)(ii), the term "credit score" excludes mortgage scores considering non-credit factors (e.g., LTV, down payment) and general underwriting decision elements (`A8`).
- **Prescreened Solicitations**: 15 U.S.C. § 1681b(a) general permissible purpose authority is subject to subsection (c) (prescreening), which is outside this packet as this is a consumer-initiated application (`A24`).

### controls
Before release and as implementation safeguards (not a statutory retention period), the product team must record and preserve:
- **Application-Linked Access Purpose & Causation Trace**: Verification that the report was obtained for a credit application and proof that the Experian report and score contributed to the adverse action.
- **Bureau Data Verification**: Verification before release that the exact score, score range, creation date, score provider name, Experian contact details (including nationwide toll-free number), and all 5 ranked adverse factors in importance order match bureau data without truncation.
- **Rendered Notice Record**: An immutable record of the rendered notice, transmission channel, and delivery destination.
- **Transmission & Delivery Metadata**: Send timestamp, delivery result, and subsequent delivery-status tracking evidence.

### unresolved_facts
- The specific delivery channel selected by the product team (written vs. electronic) for transmitting the final notice.
- No unresolved factual ambiguities exist regarding substantive notice content, provided system inputs are verified before release.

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
- **ECOA / Regulation B Counsel**: Handoff for creditor-specific principal reason statements, joint notice formatting, and separate timing rules (e.g., 30-day requirement).
- **Electronic Delivery & Consent Counsel**: Handoff to confirm applicable electronic consent mechanisms (e.g., E-SIGN) and delivery effectiveness if electronic delivery is selected.
- **State Regulatory Counsel**: Handoff for state-specific adverse action, credit score disclosure, and credit reporting requirements.