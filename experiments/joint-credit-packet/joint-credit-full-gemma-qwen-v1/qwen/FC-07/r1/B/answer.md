**Direct Answer:** No. You may not place both consumers' credit scores and score factors in one shared email or dashboard, even for a joint application.

**Material Legal & Product Issues**
1. **Separate, Recipient-Specific Notice Requirement:** 12 C.F.R. § 1022.75(c) requires that in a transaction with two or more consumers, you must provide a separate notice to each consumer. Each notice containing a credit score must include only that specific consumer's score(s), regardless of shared addresses or accounts. (See matched rules #8, #11).
2. **No Inherent Authorization for Cross-Disclosure:** A joint application does not automatically authorize disclosing one consumer's consumer-report information or score to the other. Your fixed facts confirm there is no such authorization. (See matched rule #12; Casebook Example 8).
3. **E-SIGN Electronic Delivery Hurdles:** Providing these disclosures via email or a standard shared dashboard typically fails to meet the Electronic Signatures in Global and National Commerce Act (15 U.S.C. § 7001(c)) requirements. Before sending electronic records, you must obtain affirmative consent, state hardware/software access requirements, and verify the consumer can access/retain the records. A plain email or a dashboard that lets one applicant view another's data does not satisfy this.
4. **Regulation B's One-Notice Rule Does Not Apply Here:** ECOA § 1002.9(f) allows notifying only the primary applicant for an adverse-action notice, but it does not govern FCRA or Regulation V score disclosures, nor does it create a right to cross-disclose report data. (See Casebook Example 8).

**Concrete Next Steps**
- **Product/Engineering:** Immediately halt any shared-view implementation. Architect two distinct, recipient-locked digital channels (e.g., separate secure links or individual portal logins) so each consumer can only access their own score and factors. Ensure each channel's sign-up flow satisfies 15 U.S.C. § 7001(c) pre-disclosure consent and access verification.
- **Notices/Comms:** Generate two separate notice packets. Do not merge them into a single communication or joint dashboard view. If using email, send two distinct, secure, and recipient-specific messages.
- **Lawyer Review:** 
  1. Audit the joint application agreement for explicit, separate cross-authorization language regarding score/report sharing. If absent, advise a product hold or contract amendment before cross-viewing is enabled.
  2. Evaluate applicable state privacy and data-security statutes to confirm whether additional consent or security controls are needed for in-app/digital display.
  3. Verify E-SIGN compliance architecture for the new delivery channels.

**Clarification Needed**
Does the signed joint application or onboarding flow contain an explicit, separate authorization where each consumer affirmatively consents to having their specific credit score and score factors viewable by the other applicant via email or the dashboard? (This would resolve the authorization/privacy gap, though the product still must technically separate the notices per § 1022.75(c) and satisfy E-SIGN delivery rules.)