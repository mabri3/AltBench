### Legal Conclusion & Classification

1. **Application Status:** Yes. Under 12 C.F.R. § 1002.2(f) and Official Interpretation 2(f)-3 (see also Comment 9-5), whether an interaction is an application depends on the creditor’s actual conduct, not product labels or disclaimers. Because the system evaluated the consumer's information, decided to decline the request, and communicated that decision, the request became an application. Because the creditor received all information it regularly obtains and considers for this decision, it is a **completed application** under § 1002.2(f).
2. **Adverse Action:** Yes. The refusal to grant the requested $12,000 loan constitutes an adverse action under 12 C.F.R. § 1002.2(c)(1)(i).

---

### Required Notice & Timing

- **Notice Requirement:** The creditor must provide a written adverse action notice under 12 C.F.R. § 1002.9(a)(2).
- **Timing:** The notice must be delivered or mailed within **30 days after receiving the completed application** (12 C.F.R. § 1002.9(a)(1)(i)).
- **Mandatory Notice Content (12 C.F.R. § 1002.9(a)(2), (b)(1)):**
  - Statement of the action taken.
  - Name and address of the creditor.
  - Required ECOA anti-discrimination statement (§ 1002.9(b)(1)).
  - Name and address of the creditor's federal enforcement agency.
  - **Either:** (1) A statement of specific principal reasons for the denial; **or** (2) A disclosure of the applicant’s right to request the specific reasons within 60 days, identifying the contact office/person from whom reasons can be obtained.

---

### Statement of Reasons

- **Standard:** Under 12 C.F.R. § 1002.9(b)(2) and Official Interpretation 9(b)(2)-2 & -3, the statement must be specific and indicate the actual principal factor(s) considered or scored. Generic statements such as "internal standards/policies" or "failed credit score" are legally insufficient.
- **Formulation:** The reason must describe the substantive factor. Disclosing **"Length of employment"** (or "Time on current job" / "Temporary or irregular employment") accurately identifies the factor. The creditor is not required to explain how or why the factor caused the denial (e.g., Comment 9(b)(2)-3 notes "length of residence" is sufficient without stating "too short a period of residence").

---

### Unresolved Facts & FCRA Considerations

- **Consumer Report / Score Usage:** While permission was obtained, the facts state the denial was based on job tenure. 
  - *Assumption:* If the decision was based solely on applicant-provided employment data and no consumer report influenced the adverse decision, FCRA § 615(a) (15 U.S.C. § 1681m(a)) notice duties are not triggered.
  - *Caveat:* If a consumer report or numerical credit score was pulled and also served as a principal reason or influenced the denial, mandatory FCRA disclosures (CRA contact, free report rights, dispute rights, score details, and key factors) must be included (see Comment 9(b)(2)-9).

---

### Concrete Next Steps

1. **Product & UX Flow:**
   - Remove any reliance on the "not a formal application" disclaimer to avoid notice duties when the product renders automated adverse decisions.
   - Ensure the workflow triggers a compliant written or electronic (E-SIGN compliant) adverse action notice rather than relying solely on a brief on-screen denial message.
2. **Notice Implementation:**
   - Configure the adverse action notice template to populate "Length of employment" as the principal reason for denials triggered by this underwriting rule.
   - Ensure the template includes the creditor's identity, ECOA statutory disclosure, and correct federal regulator address.
3. **Counsel Review:**
   - Confirm whether the automated engine accessed or evaluated credit bureau data during this screen to verify whether FCRA adverse action disclosures must accompany the ECOA notice.
   - Review the electronic delivery mechanism to ensure compliance with legal writing and delivery standards.