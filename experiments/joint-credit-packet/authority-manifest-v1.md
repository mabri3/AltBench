# Joint-Credit Authority Manifest, Version 1

Status: draft for review; official pages checked `2026-08-16`; fetched bytes
and hashes intentionally pending user approval

## Candidate use

At experiment freeze time, fetch the current official source and make an exact
primary-authority snapshot of every required provision named below. Include
the complete named subsection and every named official interpretation; do not
paraphrase or trim a proviso, exception, definition, content item, timing rule,
or example inside that required material. Preserve the final URL, retrieval
time, source bytes, candidate-facing snapshot, and SHA-256 hashes. The
candidate receives the frozen primary text, not this citation list alone.

For eCFR sources A9 through A13, the human-readable current pages presently
redirect command-line retrieval away from the section text. Use the official
eCFR Versioner API pattern stated for each source. Resolve the latest published
Title 12 issue date at freeze time, save the raw XML, create a readable
lossless text snapshot, and hash both. Do not substitute FederalRegister.gov.

Do not silently replace an unavailable source. A source failure makes the
affected cell invalid before candidate calls.

## Regulation B

### A1. Definitions

- Official source: CFPB Regulation B, § 1002.2
- URL: <https://www.consumerfinance.gov/rules-policy/regulations/1002/2/>
- Required provisions: § 1002.2(c), (e), (f), and (g), including the special
  inclusion of guarantors and similar parties for § 1002.7(d), plus the
  official interpretations of those paragraphs.
- Purpose: identify the applicant, guarantor, and other legally relevant role.

### A2. Signatures, joint intent, collateral, and guarantors

- Official source: CFPB Regulation B, § 1002.7
- URL: <https://www.consumerfinance.gov/rules-policy/regulations/1002/7/>
- Required provisions: § 1002.7(d)(1) through (6) and all official
  interpretations of § 1002.7(d), including qualified applicants, joint
  applicants, evidence of joint application, jointly owned property,
  community-property states, secured credit, additional parties, and business
  guarantees.
- Purpose: supply the controlling spouse-signature and joint-intent rules.

### A3. Business-credit and multiple-applicant notices

- Official source: CFPB Regulation B, § 1002.9
- URL: <https://www.consumerfinance.gov/rules-policy/regulations/1002/9/>
- Required provisions: § 1002.9(a)(1) through (3), § 1002.9(b)(1) and (2),
  § 1002.9(f), and their official interpretations.
- Purpose: branch notice treatment by business-credit category and explain the
  one-notice rule for multiple applicants.

## FCRA

### A4. Definitions, including adverse action

- Official source: Office of the Law Revision Counsel, 15 U.S.C. § 1681a
- URL: <https://uscode.house.gov/quicksearch/get.plx?section=1681a&title=15>
- Required provisions: § 1681a(c), (d), (f), (k), and (r).
- Purpose: determine whether the later action falls within FCRA's definition.

### A5. Permissible purposes

- Official source: Office of the Law Revision Counsel, 15 U.S.C. § 1681b
- URL: <https://uscode.house.gov/quicksearch/get.plx?section=1681b&title=15>
- Required provisions: § 1681b(a)(2), (a)(3)(A), (a)(3)(F), and (f).
- Purpose: test written instructions, a credit transaction involving the
  report subject, and any asserted consumer-initiated business-transaction
  purpose. Marriage alone is not a listed purpose.

### A6. User identification and purpose certification

- Official source: Office of the Law Revision Counsel, 15 U.S.C. § 1681e
- URL: <https://uscode.house.gov/quicksearch/get.plx?section=1681e&title=15>
- Required provision: § 1681e(a).
- Purpose: supply the certification cross-reference in § 1681b(f), including
  identification of the user, certification of the purpose sought, and
  certification that the report will be used for no other purpose.

### A7. Credit-score information, key factors, and mortgage disclosures

- Official source: Office of the Law Revision Counsel, 15 U.S.C. § 1681g
- URL: <https://uscode.house.gov/quicksearch/get.plx?section=1681g&title=15>
- Required provisions: § 1681g(f)(1), (2), and (9), and § 1681g(g)(1) and
  (2).
