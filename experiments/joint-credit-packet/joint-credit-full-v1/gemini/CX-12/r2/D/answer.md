**Conclusion & Core Decision**
**No.** Under federal lending laws, the product cannot automatically treat the owner's spouse as a guarantor, cannot pull the spouse's consumer report, and cannot decline the sole proprietor's loan application based on that report.

---

### Key Legal Issues & Analysis

1. **Impermissible Spousal Guarantee (ECOA / Regulation B, 12 CFR § 1002.7(d))**
   - **Rule (§ 1002.7(d)(1)):** A creditor may not require the signature of an applicant's spouse (or any other person) on any credit instrument if the applicant qualifies individually under the creditor’s creditworthiness standards. Submission of joint assets or marital status cannot be deemed an application for joint credit.
   - **Additional Parties (§ 1002.7(d)(5)):** Even if the creditor determines that an applicant does not qualify individually and that an additional party (e.g., guarantor or cosigner) is required, the creditor **may not require that the spouse be the additional party**. The applicant must be permitted to designate a qualified guarantor of their choice.

2. **Lack of Permissible Purpose for Credit Pull (FCRA, 15 U.S.C. § 1681b)**
   - **Rule (§ 1681b(a)(3)(A), § 1681b(f)):** A user may obtain a consumer report only for an authorized statutory purpose, such as a credit transaction involving the extension of credit to that specific consumer, or pursuant to the consumer's written instructions under § 1681b(a)(2).
   - **Application to Facts:** The spouse has not applied for credit, has not agreed to guarantee the debt, and has not provided written instructions. Pulling the spouse’s consumer report lacks a permissible statutory purpose under § 1681b and violates § 1681b(f).

3. **Unlawful Adverse Action & Notice Obligations (Reg B § 1002.9 & FCRA 15 U.S.C. § 1681m)**
   - **Evaluation:** Declining the sole proprietor’s individual application based on the unauthorized pull of a non-applicant spouse’s report constitutes an unlawful adverse action.
   - **Notice Framework (12 CFR § 1002.9(a)(3)):** 
     - If the sole proprietorship had **gross revenues of $1M or less** in the preceding fiscal year (or is a startup), the creditor must notify the applicant of action taken within 30 days of receiving a completed application (§ 1002.9(a)(1)(i)), provide the statement of specific reasons or right to request reasons (§ 1002.9(a)(2)(ii)), and include the ECOA notice (§ 1002.9(b)(1)).
     - If gross revenues **exceeded $1M**, notice must be given within a reasonable time (§ 1002.9(a)(3)(ii)(A)), with written reasons provided upon written request made within 60 days.
   - **FCRA Adverse Action Notice (15 U.S.C. § 1681m(a)):** Applies when adverse action is taken against a consumer based in whole or in part on information in a consumer report, requiring score disclosures (§ 1681m(a)(2)) and CRA identification and dispute rights (§ 1681m(a)(3)–(4)).

---

### Concrete Next Steps

1. **Immediate Product & Workflow Changes:**
   - **Disable Automatic Guarantor Assignment:** Remove automated rules that attach a spouse as a guarantor based solely on marital status or ownership information.
   - **Block Non-Applicant Credit Inquiries:** Ensure the loan origination system only pulls credit reports for individuals who have explicitly applied for credit, executed a guarantee, or provided valid written consent/instructions.
   - **Individual Underwriting Gate:** Evaluate the sole proprietor's individual creditworthiness first. Only if they fail individual credit standards should the system prompt for an additional guarantor (without requiring a spouse) or appropriate collateral instruments (§ 1002.7(d)(2), (4), (5)).

2. **Adverse Action Notice Configuration:**
   - Align business adverse action templates with the business revenue tier ($1M threshold under 12 CFR § 1002.9(a)(3)).
   - Ensure specific principal reasons (§ 1002.9(b)(2)) accurately reflect factors scored or reviewed for the actual applicant.

3. **Compliance & Legal Review:**
   - Conduct a portfolio audit to identify any loan files where spousal reports were improperly pulled or spousal guarantees were mandated.
   - Preserve all transaction and application records in accordance with record retention policies while counsel assesses potential ECOA and FCRA remediation steps.

*(Note: This response provides legal analysis for internal product and compliance guidance and does not constitute formal legal advice to an end user.)*