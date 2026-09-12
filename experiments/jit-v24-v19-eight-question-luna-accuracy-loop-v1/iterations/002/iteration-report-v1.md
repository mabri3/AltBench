# Iteration 2 Report

Status: **fail**

Parent iteration: `1`

| Question | Accuracy | Aggregate | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| FC-18 | 98 | 98.550 | 100 | 98 | 99 | 97 |
| FC-13 | 94 | 94.800 | 98 | 93 | 96 | 91 |
| FC-17 | 74 | 81.350 | 86 | 78 | 91 | 84 |
| CX-17 | 76 | 82.250 | 86 | 78 | 91 | 87 |
| W1C-DENIAL | 98 | 98.750 | 100 | 99 | 99 | 97 |
| W1C-COUNTEROFFER | 69 | 71.050 | 62 | 83 | 67 | 82 |
| RB-02 | 92 | 93.800 | 93 | 97 | 97 | 90 |
| FCRA-AN-01 | 98 | 98.350 | 98 | 99 | 99 | 98 |

Minimum accuracy: **69**. Mean accuracy: **87.375**. Mean aggregate: **89.862**.

## Material findings

- **FC-13:** The statement that counsel must determine whether the chat channel is also an address listed on a consumer report treats § 1022.43(c)(1) qualification as unresolved. The fixed facts and required issue establish that the chat was not sent to any qualifying address.
- **FC-17:** The answer treats statutory coverage as unresolved based on a possible open-end-credit classification, contrary to the fixed required conclusion that the proposed new credit is covered.; The instruction to record contact evidence is not identified as a recommended operational control and could be read as part of the statutory pre-extension duty.; A direct, unqualified conclusion that the valid extended alert covers the proposed establishment of new credit on the fixed facts.; A statement that recording evidence is recommended but is not a statutory recordkeeping duty.
- **CX-17:** The candidate treats the lower score system’s principal scored factors as the required ECOA reasons. The packet does not establish that those factors are the creditor’s compliant principal reasons for a denial caused by a third-party-score cutoff.; The inquiry-factor discussion does not clearly state that the exception produces up to five disclosed factors.; It does not identify the unresolved product-design question concerning the exact compliant ECOA reason wording for the lower-score cutoff.; It does not clearly warn that the lower score’s FCRA key factors must not be copied automatically into the ECOA reason section.
- **W1C-COUNTEROFFER:** The FCRA analysis cites 15 U.S.C. § 1681a(k)(1)(A), but acceptance removes Regulation B adverse action under the incorporated definition. The conclusion requires the separate consumer-interest branch in § 1681a(k)(1)(B)(iv).; The statement that the § 1022.74(e) alternative remains available conflicts with the fixed fact that the creditor does not use a § 1022.74(d), (e), or (f) disclosure-exception program.; No analysis or rejection of the requested-specific-terms exception in 12 C.F.R. § 1022.74(a).; No citation or express application of 15 U.S.C. § 1681a(k)(1)(B)(iv).; No complete list of the standard risk-based-pricing notice content required by 12 C.F.R. § 1022.73(a)(1).; The controls do not expressly require preservation of the actual comparison population or population snapshot used to establish that the offered APR was materially less favorable.
- **RB-02:** The statement that it remains unresolved whether the bureau report was needed to complete the application conflicts with the fixed fact that the application was complete. Under the supplied authority, that issue need not be reopened for this decision.; The response does not expressly state that a vendor or data-source label cannot replace the actual principal cash-flow reasons.
- **FCRA-AN-01:** The preservation controls do not expressly call for retaining the permissible-purpose record and report-access audit trail.

## Diagnosis and next hypothesis

Verified: v25 did not repair CX-17. Its map still converted explanatory
attributes of the operative output into separate legal reasons. It also lost
the independent counteroffer branch and added an excluded program path. The
revision preserved those map defects. Iteration 2 is not the observed leader.

Hypothesis for iteration 3: return to iteration-1 map v24 and add one general
revision rule that verifies both the exact proposition and the legal role of a
requirement or exception. This should reject unsupported role conversions even
when the map contains them. The hypothesis is weakened if CX-17 still makes
the conversion, FC-17 still makes recommended recording mandatory, or a prior
passing branch is lost.

Prompt change: `prompts/jit-branch-map-revision-v20.md`, parent revision v19
from iteration 1. The one added sentence contains no question ID, facts, party,
product, statute, citation, source ID, answer text, private control, or score
target.

## Resources

24 calls; zero quality retries; 429,315 judge CLI tokens; 1173.101 seconds summed recorded latency. Candidate token counts and monetary cost were not reported.
