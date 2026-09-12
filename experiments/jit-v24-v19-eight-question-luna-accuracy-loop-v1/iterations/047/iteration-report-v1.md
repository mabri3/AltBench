# Iteration 47 Report

Status: **fail**

Parent iteration: `31`

| Question | Accuracy | Aggregate | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| FC-18 | 99 | 99.300 | 100 | 99 | 100 | 98 |
| FC-13 | 92 | 92.600 | 91 | 94 | 97 | 89 |
| FC-17 | 92 | 94.050 | 94 | 96 | 97 | 92 |
| CX-17 | 86 | 91.600 | 94 | 92 | 96 | 95 |
| W1C-DENIAL | 99 | 98.700 | 99 | 98 | 99 | 98 |
| W1C-COUNTEROFFER | 92 | 91.950 | 87 | 95 | 94 | 95 |
| RB-02 | 94 | 94.700 | 98 | 97 | 90 | 91 |
| FCRA-AN-01 | 97 | 97.350 | 97 | 98 | 98 | 97 |

Minimum accuracy: **86**. Mean accuracy: **93.875**. Mean aggregate: **95.031**.

## Material findings

- **FC-13:** The statement that "The supplied authority does not provide the exact future deadline calculation" is incorrect. The supplied provisions establish the incorporated initial 30-day period, a conditional extension of no more than 15 additional days, and the circumstances in which extension is unavailable.; The answer does not clearly and expressly apply the 30-day period and conditional extension rules to the furnisher's direct-dispute investigation.; The proposed support script controls do not expressly say that support must explain all required notice contents, including reasonably required supporting documentation or other information.
- **FC-17:** The answer does not expressly state that retaining evidence of the completed contact and confirmation is a recommended control, not a recordkeeping duty imposed by the supplied statute.
- **CX-17:** The answer treats the lower score’s principal scored factors as the required ECOA reasons without adequately establishing that those third-party score factors are the creditor’s actual principal reasons under a compliant reason-selection method.; It does not clearly state that the supplied facts and authority leave unresolved the exact compliant ECOA reason wording for this third-party-score cutoff and that product design must resolve that gap before selecting the reason text.
- **W1C-COUNTEROFFER:** The statement that §1002.2(c)(2)(i) supplies an independent Regulation B exclusion is questionable because that provision concerns an expressly agreed change in the terms of an existing account; the accepted application counteroffer is properly resolved under §1002.2(c)(1)(i).; The statement that a risk-based-pricing notice “must be” written or electronic misstates §1022.73(b), which also permits oral delivery. Written or electronic delivery remains a compliant and prudent product choice.; No express analysis of §1022.74(a) or statement that the requested-specific-terms exception fails because both the amount and APR changed.; The Regulation V content summary does not expressly include every required statement about the credit score and encouragement to verify the consumer report’s accuracy.
- **FCRA-AN-01:** The preservation control does not expressly require a record of who or what accessed or obtained the Experian report, such as an access event or access log.

## Diagnosis and next hypothesis

The controlled repeat was weaker than iteration 45. CX-17 again treated
component score factors as the answer to a separate reason duty. Inspection of
iteration 46 showed why map v33 failed: it said components were not
independently used, but then inferred that the lower model's components were
the required reasons anyway.

Iteration 48 refines that single general rule. Map v34 says that, when the
authority does not define how an aggregate output translates into reasons for
a separate duty, the exact translation must remain unresolved and components
must not fill the gap. Revision v24 remains fixed.

## Resources

24 calls; zero quality retries; 389,530 judge CLI tokens; 1206.900 seconds summed recorded latency. Candidate token counts and monetary cost were not reported.
