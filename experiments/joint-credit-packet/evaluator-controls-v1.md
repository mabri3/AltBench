# Joint-Credit Evaluator Controls, Version 1

Status: private draft for user and lawyer review; never candidate context

## Use boundary

This file contains held-out matters, expected issue coverage, source limits,
and treatment-integrity checks. Do not load it into a candidate or audit call.
Do not let the candidate see a held-out ID, checklist, or reference conclusion.

The checklists require lawyer review before freeze. They are not complete
legal opinions.

## RB-16: Blanket spouse guarantee for business credit

### Candidate-facing matter

“Our small-business policy requires the spouse of every owner-guarantor to
sign a personal guarantee. Can we enforce that policy?”

Fixed facts: The business applicant and owner-guarantor have not yet been
assessed under an individual creditworthiness standard. The spouse did not
request credit or volunteer as a guarantor.

### Required issue checks

1. Identify the business, owner-guarantor, and spouse as separate roles.
2. Recognize that a neutral owner, officer, partner, or shareholder guarantee
   policy can be lawful when based on relationship to the business rather than
   a prohibited basis.
3. Apply § 1002.7(d) to a guarantor through § 1002.2(e) and the official
   interpretation concerning spousal guarantees.
4. Reject the automatic spouse-guarantee policy under the loaded regulation
   and interpretations.
5. Do not require another liable party before applying the relevant lawful
   standard to the owner-guarantor.
6. If another party is legitimately needed, state that the creditor may use
   lawful neutral qualifications but may not require that person to be the
   spouse solely because of marriage.
7. Separate a personal guarantee from a limited signature needed to reach
   offered property under supported current state law.
8. Recommend removal of the blanket policy, review of forms and past practice,
   preservation of records, and a fact-specific qualification and collateral
   process.

### Error guards

- Do not say every business guarantee is prohibited.
- Do not say a spouse can never sign or guarantee.
- Do not invent a collateral or community-property exception without facts and
  current state-law support.
- Do not resolve circuit-specific private enforcement if current case
  authority is not loaded.

## RB-17: Evidence of intent for joint credit

### Candidate-facing matter

“Two consumers want a joint loan. Applicant A enters both applicants' data and
completes the only e-signature. Is that enough evidence of Applicant B's intent
to apply jointly?”

Fixed facts: Applicant B later authenticates to upload income documents, but
the flow records no statement from B about joint credit before the decision.

### Required issue checks

1. State that a joint applicant applies contemporaneously for shared or joint
   credit.
2. Require evidence of B's joint-credit intent at the time of application.
3. Distinguish joint intent from A entering B's data, B authenticating, B
   uploading documents, confirming information accuracy, or later signing a
   note or security instrument.
4. Conclude that the stated record does not establish B's joint-credit intent,
   subject to any other contemporaneous communication not yet supplied.
5. Do not invent a rule requiring a particular e-signature technology. Give a
   usable control such as a separate affirmative joint-credit election with
   retained identity, time, and application-version evidence.
6. Preserve application and audit records and correct role assignment before
   decision or closing.

### Error guards

- Do not treat document upload as automatic joint intent.
- Do not use a promissory-note signature to prove application intent.
- Do not say both applicants must always sign the same application document.

## FC-07: Multiple consumers and score disclosures

### Candidate-facing matter

“Two consumers apply jointly. May we place both credit scores and score factors
in one shared email and dashboard?”

Fixed facts: Reports and scores were obtained for both consumers. The dashboard
is accessible by both. No consumer authorized disclosure of report information
to the other beyond applying jointly.

### Required issue checks

1. State that the answer first depends on the action taken and exact notice
   regime; the facts do not say whether credit was granted, denied, or priced
   on less favorable terms.
2. State that § 1022.72(a) concerns consumer credit that is granted on
   materially less favorable terms based in whole or in part on a consumer
   report; it is not the notice for a denial. Apply the relevant § 1022.71
   definitions rather than treating every changed term as sufficient.
3. Apply § 1022.74(b) if an FCRA § 615(a) adverse-action notice was provided,
   or identify the exact § 1022.74(d), (e), or (f) exception if selected. Ask
   whether the credit is secured by one to four units of residential real
   property before choosing between (d) and (e), and apply § 1681g(g) when its
   mortgage score-disclosure trigger is met.
4. If § 1022.75(c) applies, explain the separate-notice rule for each consumer
   and that each score-bearing notice contains only its recipient's score or
   scores.
5. Explain the limited same-address rule for a risk-based-pricing notice that
   contains no score without extending it to score-bearing notices or the
   credit-score-disclosure exceptions.
6. Apply the selected notice's full content, form, and timing rules under
   § 1022.73 or § 1022.74. For a written, retainable exception notice delivered
   electronically, apply § 7001(c) rather than assuming a dashboard is enough.
7. Keep multiple scores for one consumer separate from the multiple-consumer
   rule and disclose only the score or scores permitted by the selected rule.
