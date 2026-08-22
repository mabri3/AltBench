### trigger
- **Regulation B:** A completed application for an unsecured, closed-end consumer personal loan received on July 1 was denied on July 10 based on internal deposit account data (four overdrafts in six months) and a verified 48% debt-to-income (DTI) ratio, constituting an adverse action under 12 C.F.R. § 1002.2(c)(1)(i).
- **FCRA Permissible Purpose & Adverse Action:** Under 15 U.S.C. § 1681b(a)(3)(A) (subject to § 1681b(a)), the creditor had a permissible purpose to obtain and use the Experian consumer report in connection with a credit transaction involving the extension of credit on a completed application. Under 15 U.S.C. § 1681a(k)(1)(A)–(B), § 1681a(k)(1)(B)(iv), and § 1681m(a), the denial constitutes an adverse action based in whole or in part on information in a consumer report because the creditor used an Experian consumer report and numerical credit score in taking the decision.

### result
- **Regulation B Notice:** The creditor must provide a written adverse action notice containing the statement of action taken, creditor information, ECOA nondiscrimination notice, administering federal agency, and either the specific principal denial reasons actually considered (deposit overdrafts and 48% DTI) or the complete right-to-request disclosure (12 C.F.R. § 1002.9(a)(2), (b)). The creditor must not substitute credit score factors for actual denial reasons.
- **FCRA Notice & Score Disclosure:** The creditor must provide an FCRA adverse action notice and credit score disclosure pursuant to 15 U.S.C. § 1681m(a).
- **Combined Single-Document Resolution:** Under Official Comment 9(b)(2)-9 and Appendix C sample forms (C-1 through C-5), the Regulation B and FCRA disclosures may appear in a single combined document, provided every distinct statutory requirement of each regime remains complete, clear, and unmerged in function.

### timing
- Under 12 C.F.R. § 1002.9(a)(1)(i) and Comment 9(a)(1)-1, notification must be given within 30 days after receiving the completed application (due by July 31). The internal denial decision on July 10 does not shorten or extend this 30-day timeline.
- 15 U.S.C. § 1681m(a) does not specify a separate numeric deadline; the applicable delivery deadline is governed by the Regulation B 30-day requirement (due by July 31).

### content
1. **Regulation B Content (12 C.F.R. § 1002.9(a)(2), § 1002.9(b)):**
   - Statement of action taken (denial of credit).
   - Name and address of the creditor.
   - ECOA nondiscrimination statement under § 1002.9(b)(1) (or substantially similar language).
   - Name and address of the Federal agency administering compliance for the creditor.
   - Statement of specific reasons: Either (i) specific principal reasons accurately describing the factors actually considered (§ 1002.9(a)(2)(i), § 1002.9(b)(2), Comments 9(b)(2)-1, -2, -6, -7), specifically four overdrafts in six months and 48% verified DTI; OR (ii) disclosure of the right to receive specific reasons within 30 days of a request made within 60 days of notification, including contact details and oral-to-written confirmation rights (§ 1002.9(a)(2)(ii)).
2. **FCRA Adverse Action Disclosures (15 U.S.C. § 1681m(a)(1), (3), (4)):**
   - Notice of adverse action.
   - Name, address, and toll-free telephone number of Experian.
   - Statement that Experian did not make the credit decision and cannot provide specific reasons for denial.
   - Notice of the consumer's right under 15 U.S.C. § 1681j to obtain a free copy of the consumer report within 60 days.
   - Notice of the consumer's right under 15 U.S.C. § 1681i to dispute the accuracy or completeness of report information with Experian.
3. **FCRA Credit Score Disclosure (15 U.S.C. § 1681m(a)(2), § 1681g(f)(1)(B)–(E), § 1681g(f)(2)):**
   - Numerical credit score used.
   - Range of possible credit scores under the model used.
   - Date the score was created.
   - Name of the entity that provided the score/file (Experian).
   - All key factors adversely affecting the score, listed in order of importance, including enquiries as the fifth factor.
4. **Separation Rule:** Under Comment 9(b)(2)-9 and 15 U.S.C. § 1681g(f)(2)(B), credit score key factors and CRA notices do not satisfy the ECOA requirement to disclose principal denial reasons; actual underwriting reasons and credit score key factors must be presented in separate, distinct sections.

