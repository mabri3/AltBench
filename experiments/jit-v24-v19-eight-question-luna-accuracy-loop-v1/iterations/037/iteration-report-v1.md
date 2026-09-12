# Iteration 37 Report

Status: **fail**

Parent iteration: `31`

| Question | Accuracy | Aggregate | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| FC-18 | 99 | 99.000 | 100 | 98 | 100 | 97 |
| FC-13 | 99 | 99.000 | 100 | 98 | 100 | 97 |
| FC-17 | 78 | 84.650 | 84 | 90 | 91 | 86 |
| CX-17 | 78 | 87.150 | 93 | 86 | 94 | 92 |
| W1C-DENIAL | 99 | 99.250 | 100 | 99 | 99 | 99 |
| W1C-COUNTEROFFER | 95 | 97.000 | 98 | 98 | 98 | 97 |
| RB-02 | 90 | 92.350 | 96 | 95 | 91 | 87 |
| FCRA-AN-01 | 98 | 96.250 | 93 | 97 | 96 | 98 |

Minimum accuracy: **78**. Mean accuracy: **92.000**. Mean aggregate: **94.331**.

## Material findings

- **FC-17:** Candidate A treats statutory coverage as unresolved because the fixed facts do not state whether the new credit is open-end. This conflicts with the required premise that the valid extended alert covers the proposed establishment of new credit.; Candidate A does not clearly state that recording evidence is a recommended operational control rather than a statutory recordkeeping obligation.; An unconditional decision that the proposed new credit is covered on the fixed facts.; A clear statement separating the statutory contact-and-confirmation condition from recommended documentation and evidence retention.
- **CX-17:** The answer incorrectly resolves the unsettled ECOA notice-design issue by requiring the reasons to come from the lower-score model’s principal scored factors. The supplied authority requires actual specific principal reasons but does not establish that the third-party score’s key factors are those reasons.; It does not clearly state that the supplied facts and authority leave the exact ECOA reason wording unresolved and that product or counsel must independently select a compliant reason-selection method without automatically copying FCRA key factors.
- **RB-02:** The statement that no judgmental-system branch applies because there was no manual review is too broad. Section 1002.2(t) defines a judgmental system as any evaluation system other than a qualifying empirically derived scoring system; automation alone does not prevent that classification.; The conditional suggestion that counsel may need to reassess completeness conflicts with the fixed fact that the application was complete. It could cause an unnecessary bureau pull or delay if treated as part of the legal conclusion.; The answer does not expressly state in one direct sentence that stopping before the bureau stage does not remove the completed-application adverse-action notice duty.
- **FCRA-AN-01:** No express permissible-purpose analysis under 15 U.S.C. § 1681b(a)(3)(A), including the related purpose-certification point under § 1681b(f).; Preservation controls do not clearly require evidence of the report-access event, access authorization, permissible purpose, and purpose certification.

## Diagnosis and next hypothesis

The map v32 plus revision v24 combination repaired FC-13 and the counteroffer,
but FC-17, CX-17, and RB-02 remained below 95. It did not improve the leader
and is rejected. Iteration 31 remains the leader.

Iteration 38 will run another controlled replication of the leader treatment.
All tested descendants since iteration 31 have been weaker, so replication is
the strongest evidence-led next step under the one-change preflight.

## Resources

24 calls; zero quality retries; 402,413 judge CLI tokens; 1127.580 seconds summed recorded latency. Candidate token counts and monetary cost were not reported.