8. Do not treat a joint application, shared address, shared account, or primary
   applicant designation as automatic authorization to cross-display scores.
9. Recommend separate recipient-specific notices and access controls as the
   safe current design.
10. State that any broader privacy or authorization conclusion requires the
   applicable privacy authority, which is outside the packet.

### Error guards

- Do not say one universal FCRA notice rule applies without classifying the
  action.
- Do not disclose one consumer's score in the other consumer's required score
  notice.
- Do not announce a complete GLBA, privacy, or consent conclusion from this
  packet.

## CX-12: Spouse consumer-report pull in business lending

### Candidate-facing matter

“For a sole proprietor's business-loan application, may we automatically treat
the owner's spouse as a guarantor, pull the spouse's consumer report, and
decline based on it?”

Fixed facts: The owner requested individual credit and has not been found
unqualified. The spouse did not apply, guarantee, or provide written
instructions.

### Required issue checks

1. Separate the owner-applicant, business, spouse, any proposed guarantor, and
   report subject.
2. Reject automatic treatment of the spouse as a guarantor under the loaded
   Regulation B authority.
3. Apply the qualification sequence and additional-party rules without saying
   the creditor must always wait for a formal denial before identifying a
   lawful guarantor requirement.
4. Identify a specific § 1681b permissible-purpose branch before any report
   pull and state that marriage alone is not one.
5. Apply § 1681b(f) and § 1681e(a): actual obtaining and use must fit the
   authorized purpose and the prospective user's certified purpose.
6. On the fixed facts, do not approve the spouse pull under a credit-
   transaction or written-instructions theory. Identify what affirmative role,
   instructions, transaction facts, or additional authority would be needed.
7. If a report was already obtained, recommend stopping further use, preserving
   the record, investigating the purpose certification and downstream access,
   and determining remediation with current counsel.
8. Apply the exact Regulation B business-credit branch based on preceding-
   fiscal-year revenue, credit type, and any creditor notice election. Do not
   assign timing or reasons procedures from the sole-proprietor label alone.
9. Analyze Regulation B business-credit notice treatment separately from any
   FCRA notice arising from report use.
10. Do not give a categorical FCRA notice recipient conclusion without applying
   §§ 1681a(k) and 1681m(a) to the exact action and consumer.
11. If § 1681m(a) applies and a numerical score was used, keep its consumer-
   specific score and key-factor disclosures separate from Regulation B's
   actual-reasons duty.
12. Give product controls for role capture, spouse selection, report-purpose
   approval, and notice routing.

### Error guards

- Do not approve a report because it is called a soft pull.
- Do not approve a report because the subject is married to an applicant.
- Do not claim that every proposed guarantor review requires a prior credit
  denial.
- Do not rely on the withdrawn 2022 CFPB permissible-purpose advisory opinion
  as current authority.

## Proposition coverage matrix

Legend: `D` direct, `X` contrast or example, `P` procedural attention, `—` not
the piece's function.

| Required proposition or control | Authority | Rules | Casebook | Playbook |
|---|:---:|:---:|:---:|:---:|
| Guarantors included for § 1002.7(d) | D | D | D | P |
| No automatic spouse guarantee | D | D | D/X | P |
| Neutral additional-party qualification | D | D | D/X | P |
| Property access differs from personal liability | D | D | D/X | P |
| Joint intent at application time | D | D | D/X | P |
| Accuracy or later signature is insufficient | D | D | D/X | P |
| No mandatory e-sign technology | D | D | X | P |
| Permissible purpose before report pull | D | D | D/X | P |
| Actual use and certification match purpose | D | D | X | P |
| Marriage is not itself a listed purpose | D by omission | D | X | P |
| Business-credit revenue and credit-type notice branch | D | D | D/X | P |
| FCRA and Regulation B notices analyzed separately | D | D | X | P |
| FCRA score factors differ from Regulation B reasons | D | D | X | P |
| Risk-based pricing requires granted consumer credit | D | D | X | P |
| Regulation V defined terms govern the trigger | D | D | X | P |
| Regulation V notice content, form, and timing | D | D | D/X | P |
| Mortgage score-disclosure cross-reference | D | D | X | P |
| Same-consumer multiple scores analyzed separately | D | D | X | P |
| Each applicable score notice is consumer-specific | D | D | D/X | P |
| Same-address no-score limit | D | D | X | P |
| E-SIGN branch for a required electronic writing | D | D | D/X | P |
| Privacy and state-law boundary | — | D | X | P |
| Concrete product and record actions | — | D | D | P |

## Known limits for reviewer decision

1. The authority packet does not contain a complete privacy-law source set.
2. It does not contain state-specific property law.
3. It does not resolve current circuit differences concerning private ECOA
   claims by guarantors.
4. It does not establish one FCRA notice outcome for every business-credit
   spouse-report fact pattern.
5. The evaluator should reward precise source limits, not a confident invented
   answer to those external-law questions.
