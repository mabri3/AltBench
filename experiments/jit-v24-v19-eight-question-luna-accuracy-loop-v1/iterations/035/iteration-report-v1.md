# Iteration 35 Report

Status: **fail**

Parent iteration: `3`

| Question | Accuracy | Aggregate | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| FC-18 | 98 | 98.400 | 100 | 97 | 100 | 96 |
| FC-13 | 97 | 96.050 | 95 | 96 | 98 | 93 |
| FC-17 | 96 | 96.200 | 96 | 98 | 96 | 94 |
| CX-17 | 82 | 87.100 | 94 | 84 | 90 | 87 |
| W1C-DENIAL | 99 | 99.050 | 100 | 98 | 99 | 99 |
| W1C-COUNTEROFFER | 84 | 89.700 | 96 | 86 | 94 | 92 |
| RB-02 | 93 | 92.300 | 92 | 94 | 92 | 88 |
| FCRA-AN-01 | 99 | 98.400 | 98 | 99 | 98 | 97 |

Minimum accuracy: **82**. Mean accuracy: **93.500**. Mean aggregate: **94.650**.

## Material findings

- **FC-13:** The proposed support script does not expressly list the identifying, disputed-information, basis, and reasonably required supporting-information requirements, although the answer explains them elsewhere.
- **FC-17:** The candidate does not expressly state that recording evidence of the completed contact and confirmation is a recommended operational control, not a statutory recordkeeping duty.
- **CX-17:** The answer risks treating the lower bureau score’s underlying factors as the required ECOA principal reasons. The packet requires product to resolve that notice-design issue and forbids automatic substitution of FCRA key factors.; It does not expressly say that the inquiry-factor exception can result in up to five disclosed score factors.
- **W1C-COUNTEROFFER:** The opening product instruction incorrectly presents a section 615(a) notice and a Regulation V risk-based-pricing notice as alternatives. Section 615(a) applies and must be satisfied. Under 15 U.S.C. § 1681m(h)(4), a risk-based-pricing notice cannot satisfy that duty. The correct sequence is to provide the mandatory section 615(a) notice; that notice then invokes the Regulation V exception in 12 C.F.R. § 1022.74(b).; The answer does not clearly state that the substitution works only one way: a compliant section 615(a) notice removes the separate Regulation V notice duty, but a Regulation V notice cannot replace section 615(a).
- **RB-02:** The answer does not expressly state that stopping at the cash-flow stage does not remove the Regulation B notice duty.; The prohibited-reason list does not expressly mention vendor or generic data-source labels.
- **FCRA-AN-01:** The preservation controls do not clearly identify the report-access event or access audit record as a separate artifact.

## Diagnosis and next hypothesis

The third leader-treatment replication produced four passing tasks but did not
improve the leader. CX-17, the counteroffer, and RB-02 remained below 95.
Iteration 31 remains the leader.

Iteration 36 branches from iteration 31. Revision v42 retains map-conflict
reconstruction and adds one nonoperative-branch omission rule. Map v24 remains
unchanged.

## Resources

24 calls; zero quality retries; 386,389 judge CLI tokens; 1149.064 seconds summed recorded latency. Candidate token counts and monetary cost were not reported.
