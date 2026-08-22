# Oracle Packet Candidate Repeat Stability — Origin

Status: **frozen; not run**

## Decision at stake

Determine whether the packet-by-rule-pattern result on RB-21 through RB-25 is
stable across fresh candidate generation, or whether the close packet ranks
mainly reflect one generated answer per cell.

## Discussion summary

On 2026-08-19, the completed stability replication found that VALL led the Sol
Medium scores, VC led a same-family Sol High check, and VR was second under
both. Four of five matter winners were the same under both judges. VRP did not
repeat as the generic winner. The largest unresolved cause was candidate
generation noise because every model-question-arm cell had one answer.

The user authorized the proposed candidate-repeat test. The user also directed
that the experiment use only one Sol Medium judge. The stated reason is that a
second judge from the same model family does not justify its token use.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| `oracle-vrp-stability-replication-v1` | Four of five matter winners repeated across Medium and High judges. | Supports packet-by-rule-pattern interaction. | One candidate answer per cell. |
| Same experiment | Pooled leader changed from VALL to VC; all arm intervals were broad. | Supports a close field. | Same judge family and different effort. |
| Two equal six-arm runs | VRP led VALL by only 0.030 across 20 Sol Medium cells. | Shows no clear generic leader. | Different matter sets; still one realization per cell. |
| Material gate | All 40 items and five guards had exact candidate-visible CFPB text. | Rules out missing authority as the main shared cause. | Does not force the final answer to retain every rule. |

## Unresolved question

Do the same packet and matter winners recur when Luna and Gemini each produce
two fresh independent drafts, ledgers, and final answers for every cell?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| New questions | They test generalization, not whether the prior ranks are stable under candidate resampling. |
| Packet routing | It assumes stable matter-specific winners before that stability is known. |
| Another same-family judge | The user excluded it. Candidate variance is the named factor. |
| New or optimized aids | This would change the treatment and confound the stability test. |
