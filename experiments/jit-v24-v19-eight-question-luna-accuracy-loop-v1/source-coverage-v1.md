# JIT v24/v19 eight-question Luna accuracy loop — Source Coverage

Status: **pass; inherited exact packages revalidated before calls**

## Coverage

| Matter | Required items | Guards | Candidate-visible authority | Parent gate |
|---|---:|---:|---|---|
| FC-18 | 7 | 3 | Complete selected §§ 1681c-2, 1681m, and 1681s-2 | Final v3 independent review passed |
| FC-13 | 9 | 3 | Complete selected § 1022.43 and §§ 1681i and 1681s-2 | Final v3 independent review passed |
| FC-17 | 5 | 2 | Complete selected § 1681c-1 | Final v3 independent review passed |
| CX-17 | 9 | 3 | Complete selected § 1002.9 and interpretations, §§ 1681g and 1681m | Final v3 independent review passed |
| W1C-DENIAL | 7 | 4 | Complete 13-section full-clean bundle | Prior full-clean source gate passed |
| W1C-COUNTEROFFER | 6 | 4 | Same complete 13-section full-clean bundle | Prior full-clean source gate passed |
| RB-02 | 8 | 2 | Same complete 13-section full-clean bundle | Prior full-clean source gate passed |
| FCRA-AN-01 | 9 | 4 | Same complete 13-section full-clean bundle | Prior full-clean source gate passed |
| **Total** | **60** | **25** | Exact frozen parent packets | **Pass** |

The new loop changes no legal item, guard, question, fact, clean source, or
packet. The no-call preflight rehashes every parent artifact and checks that
private item and guard text is absent from candidate inputs.

## Separation

- Candidate calls receive only the fixed question, facts, stored draft, map
  prompt, revision prompt, and candidate-visible clean authority.
- Candidate calls do not receive required items, guards, oracle selections,
  prior final answers, or judge output.
- Sol receives the frozen clean authority and private controls only after the
  candidate final is frozen.

This record does not claim complete coverage of either law. It covers only the
60 fixed propositions and 25 fixed guards in this experiment.