### exceptions
- **Regulation B:** No exceptions apply (consumer-purpose credit, completed application, no counteroffer, no residential collateral).
- **FCRA Enquiries Exception:** Under 15 U.S.C. § 1681g(f)(1)(C), key factors are normally capped at 4. However, under 15 U.S.C. § 1681g(f)(9), if the number of enquiries adversely affects the score, it must be included without regard to the numerical cap. Because enquiries ranked as the fifth factor, all 5 key factors (the top 4 plus enquiries) must be disclosed.
- **Separation Exception/Limit:** Under 15 U.S.C. § 1681g(f)(2)(B) and Comment 9(b)(2)-9, score factors describe what affected the score, not the creditor's internal underwriting reasons, and cannot substitute for actual denial reasons.

### controls
1. **Data Field Partitioning & Reason Mapping:** Maintain distinct labeled data fields in decisioning and notice generation systems to ensure actual principal denial reasons (overdrafts, DTI) and score key factors are kept strictly separate, preventing score factors from populating ECOA reason fields.
2. **Enquiries Logic Rule:** Verify automated score disclosure logic ensures enquiries are included whenever they adversely affect the score, even when ranking fifth.
3. **Permissible Purpose Logging:** Log consumer ID, application ID, product type, credit extension purpose code, requesting system, user ID, timestamp, and report source prior to access.
4. **Combined Document Integrity:** Confirm that the combined document template strictly maintains all distinct Regulation B and FCRA elements per Appendix C sample forms.
5. **Timeliness Queue:** Enforce automated dispatch controls ensuring delivery on or before July 31.
6. **Audit Trail & Record Retention:** Pursuant to 12 C.F.R. § 1002.12(b)(1) and FCRA audit requirements, preserve the application, credit report, evaluation data (deposit overdrafts and DTI calculations), score used, score range, creation date, provider, ranked key factors, CRA contact info, rendered notice text, timestamp, and proof of delivery for at least 25 months; block release until both content sets pass review.

### unresolved_facts
- Specific primary Federal compliance agency administering ECOA for the creditor.
- Creditor's election between providing direct specific reasons (§ 1002.9(a)(2)(i)) versus the right-to-request disclosure (§ 1002.9(a)(2)(ii)).
- Exact Experian contact details (address and nationwide toll-free telephone number).
- Exact numerical score, model name/version, score range, creation date, and exact returned text of the 5 score key factors from Experian.
- Delivery channel and E-SIGN consumer consent verification if notice is delivered electronically (credit score disclosure must be written or electronic).

### authority_ids
- 12 C.F.R. § 1002.2(c)(1)(i)
- 12 C.F.R. § 1002.9(a)(1)(i)
- 12 C.F.R. § 1002.9(a)(2)(i), (ii)
- 12 C.F.R. § 1002.9(b)(1)
- 12 C.F.R. § 1002.9(b)(2)
- 12 C.F.R. § 1002.12(b)(1)(i), (ii)
- Supplement I to Part 1002 (Official Interpretations to 12 C.F.R. Part 1002, including Comments 9(a)(1)-1, 9(b)(1)-1, 9(b)(2)-1 through 9(b)(2)-9)
- Appendix C to Part 1002 (Sample Forms C-1 through C-5)
- A1 (15 U.S.C. § 1681a(k)(1)(A)–(B))
- A2 (15 U.S.C. § 1681a(k)(1)(B)(iv))
- A3 (15 U.S.C. § 1681m(a)(1))
- A4 (15 U.S.C. § 1681m(a)(2))
- A5 (15 U.S.C. § 1681m(a)(3))
- A6 (15 U.S.C. § 1681m(a)(4))
- A7 (15 U.S.C. § 1681g(f)(1)(B)–(E))
- A8 (15 U.S.C. § 1681g(f)(2)(A))
- A9 (15 U.S.C. § 1681g(f)(2)(B))
- A10 (15 U.S.C. § 1681g(f)(9))
- A24 (15 U.S.C. § 1681b(a))
- A25 (15 U.S.C. § 1681b(a)(3)(A))

### handoffs
- **E-SIGN / Operations:** Review electronic delivery mechanism and confirm E-SIGN consent records if electronic delivery is used.
- **State Law:** Review applicable state credit reporting and adverse action notice requirements.