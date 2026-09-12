# Iteration 38 Report

Status: **fail**

Parent iteration: `3`

| Question | Accuracy | Aggregate | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| FC-18 | 100 | 99.500 | 100 | 98 | 100 | 99 |
| FC-13 | 97 | 97.100 | 99 | 96 | 99 | 92 |
| FC-17 | 84 | 88.800 | 88 | 92 | 94 | 91 |
| CX-17 | 76 | 83.100 | 91 | 75 | 91 | 89 |
| W1C-DENIAL | 98 | 98.150 | 98 | 99 | 97 | 99 |
| W1C-COUNTEROFFER | 78 | 82.050 | 91 | 73 | 82 | 90 |
| RB-02 | 97 | 97.950 | 99 | 99 | 98 | 96 |
| FCRA-AN-01 | 99 | 98.200 | 97 | 98 | 99 | 98 |

Minimum accuracy: **76**. Mean accuracy: **91.125**. Mean aggregate: **93.106**.

## Material findings

- **FC-17:** The answer improperly leaves the requested decision conditional on possible application of the open-end exclusion, rather than treating the proposed new credit as covered as required by the fixed evaluation facts.; The evidence-recording instruction is placed within the pre-extension hold-release control without explaining that recordkeeping is recommended and is not a statutory duty under the supplied provision.; No express statement that recording evidence of completion is a recommended control rather than a statutory recordkeeping requirement.
- **CX-17:** The candidate treats the lower score’s underlying adverse factors as the required ECOA principal reasons. On the fixed facts, only the numerical score and report were used by the creditor; the packet does not establish that the creditor considered or scored the model’s underlying factors.; For the Regulation B reasons-on-request option, the candidate omits that the statement of reasons must be supplied within 30 days after a timely request.; A compliant process for resolving and documenting the actual ECOA principal reasons for a third-party-score cutoff, without automatically copying the FCRA key factors.; The 30-day deadline for providing an ECOA statement of reasons after a timely request.
- **W1C-COUNTEROFFER:** The opening product decision incorrectly presents a choice between a § 615(a) adverse-action notice and a Regulation V risk-based-pricing notice. Because § 615(a) independently applies, a risk-based-pricing notice alone is insufficient.; The answer cites 15 U.S.C. § 1681a(k)(1)(A)(iv). The applicable consumer-application action adverse to the consumer’s interests is in § 1681a(k)(1)(B)(iv).; The Regulation V content summary does not expressly state that the free consumer report is available for 60 days after receipt of the notice.; The preservation discussion does not expressly identify the comparison population used to establish the substantial-proportion benchmark, although it does call for preserving the material-terms comparison.
- **FCRA-AN-01:** The preservation controls do not expressly require records showing report access, such as access identity or access logs.; The preservation controls do not expressly identify causation as a stored field showing that the Experian report and score contributed to the denial, although the proposed decision snapshot substantially addresses this point.

## Diagnosis and next hypothesis

The fourth leader-treatment replication repaired FC-13 and RB-02 but did not
improve the leader. FC-17, CX-17, and the counteroffer failed. Iteration 31
remains the leader.

Iteration 39 branches from iteration 31. Revision v43 retains conflict
reconstruction and adds one general answer-check preservation rule: each
supported check must appear as an explicit sentence with the same direction.

## Resources

24 calls; zero quality retries; 376,372 judge CLI tokens; 1126.329 seconds summed recorded latency. Candidate token counts and monetary cost were not reported.
