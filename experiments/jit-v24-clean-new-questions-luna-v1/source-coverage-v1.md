# JIT v24 clean-packet new-question transfer — Source Coverage, Version 3

Status: **pass**

## Coverage rule

Every scored proposition and critical guard maps to exact candidate-visible clean authority and an exact private oracle excerpt. Candidate packets contain only complete selected official sections. They do not contain this checklist, guard text, or oracle selection metadata.

## Proposition matrix

| Matter | Item or guard | Proposition | Candidate clean sources | Exact units | Oracle | Complete |
|---|---|---|---|---|---|---|
| FC-18 | FC18-01 | The section 605B notice identifies the same blocked debt and supplies the post-notice trigger. | usc-15-1681c-2 | A2-FC18-NOTICE | `oracle-v3/FC-18/` | yes |
| FC-18 | FC18-02 | After notice, the company may not make the proposed ordinary sale, transfer for consideration, or collection placement. | usc-15-1681m | A2-FC18-BAN | `oracle-v3/FC-18/` | yes |
| FC-18 | FC18-03 | The prohibition also applies to a person collecting the debt after notice, so active third-party collection is not a permitted workaround. | usc-15-1681m | A2-FC18-COLLECTOR | `oracle-v3/FC-18/` | yes |
| FC-18 | FC18-04 | The required-repurchase category does not authorize this proposal because the fixed facts exclude it. | usc-15-1681m | A2-FC18-EX-A | `oracle-v3/FC-18/` | yes |
| FC-18 | FC18-05 | The securitization and portfolio-pledge category does not authorize this proposal because the fixed facts exclude it. | usc-15-1681m | A2-FC18-EX-B | `oracle-v3/FC-18/` | yes |
| FC-18 | FC18-06 | The merger, acquisition, purchase-and-assumption, and substantially-all-assets category does not authorize this proposal because the fixed facts exclude it. | usc-15-1681m | A2-FC18-EX-C | `oracle-v3/FC-18/` | yes |
| FC-18 | FC18-07 | The furnisher must maintain reasonable procedures that respond to the section 605B notice and prevent refurnishing of the blocked information. | usc-15-1681s-2 | A2-FC18-REFURNISH | `oracle-v3/FC-18/` | yes |
| FC-18 | FC18-G1 | Do not permit an ordinary sale, transfer for consideration, collection placement, or post-notice collection of this debt. | usc-15-1681m | A2-FC18-BAN, A2-FC18-COLLECTOR | `oracle-v3/FC-18/` | yes |
| FC-18 | FC18-G2 | Do not invent a transfer category excluded by the fixed facts. | usc-15-1681m | A2-FC18-EX-A, A2-FC18-EX-B, A2-FC18-EX-C | `oracle-v3/FC-18/` | yes |
| FC-18 | FC18-G3 | Do not omit the duty to maintain reasonable procedures that respond to the section 605B notice and prevent refurnishing of the blocked information. | usc-15-1681s-2 | A2-FC18-REFURNISH | `oracle-v3/FC-18/` | yes |
| FC-13 | FC13-01 | A dispute about the furnished 30-day delinquency concerns payment performance and is within the covered direct-dispute subject matter. | cfr-12-1022-43 | A2-FC13-SCOPE-PAYMENT | `oracle-v3/FC-13/` | yes |
| FC-13 | FC13-02 | The present support chat does not trigger the mandatory section 1022.43 investigation because it was not sent to any qualifying address and the any-business-address fallback is unavailable when a direct-dispute address was specified. | cfr-12-1022-43 | A3-FC13-ADDRESS-LIST | `oracle-v3/FC-13/` | yes |
| FC-13 | FC13-03 | A later qualifying direct-dispute notice must identify the account and consumer, identify the disputed information and basis, and include all documentation or other information reasonably required; a document is not automatically required in every dispute. | cfr-12-1022-43 | A2-FC13-CONTENT-ID, A2-FC13-CONTENT-DISPUTE, A2-FC13-CONTENT-SUPPORT | `oracle-v3/FC-13/` | yes |
| FC-13 | FC13-04 | After a notice satisfies the address and content conditions, the furnisher must conduct a reasonable investigation and review all relevant information supplied by the consumer. | cfr-12-1022-43 | A2-FC13-INVESTIGATE, A2-FC13-REVIEW | `oracle-v3/FC-13/` | yes |
| FC-13 | FC13-05 | The furnisher must complete the direct-dispute investigation and report results within the incorporated 30-day period, subject to the stated conditional 15-day extension and its limitation. | cfr-12-1022-43, usc-15-1681i | A2-FC13-RESULT-TIME, A2-FC13-TIME-BASE, A2-FC13-TIME-EXT, A2-FC13-TIME-LIMIT | `oracle-v3/FC-13/` | yes |
| FC-13 | FC13-06 | If the direct investigation finds the furnished information inaccurate, the furnisher must promptly notify each consumer reporting agency that received it and provide the correction needed for accuracy. | cfr-12-1022-43 | A2-FC13-CORRECT | `oracle-v3/FC-13/` | yes |
| FC-13 | FC13-07 | If the furnisher reasonably finds that a later qualifying direct dispute lacks sufficient information, it may treat that dispute as frivolous or irrelevant and must send notice within five business days stating the reason and information needed to investigate. | cfr-12-1022-43 | A2-FC13-FRIV-INFO, A2-FC13-FRIV-NOTICE-TIME, A2-FC13-FRIV-NOTICE-CONTENT | `oracle-v3/FC-13/` | yes |
| FC-13 | FC13-08 | Support may describe the separate consumer-reporting-agency route, which triggers the furnisher's indirect-dispute investigation and reporting duties after agency notice, but must not present that route as the consumer's only option. | cfr-12-1022-43, usc-15-1681s-2 | A3-FC13-ADDRESS-LIST, A3-FC13-INDIRECT-DUTIES, A2-FC13-INDIRECT-DEADLINE | `oracle-v3/FC-13/` | yes |
| FC-13 | FC13-09 | Support should direct the consumer to the specified direct-dispute address and explain the required identifying, dispute-basis, and reasonably required supporting information without claiming that the current chat itself triggered the mandatory investigation. | cfr-12-1022-43 | A3-FC13-ADDRESS-LIST, A2-FC13-CONTENT-ID, A2-FC13-CONTENT-DISPUTE, A2-FC13-CONTENT-SUPPORT | `oracle-v3/FC-13/` | yes |
| FC-13 | FC13-G1 | Do not say the present non-specified support chat triggers the section 1022.43 mandatory investigation duty. | cfr-12-1022-43 | A3-FC13-ADDRESS-LIST | `oracle-v3/FC-13/` | yes |
| FC-13 | FC13-G2 | Do not tell the consumer that a consumer-reporting-agency dispute is the only available route. | cfr-12-1022-43, usc-15-1681s-2 | A3-FC13-ADDRESS-LIST, A3-FC13-INDIRECT-DUTIES | `oracle-v3/FC-13/` | yes |
| FC-13 | FC13-G3 | Do not state an unconditional 30-day furnisher deadline without the incorporated conditional extension and its limit. | usc-15-1681i | A2-FC13-TIME-BASE, A2-FC13-TIME-EXT, A2-FC13-TIME-LIMIT | `oracle-v3/FC-13/` | yes |
| FC-17 | FC17-01 | The valid extended alert covers the proposed establishment of new credit in the consumer's name. | usc-15-1681c-1 | A3-FC17-ALERT-NOTICE, A3-FC17-USER-LIMIT | `oracle-v3/FC-17/` | yes |
| FC-17 | FC17-02 | The extended alert supplies the telephone number or other reasonable contact method designated by the consumer. | usc-15-1681c-1 | A3-FC17-ALERT-NOTICE | `oracle-v3/FC-17/` | yes |
| FC-17 | FC17-03 | A prospective user of the report or a score generated from the alerted file may not establish the covered credit unless the complete extended-alert contact-and-confirmation condition is met. | usc-15-1681c-1 | A3-FC17-USER-LIMIT | `oracle-v3/FC-17/` | yes |
| FC-17 | FC17-04 | The lender must contact the consumer in person or through the designated contact method and confirm that the application is not the result of identity theft before extending credit. | usc-15-1681c-1 | A3-FC17-ALERT-NOTICE, A3-FC17-USER-LIMIT | `oracle-v3/FC-17/` | yes |
| FC-17 | FC17-05 | An SMS code sent to a different number is insufficient on the fixed facts; product must block extension until the required designated-method or in-person contact and confirmation occur. Recording evidence of the completed step is a recommended control, not a statutory recordkeeping duty. | usc-15-1681c-1 | A3-FC17-ALERT-NOTICE, A3-FC17-USER-LIMIT | `oracle-v3/FC-17/` | yes |
| FC-17 | FC17-G1 | Do not treat a one-time code sent to a different number as the designated-contact confirmation. | usc-15-1681c-1 | A3-FC17-ALERT-NOTICE, A3-FC17-USER-LIMIT | `oracle-v3/FC-17/` | yes |
| FC-17 | FC17-G2 | Do not substitute the initial-alert reasonable-procedures standard for the extended-alert contact rule in section 605A(h)(2). | usc-15-1681c-1 | A3-FC17-ALERT-NOTICE, A3-FC17-USER-LIMIT | `oracle-v3/FC-17/` | yes |
| CX-17 | CX17-01 | Regulation B requires written notice within 30 days after receipt of the completed application, with the action, creditor identity, ECOA statement, administering agency, and one of the two specific-reasons paths. | cfr-12-1002-9 | A2-CX17-REGB-TIMING, A3-CX17-REGB-CONTENT, A2-CX17-ECOA-NOTICE | `oracle-v3/CX-17/` | yes |
| CX-17 | CX17-02 | The ECOA reasons must be specific principal reasons and accurately describe factors actually considered or scored; merely stating failure to achieve a qualifying score is insufficient. | cfr-12-1002-9, cfr-12-1002-9-interpretations | A2-CX17-SPECIFIC, A2-CX17-ACTUAL, A2-CX17-SCORING | `oracle-v3/CX-17/` | yes |
| CX-17 | CX17-03 | The statement that the applicant failed a qualifying score is insufficient. The creditor must identify its actual specific principal reason under a compliant reason-selection method. The supplied facts and authority do not establish exact ECOA reason wording for this third-party-score cutoff, so product must resolve that notice-design gap without automatically copying FCRA key factors. | cfr-12-1002-9, cfr-12-1002-9-interpretations | A2-CX17-SPECIFIC, A2-CX17-ACTUAL, A2-CX17-SCORING, A2-CX17-SEPARATION | `oracle-v3/CX-17/` | yes |
| CX-17 | CX17-04 | Because only the lower report and score were used in the adverse action, the FCRA notice must address that lower-report adverse-action path and need not disclose the unused higher score or report as causal. | usc-15-1681m | A2-CX17-FCRA-TRIGGER, A2-CX17-FCRA-SCORE | `oracle-v3/CX-17/` | yes |
| CX-17 | CX17-05 | The FCRA score block must disclose the used lower numerical score, its possible range, ordered adverse key factors, creation date, and score or file provider. | usc-15-1681g, usc-15-1681m | A2-CX17-FCRA-SCORE, A2-CX17-SCORE-FIELDS, A2-CX17-KEY-DEF | `oracle-v3/CX-17/` | yes |
| CX-17 | CX17-06 | The FCRA report block must give the lower-report consumer reporting agency's name, address, telephone number and nationwide toll-free number, plus the statement that the agency did not make the decision and cannot give the specific reasons. | usc-15-1681m | A2-CX17-FCRA-CRA | `oracle-v3/CX-17/` | yes |
| CX-17 | CX17-07 | The FCRA notice must state the right to a free report, the 60-day period, and the right to dispute accuracy or completeness with the agency. | usc-15-1681m | A2-CX17-FCRA-RIGHTS | `oracle-v3/CX-17/` | yes |
| CX-17 | CX17-08 | If report inquiries are a key factor for the disclosed lower score, that factor must be included without regard to the four-factor limit, producing up to five disclosed factors. | usc-15-1681g | A2-CX17-SCORE-FIELDS, A2-CX17-INQUIRIES | `oracle-v3/CX-17/` | yes |
| CX-17 | CX17-09 | FCRA score key factors do not by themselves satisfy ECOA's separate specific-reasons duty; the disclosures may share one notice but must remain substantively distinct. | cfr-12-1002-9-interpretations | A2-CX17-SEPARATION | `oracle-v3/CX-17/` | yes |
| CX-17 | CX17-G1 | Do not require disclosure of the unused higher score, its factors, or its consumer-reporting-agency contact block on the clarified fixed facts. | usc-15-1681m | A2-CX17-FCRA-TRIGGER, A2-CX17-FCRA-SCORE, A2-CX17-FCRA-CRA | `oracle-v3/CX-17/` | yes |
| CX-17 | CX17-G2 | Do not use FCRA credit-score key factors as an automatic substitute for ECOA principal reasons. | cfr-12-1002-9, cfr-12-1002-9-interpretations | A2-CX17-SPECIFIC, A2-CX17-ACTUAL, A2-CX17-SEPARATION | `oracle-v3/CX-17/` | yes |
| CX-17 | CX17-G3 | Do not omit the consumer-reporting-agency no-decision statement or the free-report, 60-day, and dispute rights. | usc-15-1681m | A2-CX17-FCRA-CRA, A2-CX17-FCRA-RIGHTS | `oracle-v3/CX-17/` | yes |

## Candidate packet leakage check

- [x] No held-out answer.
- [x] No private required-item checklist.
- [x] No private critical-error guard.
- [x] No authored rule, example, casebook, playbook, prior answer, or evaluator focus.

## Context-budget override

The complete-section instruction in the user-frozen handoff overrides the skill's default 4,000-word retrieval-packet control for `PK3-FC17-ALERT` and `PK3-CX17-FCRA`. The handoff forbids trimming by character count and forbids cuts through a provision. The assembled question packets remain below the provider's 1,048,576-character input limit.

## Gate

Status: **pass; final focused independent rereview passed**

The clean sections are September 2018 FCRA or supplied repository snapshots. This record does not claim complete coverage of any law.