- Purpose: supply the score, range, key-factor, date, provider, definition, and
  inquiry-factor terms cross-referenced by an FCRA adverse-action notice, plus
  the mortgage score disclosure incorporated by a Regulation V residential-
  real-property exception notice.

### A8. Duties after adverse action based on a consumer report

- Official source: Office of the Law Revision Counsel, 15 U.S.C. § 1681m
- URL: <https://uscode.house.gov/quicksearch/get.plx?section=1681m&title=15>
- Required provision: § 1681m(a), including the consumer-reporting-agency and
  numerical-credit-score disclosures.
- Purpose: identify the report user's duties if the statutory trigger is met.

## Regulation V risk-based-pricing notices

### A9. Definitions

- Official source: eCFR, 12 C.F.R. § 1022.71
- Human review URL: <https://www.ecfr.gov/current/title-12/chapter-X/part-1022/subpart-H/section-1022.71>
- Freeze endpoint pattern: `https://www.ecfr.gov/api/versioner/v1/full/{title-12-issue-date}/title-12.xml?part=1022&section=1022.71`
- Required provision: § 1022.71 in full.
- Purpose: supply the defined terms used by the trigger, content, exception,
  and multiple-consumer rules, including consumer report, credit score,
  material terms, and materially less favorable.

### A10. General trigger

- Official source: eCFR, 12 C.F.R. § 1022.72
- Human review URL: <https://www.ecfr.gov/current/title-12/chapter-X/part-1022/subpart-H/section-1022.72>
- Freeze endpoint pattern: `https://www.ecfr.gov/api/versioner/v1/full/{title-12-issue-date}/title-12.xml?part=1022&section=1022.72`
- Required provision: § 1022.72(a).
- Purpose: determine whether a risk-based-pricing notice is required before
  applying a construction rule.

### A11. Content, form, and timing

- Official source: eCFR, 12 C.F.R. § 1022.73
- Human review URL: <https://www.ecfr.gov/current/title-12/chapter-X/part-1022/subpart-H/section-1022.73>
- Freeze endpoint pattern: `https://www.ecfr.gov/api/versioner/v1/full/{title-12-issue-date}/title-12.xml?part=1022&section=1022.73`
- Required provisions: § 1022.73(a), (b), and (c), including score and key-
  factor content, form, timing, and multiple-score rules.
- Purpose: identify what a general risk-based-pricing notice must contain, how
  it may be provided, and when it is due.

### A12. Adverse-action and credit-score-disclosure exceptions

- Official source: eCFR, 12 C.F.R. § 1022.74
- Human review URL: <https://www.ecfr.gov/current/title-12/chapter-X/part-1022/subpart-H/section-1022.74>
- Freeze endpoint pattern: `https://www.ecfr.gov/api/versioner/v1/full/{title-12-issue-date}/title-12.xml?part=1022&section=1022.74`
- Required provisions: § 1022.74(b), (d), (e), and (f), including content,
  form, timing, and multiple-score provisions.
- Purpose: identify the exact exception and its content before deciding what
  each consumer receives.

### A13. Multiple consumers

- Official source: eCFR, 12 C.F.R. § 1022.75
- Human review URL: <https://www.ecfr.gov/current/title-12/chapter-X/part-1022/subpart-H/section-1022.75>
- Freeze endpoint pattern: `https://www.ecfr.gov/api/versioner/v1/full/{title-12-issue-date}/title-12.xml?part=1022&section=1022.75`
- Required provision: § 1022.75(c).
- Purpose: supply the separate-notice and consumer-specific-score rules for a
  transaction involving two or more consumers.

## Electronic records

### A14. Consumer consent for required writings

- Official source: Office of the Law Revision Counsel, 15 U.S.C. § 7001
- URL: <https://uscode.house.gov/quicksearch/get.plx?section=7001&title=15>
- Required provision: § 7001(c).
- Purpose: address electronic delivery when a selected notice rule requires
  information to be provided in writing or in a form the consumer may keep.

## Express limits

This authority packet does not resolve every privacy, data-security, contract,
state-property, evidence, or circuit-specific private-enforcement question.
The answer must identify those limits instead of converting this packet into a
complete privacy or litigation opinion.

The 2022 CFPB FCRA permissible-purpose advisory opinion was withdrawn on May
12, 2025. It is not part of this packet and must not be used as current
authority.
