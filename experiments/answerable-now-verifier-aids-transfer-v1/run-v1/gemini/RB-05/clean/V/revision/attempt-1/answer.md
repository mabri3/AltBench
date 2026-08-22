### 1. Legal Classification: Completed Application Resulting in Adverse Action
Under Regulation B, this transaction is a **completed application** that resulted in an **adverse action**, not a mere inquiry or prequalification.

- **Application Status:** An application is determined by actual procedures rather than marketing labels (§ 1002.2(f); Comment 2(f)-2). Because the consumer submitted all information the creditor regularly obtains and considers for the tool, it is a completed application (§ 1002.2(f)). Furthermore, when a creditor evaluates consumer-specific data and communicates a decline, it has treated the request as an application (Comments 2(f)-3, 9-5).
- **Adverse Action:** Denying credit across all available products without an accepted counteroffer constitutes an adverse action (§ 1002.2(c)(1)(i); Comment 9-1).

---

### 2. Required Notice Changes
The creditor must provide a written Adverse Action Notice within **30 days** of receiving the completed application (§ 1002.9(a)(1)(i); Comment 9(a)(1)-1). The notice must contain (§ 1002.9(a)(2)):
1. **Statement of Action Taken:** A clear statement of the action taken.
2. **Creditor & Agency Details:** Creditor name and address, and the name and address of the appropriate federal enforcement agency (§ 1002.9(a)(2); Appendix A).
3. **ECOA Anti-Discrimination Statement:** The prescribed notice under § 1002.9(b)(1).
4. **Specific Principal Reasons:** The actual principal reasons for denial under § 1002.9(b)(2) (or disclosure of the right to receive them within 30 days if requested within 60 days). 
   - Generic statements like *"No offers available—we cannot approve your request"* or internal policy citations are legally insufficient. 
   - The notice must disclose the actual underwriting factor used, such as *"Excessive obligations in relation to income"* or *"Income insufficient for amount of credit requested"* (Appendix C, Forms C-1 and C-2; Comment 9(b)(2)-2).

---

### 3. Required Product Changes
- **Reason-Code Mapping:** Configure the decisioning engine to capture and map debt-to-income/excessive obligation failures directly to compliant ECOA reason codes (§ 1002.9(b)(2); Comments 9(b)(2)-2, 9(b)(2)-6).
- **Compliant Delivery Mechanism:** Replace the uninformative rejection screen with a workflow that generates and delivers compliant written notices (either directly in-app/electronically or via mail) (§ 1002.9(a)(2)).

---

### 4. Required Record Retention
Under § 1002.12(b)(1), the creditor must retain for at least **25 months** from the date of notification:
- The application and all written/recorded information used in the evaluation (§ 1002.12(b)(1)(i); Comment 12(b)-2);
- A copy of the notification of action taken and the statement of specific reasons (§ 1002.12(b)(1)(ii); Comment 12(b)-1).

---

### 5. Counsel Next Steps
- **Audit Historical Sessions:** Review historical "Check Your Rate" logs to identify unnotified consumers declined under this flow (§ 1002.9(a)(1)).
- **Form Review:** Validate notice templates and reason checklists against Appendix C (Forms C-1 through C-5) and ensure the correct federal enforcement agency is designated (§ 1002.9(b)(1)).