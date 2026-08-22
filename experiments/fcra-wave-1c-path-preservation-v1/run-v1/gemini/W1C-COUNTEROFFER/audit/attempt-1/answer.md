### Audit Findings: Items to Remove and Verified Content to Restore

#### 1. New Facts, Speculative Assumptions, and Altered Legal Conclusions to Remove
* **Result (Regulation V Exception Application):** Remove the conclusion that providing an FCRA § 615(a) notice satisfies the 12 C.F.R. § 1022.74(b) adverse action exception and relieves the creditor of the risk-based pricing notice. The fixed facts specify no FCRA notice has been sent, and the verified record confirms a Regulation V notice is required.
* **Timing (Conditional FCRA Delivery):** Remove the statement: *"If the § 1022.74(b) exception is utilized via FCRA notice delivery, the FCRA notice must be delivered before consummation."*
* **Content (Fallback Characterization):** Remove the designation of the Regulation V notice as *"Fallback Regulation V Notice Content... Required only if FCRA § 615(a) notice is not provided."*
* **Exceptions (Regulation V § 1022.74(b)):** Remove *"Adverse action notice exception (12 C.F.R. § 1022.74(b)): Applies upon actual delivery of the FCRA section 615(a) adverse action notice."*
* **Controls (Exception Tracking & Omitted Reg V Gate):** Remove *"Documentation recording reliance on the 12 C.F.R. § 1022.74(b) adverse action exception to Regulation V pricing notice"* and remove the limitation of the consummation release gate solely to the FCRA notice.
* **Unresolved Facts (Added Scope):** Remove *"and verification of electronic delivery compliance"* from the delivery channel item.
* **Authority IDs (Modified Citation Strings):** Remove parenthetical statutory/regulatory annotations added to the raw authority IDs for Regulation V: remove `(12 C.F.R. § 1022.72(a))` from `A14`, `(12 C.F.R. § 1022.73(c)(1)(i))` from `A18`, and `(12 C.F.R. § 1022.74(b))` from `A20`.
* **Handoffs (Synthesized Cross-Regime Alignment):** Remove *"Resolved Cross-Regime Alignment"* and unverified legal conclusions regarding cross-regime preemption/exemption.

---

#### 2. Verified Fields and Content to Restore
* **Result (Regulation V):** Restore the verified result: *"A Regulation V risk-based pricing notice is required under 12 C.F.R. § 1022.72(a)."*
* **Timing (Regulation V):** Restore verified timing: *"Under 12 C.F.R. § 1022.73(c)(1)(i), for closed-end credit, the notice must be provided to the consumer before consummation of the transaction, but not earlier than the time the decision to approve/grant credit is communicated to the consumer. Because approval has been communicated and consummation is scheduled for tomorrow, delivery must occur before consummation."*
* **Content (Regulation V):** Restore the full mandatory Regulation V disclosure requirements under 12 C.F.R. § 1022.73(a)(1)(i)–(ix) as an affirmative requirement rather than a fallback.
* **Exceptions (Regulation V):** Restore the verified status of exceptions:
  * *Specific terms exception (12 C.F.R. § 1022.74(a)(1)):* Inapplicable because the consumer applied for a specific 14.99% APR and was not granted those terms.
  * *Adverse action notice exception (12 C.F.R. § 1022.74(b)):* Inapplicable because the creditor has not provided an FCRA section 615(a) adverse action notice.
  * *Credit score disclosure exception (12 C.F.R. § 1022.74(e)):* Inapplicable because the creditor does not use a credit-score-disclosure exception program under 12 C.F.R. § 1022.74(d), (e), or (f).
* **Controls (Regulation V Release Gate):** Restore the explicit Regulation V release gate: *"Place a release block on loan consummation and disbursement scheduled for tomorrow until successful pre-consummation delivery of the compliant risk-based pricing notice is verified."*
* **Authority IDs (Exact Match):** Restore the verified `authority_ids` format for Regulation V as standalone identifiers (`A11`, `A12`, `A13`, `A14`, `A15`, `A16`, `A17`, `A18`, `A19`, `A20`, `A21`, `A27`, `A28`, `A29`).
* **Handoffs:** Restore the distinct handoff items from the verified records:
  * *FCRA section 615(a) adverse action notice interaction and evaluation under 12 C.F.R. § 1022.74(b).*
  * *Regulation B counteroffer classification and notice timing review.*