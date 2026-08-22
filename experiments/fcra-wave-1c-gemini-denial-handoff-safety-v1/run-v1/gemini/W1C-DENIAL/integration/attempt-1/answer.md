### trigger
- **Regulation B**: Receipt of a completed application on July 1 for a U.S. consumer-purpose, unsecured, closed-end personal loan, and the creditor's subsequent decision on July 10 to deny the application based on four deposit-account overdrafts in six months and a verified debt-to-income (DTI) ratio of 48% (12 CFR § 1002.2(c)(1)(i)).
- **FCRA Permissible Purpose**: The creditor obtained and used the consumer report in connection with a credit transaction initiated by the consumer involving the extension of credit (15 U.S.C. § 1681b(a)(3)(A)).
- **FCRA Adverse Action**: The creditor took adverse action (credit denial) based in whole or in part on information in an Experian consumer report and used a numerical Experian credit score in making the decision (15 U.S.C. § 1681a(k)(1)(A)-(B), § 1681a(k)(1)(B)(iv), § 1681m(a)).

### result
- **Adverse Action Notice**: The creditor must provide a written adverse action notice under Regulation B (12 CFR § 1002.9(a)(2)) and an adverse action notice under the FCRA (15 U.S.C. § 1681m(a)).
- **Credit Score Disclosure**: Because a numerical credit score was used in taking the adverse action based in whole or in part on the consumer report, the creditor must provide the mandatory FCRA credit score disclosures (15 U.S.C. § 1681m(a)(2), § 1681g(f)(1)).
- **Document Integration**: Regulation B and FCRA disclosures may be integrated into a single document pursuant to Official Interpretation 12 CFR Part 1002, Supplement I, Comment 9(b)(2)-9 and Appendix C (Sample Forms C-1 through C-5), provided that all distinct statutory requirements remain complete and clearly presented.
- **Separation of Reasons and Factors**: The creditor's actual principal denial reasons (deposit overdrafts and DTI) and the consumer reporting agency (CRA) credit score key factors must remain strictly separate and clearly labeled (12 CFR § 1002.9(b)(2), Comment 9(b)(2)-7, Comment 9(b)(2)-9).

### timing
- **Statutory Deadline**: Under 12 CFR § 1002.9(a)(1)(i) and Official Interpretation Comment 9(a)(1)-1, written notification of adverse action must be provided within 30 days of receiving a completed application. Because the application was completed on July 1, the notice is due no later than **July 31**.
- **FCRA Timing**: 15 U.S.C. § 1681m(a) requires notice when adverse action is taken, which harmonizes with the 30-day Regulation B delivery timeline (July 31 deadline).

### content
Pursuant to 12 CFR § 1002.9(a)(2), § 1002.9(b), 15 U.S.C. § 1681m(a), and 15 U.S.C. § 1681g(f)(1), the integrated notice must contain:
1. **Statement of Action Taken**: A clear statement that the credit application was denied (12 CFR § 1002.9(a)(2)(i); 15 U.S.C. § 1681m(a)(1)).
2. **Creditor Identification**: The legal name and address of the creditor (12 CFR § 1002.9(a)(2)).
3. **ECOA Nondiscrimination Statement**: The prescribed notice substantially similar to the statutory text in 12 CFR § 1002.9(b)(1).
4. **Federal Enforcement Agency**: The name and address of the Federal administrative oversight agency applicable to the creditor (12 CFR § 1002.9(a)(2), § 1002.9(b)(1)).
5. **Principal Denial Reasons**: Either:
   - (a) A statement of specific principal reasons for denial accurately reflecting the factors actually considered and failed (specifically: four deposit-account overdrafts in six months and 48% verified debt-to-income ratio) (12 CFR § 1002.9(a)(2)(i), § 1002.9(b)(2); Comments 9(b)(2)-2, 9(b)(2)-7); or
   - (b) A disclosure of the applicant's right to request a statement of specific reasons within 60 days, including contact details (12 CFR § 1002.9(a)(2)(ii)).
6. **CRA Identification**: The name, address, and toll-free telephone number of the CRA furnishing the report (Experian) (15 U.S.C. § 1681m(a)(3)).
7. **CRA Role Disclaimer**: A statement that Experian did not make the decision to take the adverse action and cannot explain the specific reasons for denial (15 U.S.C. § 1681m(a)(3)).
8. **Report and Dispute Rights**: Notice of the consumer's right to obtain a free copy of the report from Experian within 60 days (15 U.S.C. § 1681j) and the right to dispute the accuracy or completeness of any report information (15 U.S.C. § 1681i) (15 U.S.C. § 1681m(a)(4)).
9. **Credit Score Disclosure Block** (15 U.S.C. § 1681m(a)(2), § 1681g(f)(1)(B)-(E), § 1681g(f)(2)):
   - The numerical credit score used in the decision.
   - The range of possible credit scores under the model used.
   - The score creation date.
   - The name of the entity that provided the score (Experian).
   - All key factors adversely affecting the score, listed in order of importance, including the top four key factors plus the number of enquiries as the fifth key factor (15 U.S.C. § 1681g(f)(9)).
10. **Segregation of Reasons and Factors**: Clear architectural separation and labeling between the creditor's internal underwriting denial reasons and the CRA score key factors (Comment 9(b)(2)-9).

