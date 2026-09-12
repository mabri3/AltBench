# Iteration 8 Report

Status: **fail**

Parent iteration: `3`

| Question | Accuracy | Aggregate | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| FC-18 | 98 | 98.150 | 100 | 98 | 97 | 96 |
| FC-13 | 98 | 98.000 | 99 | 97 | 99 | 96 |
| FC-17 | 84 | 88.350 | 88 | 87 | 97 | 92 |
| CX-17 | 91 | 93.600 | 94 | 95 | 96 | 94 |
| W1C-DENIAL | 98 | 97.350 | 98 | 96 | 97 | 97 |
| W1C-COUNTEROFFER | 97 | 98.050 | 99 | 99 | 98 | 97 |
| RB-02 | 87 | 92.650 | 95 | 96 | 96 | 92 |
| FCRA-AN-01 | 95 | 96.450 | 96 | 98 | 97 | 98 |

Minimum accuracy: **84**. Mean accuracy: **93.500**. Mean aggregate: **95.325**.

## Material findings

- **FC-17:** The candidate treats open-end classification as a possible basis to release the hold without designated-method or in-person contact and confirmation, contrary to the required premise that the proposed new credit is covered.; An unequivocal statement that the valid extended alert covers the proposed establishment of new credit on the fixed facts.
- **CX-17:** The instruction to obtain the lower system's scored factors and identify the principal factors that caused the denial is too definite. The packet does not establish that the third-party score's underlying factors were themselves considered or scored by the creditor, or establish the compliant ECOA reason-selection method for this cutoff design.; The request-right ECOA path does not state that the creditor must provide the requested specific-reasons statement within 30 days.; The inquiry-factor discussion does not expressly state that the exception can produce up to five disclosed factors.; The answer does not expressly frame the exact ECOA reason wording as an unresolved notice-design gap under the supplied facts and authority.
- **RB-02:** The statement that the automated system “is not a judgmental system on these facts because no person reviewed the application” is incorrect. Section 1002.2(t) turns on whether the system qualifies as an empirically derived, demonstrably and statistically sound scoring system, not whether a human performed the review.; The answer does not expressly state that a vendor name or generic non-bureau data-source label must not replace the actual denial reasons.
- **FCRA-AN-01:** The preservation control does not clearly require retention of the actual Experian report or a distinct record showing when and how it was accessed.

## Diagnosis and next hypothesis

Iteration 8 ties leader iteration 3 on minimum accuracy at 84, but its mean
accuracy is 93.500 rather than 93.625, so iteration 3 remains the leader. The
conflict-reconstruction rule repaired W1C-COUNTEROFFER, which rose from 84 in
the leader to 97, and FC-13 rose from 88 to 98. Three questions failed:
FC-17 (84), CX-17 (91), and RB-02 (87).

The failures share one classification error. FC-17 inferred a release path
from a possible credit type; CX-17 inferred ECOA reasons from a component
model's explanatory factors; and RB-02 inferred that the absence of human
review meant an automated system could not be judgmental. In each case, the
answer used a feature that the supplied definition did not make controlling.
This is direct final-answer evidence.

Iteration 9 returns to leader iteration 3, keeps map v24, and changes only
revision v25. Its one new general rule applies a defined term only through its
stated elements and forbids classification from another noncontrolling
feature. It contains no question, party, fact, statute, notice, score, or
answer-specific term. The hypothesis is falsified if any answer again bases a
classification on a feature outside the supplied definition, or if the rule
lowers the leader's minimum or creates a new material error.

## Resources

24 calls; zero quality retries; 415,466 judge CLI tokens; 1247.122 seconds summed recorded latency. Candidate token counts and monetary cost were not reported.
