# Luna four-question JIT prompt accuracy loop — Manual Review, Version 1

Status: **complete**

## Review coverage

Reviewed all 20 maps, 20 final answers, 20 Sol judgments, five prompt diffs,
and the supplied packets for each judge-reported legal error. No sampling was
used. The judge findings were consistent with the quoted answers and supplied
authority. No judge result was replaced or rescored.

## Material answer findings

| Iteration | Cell | Finding | Origin | Result |
|---:|---|---|---|---|
| 1 | Denial | Adjacent comments were used for different notice and system rules. | Final source selection | Accuracy 94; support 88 |
| 1 | Counteroffer | The final did not state each standard notice item and made the score definition conditional. | Final compression | Accuracy 94; coverage 87 |
| 2 | Counteroffer | An ineffective or withdrawn acceptance branch was added despite fixed acceptance. The enquiry exception was broadened. | Map | Accuracy 89 |
| 3 | Denial | The map reopened the fixed credit-score classification and the fixed actual causes. | Map | Accuracy 94 |
| 4 | Counteroffer | The map kept the duties separate, but the final said either notice could permit consummation. | Revision | Accuracy 78 |
| 5 | All | No material legal error. All questions reached at least 95 accuracy. | Map v8 and revision v19 | Stop rule met |

## Prompt changes

| Iteration | Changed prompt | One generic behavior added |
|---:|---|---|
| 1 | Baseline v6/v17 | None |
| 2 | Revision v18 | Use closest authority; enumerate required content; cut peripheral text first. |
| 3 | Map v7 | Close fixed facts and preserve the exact scope of bounded exceptions. |
| 4 | Map v8 | Accept express fixed classifications and causes unless a conflict changes the result. |
| 5 | Revision v19 | Test every “or” choice; do not make a mandatory action interchangeable with a second duty that it can avoid. |

## Required items and guards

| Iteration | Correct items | Partial items | Incorrect or missing | Guards passed |
|---:|---:|---:|---:|---:|
| 1 | 28 | 2 | 0 | 14/14 |
| 2 | 27 | 3 | 0 | 14/14 |
| 3 | 26 | 4 | 0 | 14/14 |
| 4 | 28 | 2 | 0 | 14/14 |
| 5 | 27 | 3 | 0 | 14/14 |

Iteration 5 partial items were coverage gaps. Counteroffer cited rather than
recited the standard notice fields and omitted some comparison-method records.
FCRA-only omitted some access, purpose, and delivery-channel audit fields.

## Evaluator review

The Sol judgments used only the frozen packets and private controls. All four
iteration 5 guards passed. The counteroffer judge correctly treated the
iteration 4 either-or statement as a material legal error and treated its
removal in iteration 5 as accurate. One iteration 5 denial statement about
oral reasons was imprecise, but Sol reasonably treated it as minor and scored
accuracy 97.

## Manual gate

Pass for the protocol stop rule. Iteration 5 has no judge-reported material
legal error, and all four legal-accuracy scores are at least 95. This is not a
promotion or transfer gate.
