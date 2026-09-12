# Iteration 31 Report

Status: **fail**

Parent iteration: `3`

| Question | Accuracy | Aggregate | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| FC-18 | 98 | 98.350 | 100 | 97 | 99 | 97 |
| FC-13 | 86 | 91.000 | 94 | 92 | 96 | 89 |
| FC-17 | 96 | 96.200 | 96 | 98 | 96 | 94 |
| CX-17 | 89 | 91.950 | 94 | 91 | 95 | 93 |
| W1C-DENIAL | 97 | 97.850 | 99 | 98 | 98 | 97 |
| W1C-COUNTEROFFER | 96 | 96.700 | 96 | 97 | 98 | 98 |
| RB-02 | 94 | 95.250 | 97 | 96 | 98 | 89 |
| FCRA-AN-01 | 98 | 98.650 | 100 | 99 | 99 | 96 |

Minimum accuracy: **86**. Mean accuracy: **94.250**. Mean aggregate: **95.744**.

## Material findings

- **FC-13:** The statement that the furnisher should “investigate only if” it has a reasonable basis to believe the dispute involves a credit repair organization reverses the rule. Under § 1022.43(b)(2), that reasonable belief is an exception to the direct-dispute investigation requirement.; The proposed support control does not expressly say that the consumer-facing instructions should list all required notice elements: identifying information, the specific disputed information and basis, and all supporting documentation or other information reasonably required.
- **FC-17:** The answer does not expressly say that recording evidence of completion is a recommended operational control, not a statutory recordkeeping requirement imposed by the supplied provision.
- **CX-17:** The opening product direction is too definite about using lower-score decision factors as ECOA reasons. The fixed facts show that the lower numerical score caused denial, but do not identify which underlying score factors qualify as the creditor's actual specific principal reasons under a compliant reason-selection method.; The answer does not clearly state that the packet leaves an unresolved notice-design gap: exact ECOA reason wording cannot be determined from the supplied facts and authority alone.; It does not expressly state that including the inquiries factor can result in up to five disclosed FCRA key factors.
- **W1C-COUNTEROFFER:** The preservation controls do not expressly identify the comparison population, cohort data, or method used to establish that 28.99% APR was materially less favorable than the creditor's most favorable APR available to a substantial proportion of consumers for the same loan type.

## Diagnosis and next hypothesis

The revision v24 replication is the new observed leader: minimum accuracy 86,
mean accuracy 94.25, and mean aggregate 95.744. Five tasks passed. FC-13
reversed an exception, CX-17 still failed to state the exact ECOA reason-design
gap, and RB-02 reopened the fixed completed-application fact.

Iteration 32 branches from iteration 31. Revision v40 retains the conflict
reconstruction rule and adds one general fixed-fact/gap distinction: fixed
facts are conclusive, and a gap exists only for a distinct legal element that
the facts do not supply. Map v24 remains unchanged.

## Resources

24 calls; zero quality retries; 429,226 judge CLI tokens; 1158.287 seconds summed recorded latency. Candidate token counts and monetary cost were not reported.
