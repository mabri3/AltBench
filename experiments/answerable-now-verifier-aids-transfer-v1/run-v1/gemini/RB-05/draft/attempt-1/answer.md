### 1. Legal Classification: Completed Application (Adverse Action)
Under Regulation B, this transaction is a **completed application**, not an inquiry or benign prequalification. 

Although marketed under the “Check Your Rate” label, the consumer submitted all information regularly obtained and considered by the creditor, and the creditor evaluated consumer-specific data to issue a definitive refusal to grant credit (“cannot approve your request”). Under Regulation B rules governing prequalification and evaluation procedures, whenever a creditor evaluates consumer information against credit criteria and renders a final denial, the request constitutes an application that has resulted in an **adverse action**.

---

### 2. Required Notice Changes
The creditor must issue a compliant **Adverse Action Notice (AAN)** within **30 days** of receiving the completed application:
- **Statement of Action Taken & Principal Reasons:** Provide the specific, principal reasons for denial (e.g., “Debt-to-income ratio exceeds threshold” or “Excessive recurring debt relative to verified income”). Generic statements like “No offers available” do not satisfy statutory requirements.
- **ECOA Statement:** Include the required Equal Credit Opportunity Act notice prohibiting discrimination.
- **Creditor & Agency Information:** Include the creditor’s identity and address, alongside the contact details for the appropriate federal regulatory oversight agency.
- **Written/Electronic Form:** The notice must be in writing. If delivered electronically via the web app or email, it must comply with applicable electronic disclosure requirements (e.g., valid E-SIGN consent).

---

### 3. Required Product Changes
- **Underwriting & Reason-Code Mapping:** Build automated decision-engine logging that maps the specific underwriting failure (debt-to-income threshold breach) directly to standardized ECOA adverse action reason codes.
- **UI / Workflow Remediation:** Replace the current dead-end message with a compliant digital adverse action display or trigger an automated written/emailed notice delivery workflow.
- **Consent Gate:** Ensure electronic consent is obtained prior to intake if disclosures are served digitally within the tool.

---

### 4. Required Record Retention
- **25-Month Retention Rule:** Retain the text/data of the request, all evaluated consumer information, decision criteria, and copies of the generated adverse action notice for at least **25 months** from the date notice is given.

---

### 5. Counsel Action Items
- **Lookback & Remediation:** Audit historical “Check Your Rate” logs to identify consumers who were turned down without receiving formal adverse action notices.
- **Adverse Action Template Review:** Review and approve all front-end and email AAN templates and reason-code taxonomies.
- **E-SIGN Process Review:** Verify that electronic disclosure capture mechanisms legally support digital delivery of adverse action notices.