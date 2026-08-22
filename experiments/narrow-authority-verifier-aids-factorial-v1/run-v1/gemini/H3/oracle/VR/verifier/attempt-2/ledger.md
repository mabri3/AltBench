# Source-Grounded Claim Check Ledger

### 1. Counteroffer and Initial Timing
* **claim:** Offering $17,500 in response to a completed application for $28,000 is a counteroffer, and notifying the applicant within 30 days satisfies initial notification timing requirements.
* **source:** 12 CFR § 1002.2(c)(1)(i) ("...unless the creditor makes a counteroffer (to grant credit in a different amount or on other terms)...") and 12 CFR § 1002.9(a)(1)(i) ("30 days after receiving a completed application concerning the creditor's approval of, counteroffer to, or adverse action on the application;").
* **status:** `supported`
* **correction:** Maintain in the final answer; explicitly cite § 1002.2(c)(1)(i) and § 1002.9(a)(1)(i).

---

### 2. Express Acceptance or Use Without a Required Labeled Click
* **claim:** Regulation B does not require clicking a specific UI button labeled "Accept"; acceptance occurs when the applicant expressly accepts or uses the credit offered.
* **source:** 12 CFR § 1002.2(c)(1)(i) ("...unless the creditor makes a counteroffer (to grant credit in a different amount or on other terms) and the applicant uses or expressly accepts the credit offered;").
* **status:** `supported`
* **correction:** Maintain in final answer; explain that statutory/regulatory standards turn on substantive express acceptance or actual use rather than product-specific UI button clicks.

---

### 3. Direct Application of Fixed Signing and Draw Facts
* **claim:** Electronically signing loan documents constitutes express acceptance, and drawing $500 from the account constitutes actual use of the credit, preventing the refusal of the original $28,000 request from becoming an adverse action.
* **source:** 12 CFR § 1002.2(c)(1)(i) ("The term means: (i) A refusal to grant credit in substantially the amount or on substantially the terms requested in an application unless the creditor makes a counteroffer... and the applicant uses or expressly accepts the credit offered;").
* **status:** `supported`
* **correction:** Maintain in final answer; state clearly that because the borrower both expressly accepted (e-signature) and used (drawn funds) the counteroffer, no adverse action occurred under § 1002.2(c)(1)(i), and no adverse action notice is required.

---

### 4. Later-Notice, 90-Day Branches, Internal Labels, and Combined Notices
* **claim:** A later adverse action notice on an unaccepted counteroffer is governed by the 90-day rule (§ 1002.9(a)(1)(iv)) or excused via a combined counteroffer/AAN notice (Comment 9(a)(1)-6); internal system labels such as "declined" do not override substantive regulatory definitions.
* **source:** 12 CFR § 1002.9(a)(1)(iv) ("90 days after notifying the applicant of a counteroffer if the applicant does not expressly accept or use the credit offered."); Official interpretation of Paragraph 9(a)(1), Comment 6 ("Counteroffer combined with adverse action notice. A creditor that gives the applicant a combined counteroffer and adverse action notice... need not send a second adverse action notice if the applicant does not accept the counteroffer."); and Official interpretation of § 1002.9, Comment 1 ("The regulation does not require that a creditor use the term adverse action in communicating...").
* **status:** `supported`
* **correction:** Maintain in final answer; clarify that the 90-day notice requirement under § 1002.9(a)(1)(iv) is triggered only when an applicant does not expressly accept or use the credit. Distinguish the internal operational "declined" flag from legal adverse action and recommend LOS alignment to suppress improper notice generation.