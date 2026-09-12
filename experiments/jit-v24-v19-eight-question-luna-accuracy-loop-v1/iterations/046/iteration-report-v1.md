# Iteration 46 Report

Status: **fail**

Parent iteration: `45`

| Question | Accuracy | Aggregate | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| FC-18 | 99 | 99.150 | 100 | 99 | 99 | 98 |
| FC-13 | 94 | 96.100 | 98 | 96 | 98 | 95 |
| FC-17 | 92 | 94.600 | 96 | 95 | 98 | 93 |
| CX-17 | 86 | 88.300 | 92 | 91 | 84 | 87 |
| W1C-DENIAL | 98 | 98.100 | 99 | 97 | 99 | 97 |
| W1C-COUNTEROFFER | 94 | 94.250 | 95 | 96 | 92 | 93 |
| RB-02 | 94 | 94.900 | 94 | 97 | 96 | 94 |
| FCRA-AN-01 | 90 | 91.500 | 94 | 96 | 82 | 95 |

Minimum accuracy: **86**. Mean accuracy: **93.375**. Mean aggregate: **94.612**.

## Material findings

- **FC-13:** The answer unnecessarily treats it as unresolved whether the support chat might be a qualifying address shown on the consumer report. Under the required fixed-fact application, the present chat was not submitted to any qualifying address.
- **FC-17:** The answer does not expressly say that recording evidence is a recommended operational control and not a statutory recordkeeping duty.; The answer does not give an unqualified coverage conclusion under the fixed facts.
- **CX-17:** The ECOA guidance is incomplete for a denial caused by applying the creditor’s cutoff to a third-party bureau score. Saying to use or map the lower model’s scored factors does not itself identify a compliant method for selecting the creditor’s actual principal reasons and could invite a mechanical copy of FCRA key factors.; It does not expressly state that the inquiry-factor exception can result in up to five disclosed FCRA factors.; It does not fully describe the product or legal analysis needed to resolve the ECOA reason wording for this third-party-score cutoff.
- **W1C-COUNTEROFFER:** The citation to 15 U.S.C. § 1681a(k)(1)(A)(iv) is incorrect. The independent consumer-application adverse-action branch is § 1681a(k)(1)(B)(iv).; The statement that the facts may not establish that the counteroffer communication contained the required Regulation B action-taken information implies a prescribed content requirement that the supplied authority does not establish for approval or an accepted counteroffer.; The record controls do not expressly preserve the comparison population, benchmark data, methodology, and calculation showing that 28.99% APR was materially less favorable than terms available to a substantial proportion of consumers.
- **RB-02:** The answer does not expressly state that a vendor name or data-source label cannot replace the actual principal denial reasons.
- **FCRA-AN-01:** The answer twice cites the wrong statutory subsection. The score content is in FCRA § 609(f)(1)(B)–(E), not § 609(g)(1)(B)–(E), and the enquiries exception is in § 609(f)(9), not § 609(g)(9).; It does not clearly say that the fixed facts fit the specific § 1681b(a)(3)(A) credit-transaction permissible-purpose branch.; The preservation control does not clearly require retention of the actual Experian report and a record of report access, including who or what accessed or obtained it.

## Diagnosis and next hypothesis

Map v33 moved CX-17 from 82 to 86, but it caused smaller regressions across
FC-13, FC-17, the counteroffer, RB-02, and FCRA-AN-01. It tied the best minimum
without improving iteration 31 or iteration 45's mean. The added aggregate-
output rule is rejected.

Iteration 47 is a controlled repeat of iteration 45's strongest recent pair:
map v27 plus revision v24. The comparison parent is iteration 31 so the
protocol still observes one prompt change.

## Resources

24 calls; zero quality retries; 428,983 judge CLI tokens; 1178.191 seconds summed recorded latency. Candidate token counts and monetary cost were not reported.
