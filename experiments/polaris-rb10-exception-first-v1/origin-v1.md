# Polaris RB-10 Exception-First Verifier — Origin

Status: **authorized for design and execution**

## Decision at stake

Decide whether one narrow verifier instruction should replace the ordinary
verifier instruction for Polaris VALL experiments after it failed to repair a
critical RB-10 age-scoring error.

## Discussion summary

The completed 20-matter Polaris comparison found VALL better than Raw on 19 of
20 matters. RB-10 remained wrong. The candidate packet contained the needed
authority, but the verifier invented a categorical ban on adverse age scoring
and wrongly conditioned the age-62 bonus. The final revision preserved both
errors. `results-v1.md` in `polaris-vall-regb-v1` proposed this six-answer
mechanism probe. On 2026-08-20, the user directed AltBench to run it.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| Polaris Raw RB-10 | Raw breached the same age-scoring guard. | Exact stored answer and blind score. | No AltBench packet. |
| Polaris VALL RB-10 | VALL improved 55.90 to 62.90 but still breached the guard. | Matched draft, complete source packet, stored ledger and final answer. | One candidate and judge sample. |
| Source review | All 8 RB-10 items and the guard map to exact candidate-visible authority. | Two passed parent material reviews and exact hashes. | One synthetic matter. |
| Failure trace | The verifier created the false categorical rule and the revision copied it. | Direct intermediate-to-final evidence. | Does not prove a generic prompt remedy. |

## Unresolved question

Will requiring the verifier to identify applicable permissions and exceptions
before stating a prohibition consistently prevent the RB-10 categorical error
without losing another required item?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Another 20-matter VALL run | Too broad for one known failure and would spend many calls without isolating the mechanism. |
| Add the private RB-10 answer key to the prompt | Would leak evaluator controls and test memorization, not legal reasoning. |
| Build routing or application logic | The failure is inside the verifier's legal application, not packet selection or UI integration. |
| Change the revision prompt too | Would change two mechanisms and prevent attribution to the verifier instruction. |
