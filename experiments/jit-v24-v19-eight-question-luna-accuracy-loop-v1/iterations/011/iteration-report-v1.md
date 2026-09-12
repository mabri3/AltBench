# Iteration 11 Report

Status: **fail**

Parent iteration: `3`

| Question | Accuracy | Aggregate | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| FC-18 | 99 | 98.850 | 100 | 98 | 99 | 97 |
| FC-13 | 88 | 92.750 | 96 | 93 | 97 | 92 |
| FC-17 | 82 | 88.000 | 88 | 92 | 96 | 86 |
| CX-17 | 88 | 91.900 | 96 | 91 | 94 | 92 |
| W1C-DENIAL | 92 | 93.350 | 93 | 92 | 96 | 97 |
| W1C-COUNTEROFFER | 94 | 91.050 | 86 | 95 | 87 | 93 |
| RB-02 | 94 | 95.250 | 98 | 96 | 97 | 88 |
| FCRA-AN-01 | 94 | 95.450 | 96 | 97 | 97 | 93 |

Minimum accuracy: **82**. Mean accuracy: **91.375**. Mean aggregate: **93.325**.

## Material findings

- **FC-13:** The answer incorrectly treats possible qualification of the support-chat channel under § 1022.43(c)(1) as unresolved. Under the fixed facts, the present chat did not reach a qualifying address, and the requested conclusion should be unconditional.
- **FC-17:** The candidate makes the pre-extension hold depend on an unresolved open-end classification instead of fully accepting the required fixed-fact conclusion that the proposed establishment of new credit is covered.; The response does not clearly distinguish its evidence-recording instructions from the statute’s actual requirements, which could imply a statutory recordkeeping duty that the supplied authority does not state.; It does not expressly state that recording evidence of completion is a recommended operational control rather than a statutory duty.
- **CX-17:** The answer treats mapping ECOA reasons to the lower bureau-score model’s underlying scored factors as the resolved method. The packet requires recognition that the exact compliant ECOA reason wording and selection method for this third-party-score cutoff remain a notice-design issue; FCRA key factors cannot be copied automatically.; It does not clearly direct product and counsel to establish and validate a compliant ECOA reason-selection method for the third-party bureau-score cutoff before selecting the actual notice wording.
- **W1C-DENIAL:** The opening instruction permits a “written or electronic” combined notice without explaining that Regulation B requires the adverse-action notice to be in writing. The supplied authority does not establish that any electronic notice alone satisfies that requirement.; The FCRA section does not expressly require Experian’s toll-free telephone number as a nationwide consumer reporting agency.; The answer does not clearly state when the FCRA adverse-action disclosures were due in relation to taking or communicating the adverse action.; The release controls do not include a calculated Regulation B deadline with an alert, escalation, or blocking control.
- **W1C-COUNTEROFFER:** The response does not state the full standard risk-based-pricing notice content required by 12 C.F.R. § 1022.73(a)(1).
- **FCRA-AN-01:** The answer states that the permissible-purpose certification is an "unresolved control gap." The fixed facts do not establish that the certification is absent. Verification and preservation can be recommended, but the gap cannot be treated as a fact.; The answer does not expressly give the complete §1681m(a)(1) modality rule: adverse-action notice may be oral, written, or electronic. Its written-or-electronic release control is nevertheless valid because the score disclosures require those forms.; The preservation list does not clearly require evidence of report access or acquisition, such as the report request, response, source identifier, and access timestamp.

## Diagnosis and next hypothesis

Iteration 11 is not the leader. Its minimum accuracy is 82, below iteration
3's 84. Only FC-18 passed. The new omission instruction did not generalize and
the existing revision structure continued to preserve speculative branches.

The leader revision contains a broad paragraph requiring preservation of every
supported map branch and requiring uncertainty when the facts do not show
which branch applies. That rule overlaps with the more precise branch-level
instructions and can force nonmaterial unresolved branches into the final.
This is prompt-level evidence supported by the repeated FC-13 and FC-17
qualification errors.

Iteration 12 returns to leader iteration 3, keeps map v24, and changes only
revision v27. The one small general change removes that broad preservation-and-
uncertainty paragraph. All narrower verification, supported-branch, exact-rule,
and final-check instructions remain. This is a general simplification with no
question, party, fact, statute, notice, score, or answer-specific term. The
hypothesis is falsified if speculative qualifications remain or required
branches are lost, or if the change lowers the leader's minimum.

## Resources

24 calls; zero quality retries; 410,960 judge CLI tokens; 1281.664 seconds summed recorded latency. Candidate token counts and monetary cost were not reported.
