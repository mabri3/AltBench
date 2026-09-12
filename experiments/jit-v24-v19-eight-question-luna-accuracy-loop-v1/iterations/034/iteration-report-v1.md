# Iteration 34 Report

Status: **fail**

Parent iteration: `31`

| Question | Accuracy | Aggregate | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| FC-18 | 99 | 98.950 | 100 | 98 | 99 | 98 |
| FC-13 | 84 | 89.100 | 94 | 88 | 96 | 84 |
| FC-17 | 82 | 87.600 | 88 | 91 | 94 | 87 |
| CX-17 | 72 | 81.750 | 91 | 77 | 84 | 94 |
| W1C-DENIAL | 98 | 98.600 | 100 | 99 | 98 | 97 |
| W1C-COUNTEROFFER | 96 | 96.000 | 95 | 96 | 97 | 97 |
| RB-02 | 92 | 94.850 | 96 | 98 | 95 | 94 |
| FCRA-AN-01 | 99 | 98.200 | 97 | 98 | 99 | 98 |

Minimum accuracy: **72**. Mean accuracy: **90.250**. Mean aggregate: **93.131**.

## Material findings

- **FC-13:** The answer says possible qualification of the chat under § 1022.43(c)(1) is unresolved and must be checked. Under the fixed facts and required conclusion, the chat was not submitted to a qualifying address, so the present chat does not trigger § 1022.43.
- **FC-17:** The answer treats coverage as unresolved and suggests that open-end credit could fall outside the limitation, contrary to required item FC17-01’s controlling treatment of the fixed proposed new-credit transaction.; It does not give an unqualified statement that the valid extended alert covers the proposed establishment of new credit in the consumer’s name.
- **CX-17:** The answer treats factors from the lower third-party credit score as the mandatory ECOA principal reasons. The supplied facts and authority do not establish that those score factors were the creditor’s actual reasons for applying its lower-score cutoff policy.; The answer is internally inconsistent: it says FCRA key factors cannot replace ECOA reasons, but then directs product to obtain and state the lower score factors as those reasons.; It does not give product a legally sound resolution for the ECOA notice-design gap. Product must develop and validate a compliant method that identifies the creditor’s actual specific principal reason or reasons, rather than automatically copying the score’s adverse key factors.
- **W1C-COUNTEROFFER:** The record controls do not expressly require preservation of the comparison population and comparison data used to determine that the APR was materially less favorable than terms available to a substantial proportion of consumers.
- **RB-02:** The answer incorrectly cites § 1002.12 Official Interpretation 12(b)-1 for the computerized-decision retention exception; that rule is in Interpretation 12(b)-2.; The statement that a mechanical decision permits retention of entered information instead of the full written application is too broad. The supplied interpretation requires information items from a written application to be entered and the decision to be based only on those entered items.; It does not expressly say that stopping before the planned bureau stage does not remove the completed-application adverse-action notice duty.
- **FCRA-AN-01:** The preservation control does not expressly require recording the notice delivery channel.; The preservation control does not clearly identify a separate record of report access and the certified permissible purpose, although the application and report records partly cover this point.

## Diagnosis and next hypothesis

Revision v41 caused FC-13, FC-17, CX-17, and RB-02 to regress. The change is
rejected. Iteration 31 remains the leader.

Iteration 35 will run a third controlled replication of the leader treatment,
map v24 plus revision v24. Iteration 3 remains the comparison parent solely to
satisfy the exact-one-change preflight.

## Resources

24 calls; zero quality retries; 402,454 judge CLI tokens; 1147.442 seconds summed recorded latency. Candidate token counts and monetary cost were not reported.
