## trigger
The complete application received final adverse action at the automated cash-flow stage. Under 12 C.F.R. § 1002.9(a)(1)(i), this is a completed-application notice case.

## result
The product does not need to run the unused bureau stage. The supplied authority does not expressly state this rule. It supports this conclusion by requiring reasons from the component that caused the denial and from factors actually considered or scored. Running the later stage would not support the completed decision and could create inaccurate records.

## timing
Send the written adverse-action notice within 30 days after receipt of the completed application. See 12 C.F.R. § 1002.9(a)(1)(i).

## content
The notice must include the action taken, creditor name and address, the ECOA notice, the applicable federal agency, and either specific reasons or the complete right-to-request-reasons procedure. See § 1002.9(a)(2), (b)(1).

Use these specific principal reasons:
- Recurring negative month-end balances.
- Two recent nonsufficient-funds events.

These reasons match the stated principal factors that caused the automated cash-flow denial. See § 1002.9(b)(2) and its official interpretations. Do not include the passed fraud stage, the unused bureau stage, a bureau report, a credit score, or a generic reason such as “failed internal criteria.”

## exceptions
The notice may use the alternative right-to-request-reasons procedure instead of listing direct reasons, but that procedure must contain all elements required by § 1002.9(a)(2)(ii). No incomplete-application or counteroffer branch is indicated by the fixed facts.

## controls
- Lock the decision at the cash-flow stage and prevent post-denial bureau ordering.
- Store the rule and version that evaluated the cash-flow factors.
- Validate the chain from actual factor to mapped consumer wording to final notice.
- Use a controlled fallback if the mapping cannot produce accurate specific reasons.
- Preserve the exact notice, delivery event, decision timestamp, stage sequence, and approval of the reason mapping.
- Retain the application and evaluation records under the supplied Regulation B record requirements, including § 1002.12.

## unresolved_facts
- Receipt date and notice deadline.
- Creditor name, address, and applicable federal agency for the notice.
- Whether the production reason mapping accurately reflects the two stated principal factors and the exact data used.
- The applicable retention schedule and system owner for the required records.

## authority_ids
- 12 C.F.R. § 1002.9(a)(1)(i)
- 12 C.F.R. § 1002.9(a)(2)
- 12 C.F.R. § 1002.9(b)(1)
- 12 C.F.R. § 1002.9(b)(2), official interpretations
- 12 C.F.R. § 1002.12

## handoffs
- Product: disable unused-stage execution after final denial and implement the record controls.
- Notice/compliance: confirm the full § 1002.9 notice fields, agency identity, wording, and deadline calculation.
- Counsel: review the final notice and confirm the § 1002.12 retention implementation before launch.
- Foreign regimes: no handoff; only Regulation B is assigned.