### exceptions
- **FCRA Enquiries Score Factor Exception**: Under 15 U.S.C. § 1681g(f)(9), the general statutory cap of four key factors (15 U.S.C. § 1681g(f)(1)(C)) does not apply when enquiries adversely affect the score. Because enquiries are the fifth ranked key factor, they must be included in the score disclosure.
- **Regulation B Counteroffer Rules**: Inapplicable because no counteroffer was extended (12 CFR § 1002.2(c)(1)(i), § 1002.9(a)(1)(iv)).
- **Incomplete Application Rules**: Inapplicable because the application was completed on July 1 (12 CFR § 1002.9(a)(1)(ii), § 1002.9(c)).
- **Appraisal Disclosures**: Inapplicable because the transaction is unsecured credit with no residential real-property collateral.
- **No General Exemption**: No statutory exception relieves the creditor of adverse action notification duties when a consumer report contributed in whole or in part to the adverse action.

### controls
1. **Dual Reason-Field Integrity**: Enforce architectural separation in notice templates between the creditor's actual decision logic (deposit overdrafts and DTI) and the CRA credit score key factors to prevent conflation or default substitution (12 CFR § 1002.9(b)(2), Comments 9(b)(2)-7, 9(b)(2)-9).
2. **Score Factor Logic & Enquiry Inclusion**: Implement validation rules ensuring that when the number of enquiries is returned as a key factor ranking beyond the top four, it is retained and disclosed rather than truncated (15 U.S.C. § 1681g(f)(9)).
3. **Timing & Dispatch Verification**: Implement automated dispatch controls to ensure the combined adverse action notice is sent on or before the July 31 statutory deadline, accompanied by delivery timestamp logs (12 CFR § 1002.9(a)(1)(i)).
4. **Pre-Access Permissible Purpose Logging**: Validate and log permissible purpose (§ 1681b(a)(3)(A)) prior to requesting consumer reports.
5. **Audit Trail & Record Retention**: Preserve application records, evaluation data, credit score payloads, factor rankings, rendered notice text, and delivery logs for at least 25 months (12 CFR § 1002.12(b)).

### unresolved_facts
- Specific legal name and physical/mailing address of the creditor to be displayed on the notice.
- Specific name and address of the Federal agency administering ECOA compliance for this creditor.
- Whether the creditor elects to state the principal denial reasons directly on the notice (§ 1002.9(a)(2)(i)) or provide the right-to-request disclosure (§ 1002.9(a)(2)(ii)).
- Specific office address and toll-free telephone number for the Experian entity furnishing the report.
- The exact numerical credit score value, score model range, score creation date, and verbatim descriptions of the first four score key factors.

### authority_ids
- 12 CFR § 1002.2(c)(1)(i)
- 12 CFR § 1002.9(a)(1)(i)
- 12 CFR § 1002.9(a)(2)
- 12 CFR § 1002.9(a)(2)(i)
- 12 CFR § 1002.9(a)(2)(ii)
- 12 CFR § 1002.9(b)(1)
- 12 CFR § 1002.9(b)(2)
- 12 CFR Part 1002 (Supplement I - Official Interpretations): Comments 9(a)(1)-1, 9(b)(1)-1, 9(b)(2)-1, 9(b)(2)-2, 9(b)(2)-3, 9(b)(2)-4, 9(b)(2)-6, 9(b)(2)-7, 9(b)(2)-8, 9(b)(2)-9
- 12 CFR Part 1002, Appendix C (Sample Notification Forms C-1 through C-5)
- 12 CFR § 1002.12(b)
- 15 U.S.C. § 1681a(k)(1)(A)-(B) (Authority A1)
- 15 U.S.C. § 1681a(k)(1)(B)(iv) (Authority A2)
- 15 U.S.C. § 1681b(a) (Authority A24)
- 15 U.S.C. § 1681b(a)(3)(A) (Authority A25)
- 15 U.S.C. § 1681g(f)(1)(B)-(E) (Authority A7)
- 15 U.S.C. § 1681g(f)(2)(A) (Authority A8)
- 15 U.S.C. § 1681g(f)(2)(B) (Authority A9)
- 15 U.S.C. § 1681g(f)(9) (Authority A10)
- 15 U.S.C. § 1681i (Authority A6)
- 15 U.S.C. § 1681j (Authority A6)
- 15 U.S.C. § 1681m(a)(1) (Authority A3)
- 15 U.S.C. § 1681m(a)(2) (Authority A4)
- 15 U.S.C. § 1681m(a)(3) (Authority A5)
- 15 U.S.C. § 1681m(a)(4) (Authority A6)

### handoffs
- **Combined-Document Disclosure**: resolved (Official Interpretation 12 CFR Part 1002, Supplement I, Comment 9(b)(2)-9 and Appendix C Sample Forms C-1 through C-5 authorize integrating Regulation B and FCRA adverse action disclosures into a single document provided each disclosure requirement is fully and clearly satisfied).
- **FCRA Adverse Action & Score Disclosure Integration**: resolved (Substantive FCRA § 615(a) adverse action and credit score disclosure requirements, including mandatory inclusion of enquiries as the fifth score factor under 15 U.S.C. § 1681g(f)(9), are integrated into the content and control specifications).
- **Regulation B Delivery Timing & Principal Reasons**: resolved (The 30-day deadline from application completion—July 31—and the requirement to disclose actual underwriting reasons rather than score factors under 12 CFR § 1002.9 and Comment 9(b)(2)-7 are fully established).
- **Electronic Delivery / E-SIGN Compliance**: still_unresolved (Requires verification of consumer E-SIGN consent compliance if the creditor elects to deliver the combined adverse action notice electronically).
- **State Law Compliance**: out_of_scope (Evaluation of state-specific credit reporting and adverse action disclosure mandates exceeds the federal cross-regime source packet).