**Direct Answer:** No. You may not place both consumers’ credit scores and score factors in one shared email or dashboard under the current facts.

**Material Legal & Product Issues**
1. **Recipient-Specific Disclosure Rule:** 12 C.F.R. § 1022.75(c)(1) and (2) mandate that in a joint-credit transaction, you must provide a separate notice to each consumer. Any notice containing a credit score must include only that consumer’s score(s), regardless of shared addresses or joint accounts.
2. **No Inherent Cross-Authorization:** Applying jointly does not authorize disclosing one consumer’s consumer-report information or score to the other. Because no consumer authorized such cross-disclosure, sharing scores violates the recipient-specific rule and implicated privacy principles. (See matched rules #12; casebook Example 8.)
3. **E-SIGN Delivery Requirements:** Delivering retainable score notices via plain email or an unsecured shared dashboard likely fails 15 U.S.C. § 7001(c) consumer-disclosure rules. An electronic delivery method requires affirmative consent, clear disclosure of hardware/software access requirements, verification that the consumer can access and retain the record, and withdrawal procedures.
4. **Regulation B vs. FCRA/Regulation V Recipients:** ECOA § 1002.9(f) permits notifying only one applicant for an adverse-action notice, but it does not resolve or merge FCRA/Regulation V recipient, content, or timing rules.

**Concrete Next Steps**
- **Product/Engineering (Safe Interim Action):** Immediately halt any shared-view implementation. Architect two distinct, recipient-locked digital channels (e.g., separate secure portal links) so each consumer can only access their own score and factors. Embed a 15 U.S.C. § 7001(c)-compliant consent and access-verification flow before enabling electronic delivery.
- **Notices/Comms:** Generate and deliver two separate score notices per the applicable § 1022.72 trigger and § 1022.75(c) multiple-consumer rule. Preserve audit trails showing consent, delivery timestamp, and recipient authentication.
- **Lawyer Review:** 
  1. Audit the joint application and onboarding flow for explicit, separate cross-authorization language authorizing score/report sharing. 
  2. Identify and procure the missing state privacy and data-security authority; until then, default to the recipient-locked product change.
  3. Review the E-SIGN consent capture, hardware/software disclosure, and data-retention architecture for compliance.

**Clarification Needed**
Does the signed joint application or onboarding flow contain an explicit, separate authorization where each consumer affirmatively consents to having their specific credit score and score factors viewable by the other applicant? (This would resolve the authorization gap, though the product must still technologically separate the notices per § 1022.75(c) and satisfy § 7001(c) delivery rules.)