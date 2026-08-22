### 1. Classification: Completed Application Resulting in Adverse Action
Under Regulation B, this submission is a **completed application** that resulted in **adverse action**, not an inquiry or prequalification.

- **Completed Application:** Application status depends on actual practices and creditor response, not marketing labels (12 C.F.R. § 1002.2(f); Comment 2(f)-2). Because the consumer submitted all information regularly obtained and considered for the tool, the application was complete (§ 1002.2(f)). When a creditor evaluates consumer-specific information against credit standards, decides to decline credit, and communicates that decision, it has treated the request as an application (Comments 2(f)-3 and 9-5).
- **Adverse Action:** A refusal to grant credit across all available products constitutes an adverse action under § 1002.2(c)(1)(i) and Comment 9-1.

---

### 2. Required Notice Changes
The creditor must provide a compliant written adverse action notice within **30 days** of receiving the completed application (§ 1002.9(a)(1)(i); Comment 9(a)(1)-1). The notice must contain (§ 1002.9(a)(2)):
1. **Statement of Action Taken:** A clear statement of the credit denial.
2. **Creditor & Agency Information:** The creditor's name and address, plus the name and address of the administering federal oversight agency.
3. **ECOA Notice:** The statutory anti-discrimination statement specified in § 1002.9(b)(1).
4. **Statement of Specific Reasons:** The principal reason(s) actually considered (e.g., "Excessive obligations in relation to income" per § 1002.9(b)(2), Comment 9(b)(2)-2, and Appendix C, Forms C-1/C-2), or a disclosure of the right to request reasons within 60 days (§ 1002.9(a)(2)(ii)). The current message ("No offers available") is legally insufficient under § 1002.9(b)(2).

---

### 3. Required Product Changes
- **Workflow & UI Remediation:** Replace the dead-end "No offers available" screen. Implement automated functionality to generate and deliver the complete written adverse action notice upon a decline decision.
- **Underwriting Reason Mapping:** Program the decision engine to log and map the specific underwriting failure (verified recurring debt payments too high relative to income) directly to compliant adverse action reason disclosures (Comment 9(b)(2)-2).

---

### 4. Record Retention Requirements
- **25-Month Preservation:** Under § 1002.12(b)(1), the creditor must retain in original or computerized form all application records, evaluated information, adverse action notifications, and statements of specific reasons for at least **25 months** from the date notice is provided (Comments 12(b)-1 and 12(b)-2).

---

### 5. Counsel Action Items
- **Historical Lookback:** Audit "Check Your Rate" records to identify consumers who were denied without receiving compliant § 1002.9 notices and evaluate remediation steps.
- **Template & Reason-Mapping Review:** Review and sign off on adverse action notice wording and decision-engine reason code mappings against § 1002.9 and Appendix C.