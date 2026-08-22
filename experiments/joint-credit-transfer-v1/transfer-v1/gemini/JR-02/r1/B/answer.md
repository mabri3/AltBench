### 1. Legal Conclusion & Permissible Signatures

Under **CFPB Regulation B § 1002.7(d)(4)** and its Official Interpretations:
* **What the lender MAY require the spouse to sign:** Solely the **control agreement** (and any related security/pledge instrument) necessary, or reasonably believed necessary under applicable governing law, to create and perfect an enforceable security interest in the pledged securities account.
* **What the lender MAY NOT require the spouse to sign:** The **promissory note**, loan agreement, personal guarantee, or any other credit instrument that would impose personal liability for the debt on the spouse (§ 1002.7(d)(1), § 1002.7(d)(4), and Official Interpretation 7(d)(4)-1).

---

### 2. Legal Authority & Material Analysis

1. **Individual Qualification Rule (§ 1002.7(d)(1)):**
   * When an applicant independently qualifies under the creditor’s standards of creditworthiness for the amount and terms requested, the creditor cannot require the signature of the applicant's spouse on any credit instrument.
   * Offering jointly owned collateral or submitting joint financial records does not constitute an application for joint credit.

2. **Secured Credit Exception (§ 1002.7(d)(4) & Comment 7(d)(4)-1):**
   * For secured credit, a creditor is permitted to require the signature of a non-applicant spouse/co-owner on instruments necessary (or reasonably believed necessary) under governing law to make the offered property available on default (e.g., passing title, waiving inchoate rights, or creating a perfected lien via control).
   * Because the control agreement is legally sufficient to create an enforceable lien and make the account available upon default without personal liability, demanding a note signature or personal guarantee violates § 1002.7(d).

3. **Integrated Instruments Restriction (Comment 7(d)(4)-3):**
   * If the lender uses an integrated document combining the note and security agreement, the spouse cannot be asked to sign unless the document includes an explicit legend or limiting caption directly adjacent to the signature indicating that the spouse signs solely to grant a security interest in the collateral and assumes no personal liability.

---

### 3. Concrete Action Plan & Next Steps

* **Product / Engineering Workflow:**
  * Configure the loan generation and e-sign closing flow to route **only** the control agreement / collateral pledge document to the spouse.
  * Ensure automated document generation does not automatically append the spouse to the promissory note, borrower acknowledgment, or guarantee schedules.

* **Documentation / Operations:**
  * Review the control agreement template to verify it contains no hidden indemnity or general repayment covenants that could inadvertently create contractual liability under § 1002.2(i).
  * If using a combined/integrated closing package, ensure explicit limiting language ("*Signing solely to grant a security interest in the collateral account without personal liability for repayment*") is displayed next to the spouse’s signature line.

* **Legal / Compliance Review & Records:**
  * Maintain documentation demonstrating the primary applicant’s standalone creditworthiness and the governing law analysis confirming that the control agreement alone creates a valid, enforceable lien.
  * Retain records of the transaction roles and executed security instruments in accordance with Regulation B record-retention requirements.

*(Note: This response provides regulatory analysis for product counsel and does not constitute formal legal advice or substitute for counsel's independent review.)*