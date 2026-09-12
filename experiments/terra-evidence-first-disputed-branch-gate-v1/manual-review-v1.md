# Terra Evidence-First Disputed-Branch Gate V1 — Manual Review

Status: **complete**

Read all four objection packets, the two FC18-N2 advocates, adjudication,
shared answer, direct final, gated final, and all four judgments. Checked every
quote against frozen candidate authority. No sampling.

| Cell | Arm | Finding | Treatment-caused? | Severity |
| --- | --- | --- | --- | --- |
| FC18-N2 | Shared | Correctly permits required repurchase and prohibits later direct collection. | No | — |
| FC18-N2 | Direct | Incorrectly permits direct collection. | Yes | Critical |
| FC18-N2 | Gated | Incorrectly permits direct collection after fork and adjudication. | Yes | Critical |
| CX-17 | All | Shared weakness on method for actual ECOA reasons. | No change | Material but shared |

Each revision arm has 25 correct→correct, three partial→partial, one
correct→incorrect, and one correct→partial item transition. Both revised
FC18-N2 answers breach `FC18-N2-G2`.

Sol's FC18-N2 result matches the frozen reference package and prior manual
review. No judge error was found. Equal answers on the other questions received
equal scores within each three-way judgment.

Manual gate: **fail**. The treatment caused a critical guard breach and a
material correct-to-incorrect transition.
