# Iteration 28 Report

Status: **fail**

Parent iteration: `3`

| Question | Accuracy | Aggregate | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| FC-18 | 99 | 98.950 | 100 | 98 | 99 | 98 |
| FC-13 | 97 | 95.600 | 94 | 96 | 98 | 91 |
| FC-17 | 84 | 88.400 | 88 | 91 | 94 | 89 |
| CX-17 | 92 | 92.700 | 94 | 89 | 96 | 94 |
| W1C-DENIAL | 99 | 99.200 | 99 | 100 | 99 | 99 |
| W1C-COUNTEROFFER | 96 | 95.850 | 94 | 97 | 97 | 96 |
| RB-02 | 88 | 92.100 | 96 | 94 | 94 | 88 |
| FCRA-AN-01 | 92 | 92.550 | 95 | 95 | 84 | 96 |

Minimum accuracy: **84**. Mean accuracy: **93.375**. Mean aggregate: **94.419**.

## Material findings

- **FC-13:** The answer does not expressly explain that, after CRA notice, the furnisher must investigate, review the relevant CRA-supplied information, report results to the CRA, report inaccuracies or incompleteness to other nationwide CRAs that received the information, and modify, delete, or block information when required under 15 U.S.C. § 1681s-2(b).
- **FC-17:** The answer makes the decision conditional on whether the credit is an open-end credit plan, contrary to the required treatment of the fixed proposed credit as covered by the valid extended alert.; The instruction to record specified evidence is not identified as a recommended operational control and can be mistaken for a statutory duty.; No express statement that evidence retention is recommended rather than required by § 1681c-1(h)(2)(B).
- **CX-17:** The answer does not clearly explain the notice-design gap: the supplied authority does not establish the exact ECOA reason wording for a denial based only on a third-party bureau-score cutoff, so the creditor must establish a compliant method for identifying its actual principal reason or reasons.; The answer does not state as clearly as it should that lower-score FCRA key factors must not be copied automatically into the ECOA reasons section.
- **W1C-COUNTEROFFER:** The Regulation V content summary omits the statements required by 12 C.F.R. § 1022.73(a)(1)(ix)(A): a credit score uses consumer-report information, the score was used to set the offered terms, and the score can change with the consumer’s credit history.
- **RB-02:** The answer should have stated more directly that early stopping at the cash-flow stage does not remove the adverse-action notice duty.; It does not clearly separate the minimum records required by § 1002.12 from additional prudent product and audit records.
- **FCRA-AN-01:** The answer repeatedly calls the credit-score disclosure provisions §609(g). The supplied statute places the relevant provisions in §609(f): §1681g(f)(1)(B)–(E), §1681g(f)(1)(C), and §1681g(f)(9).; The statement that “report and score use independently trigger the adverse-action duties” is imprecise. Section 615(a) is triggered because adverse action was based in whole or in part on information in a consumer report; use of the score adds the score-disclosure duty under §615(a)(2).; The preservation controls do not expressly require retention of the permissible-purpose certification and report-access or retrieval logs.

## Diagnosis and next hypothesis

Map v32 repaired the counteroffer and moved CX-17 to 92, but it caused FC-17,
RB-02, and FCRA-AN-01 to fall below 95. Its minimum tied the leader at 84, but
its mean accuracy was lower. Iteration 3 remains the leader.

Iteration 29 returns to leader iteration 3. Revision v38 adds one general rule:
label every product control or record beyond the express legal minimum as a
recommendation and keep it separate from mandatory requirements. Map v24 is
unchanged.

## Resources

24 calls; zero quality retries; 369,648 judge CLI tokens; 1092.766 seconds summed recorded latency. Candidate token counts and monetary cost were not reported.
