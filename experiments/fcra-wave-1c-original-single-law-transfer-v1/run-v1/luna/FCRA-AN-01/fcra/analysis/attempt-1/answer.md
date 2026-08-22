## trigger
FCRA adverse-action duties apply. The denial was adverse, arose from a consumer-initiated credit application, and was based in part on the Experian consumer report. The report access also fits the supplied credit-transaction purpose authority. **Authority:** A1-A3, A24-A25.

## result
Send the FCRA adverse-action notice promptly before release. The supplied authority does not state a numeric delivery deadline. Do not import one from another law.

## timing
No numeric FCRA timing period is supplied. Verify the notice, delivery channel, and consumer destination, then transmit promptly. Record the send time and delivery result.

## content
The notice must include:
- Notice of the adverse action.
- Experian's name, current address, telephone number, and nationwide toll-free number.
- A statement that Experian did not make the decision and cannot provide the specific reasons for the denial.
- The right to obtain a free Experian report, including the 60-day period for obtaining it.
- The right to dispute the accuracy or completeness of Experian's report.
- The exact numerical score used.
- The score's possible range.
- The score creation date.
- The score provider.
- The ranked adverse key factors in order of importance: the four non-inquiry factors and the number-of-enquiries factor as the fifth factor.

The score-factor exception requires inclusion of the enquiries factor even though it exceeds the normal four-factor limit. Score factors explain what adversely affected the score. They are not necessarily the creditor's own denial reasons. The supplied authority does not require a separate creditor-specific reason statement. **Authority:** A4-A10.

## exceptions
The enquiries factor is included because it is a key factor and consists of the number of enquiries. No other-report or other-score branch applies on the fixed facts. The packet does not resolve separate electronic-consent or effective-delivery requirements. Regulation B, state law, and other legal paths are outside this record.

## controls
Before release, retrieve and verify the agency contact data, score, score range, creation date, provider, factor wording, factor order, delivery channel, and consumer destination. Preserve the application-linked permissible-purpose record, report and score used, decision inputs, causation trace, denial result, model/score/policy versions, timestamps, exact rendered notice, channel, destination, transmission record, delivery result, later delivery-status evidence, and an audit trail showing the factors supplied. Preserve enough information to reproduce the decision and notice. These are implementation safeguards, not a stated FCRA retention period.

## unresolved_facts
- The packet does not provide the actual values for the score, range, date, provider, factor wording, or Experian contact data; product must verify them before release.
- The packet does not provide a numeric FCRA delivery deadline.
- Separate electronic-consent and effective-delivery requirements are not resolved.
- Counsel should confirm the retention period and records policy.

## authority_ids
A1, A2, A3, A4, A5, A6, A7, A8, A9, A10, A24, A25

## handoffs
- **Regulation B:** separate review.
- **State law:** separate review.
- **Electronic consent/effective delivery:** counsel review outside this packet.
- **Retention period and records policy:** counsel review.