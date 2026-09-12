# CX-17 Derived-Neighbor Prompt Loop — Origin

Status: **ready for corpus-build preflight**

## Decision at stake

Whether a prompt trained on one recurring CX-17 reasoning pattern can meet a
strict legal-accuracy and material-error gate on the seed and materially
different neighbors, before any routing mechanism is built.

## Discussion summary

The eight-question JIT loop repeatedly repaired one question while damaging
another. CX-17 was the clearest repeated failure: the candidate often treated
FCRA score factors as the creditor's separate ECOA denial reasons. The user
proposed mining prior prompt leaders, generating near neighbors, and training
one question-family prompt before testing routing.

On 2026-08-23 the user authorized the skill and methodology changes and this
bounded run. The user clarified that prompt history must be optional, the
candidate graph/compiler model and grading model are different inputs, and a
stop rule can select any frozen measure. The default remains legal accuracy
at least 95 with at most 100 iterations.

Only the original seed can receive the manual Opus package review in this
process. Generated neighbors therefore remain experimental coverage probes.
No lawyer has reviewed their facts, reference answers, or candidate answers.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| Eight-question prompt loop, iterations 1-52 | CX-17 ranged from 72 to 97 and repeatedly copied or derived ECOA reasons from score-model factors. | Repeated stored evidence. | Prompt configurations and questions changed adaptively; most versions ran once. |
| Iterations 50-51, map v36 plus revision v24 | CX-17 scored 96 and 94. | Two exact-configuration samples. | The other seven questions were unstable; no neighbor transfer test. |
| CX-17 v3 source package | Complete source packet, nine items, three guards, and independent source rereview passed. | Frozen source and control evidence. | No current-format Opus package review or lawyer review. |

## Unresolved question

Can a general prompt rule preserve separate legal output roles across changed
facts, rather than merely reproduce the stored CX-17 answer?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Build a router now | Routing cannot help if the selected specialist prompt does not transfer. |
| Continue the eight-question loop | Cross-question interference is the observed problem; it does not isolate the CX-17 reasoning pattern. |
| Write one permanent CX-17 answer prompt | That would test memorization, not a reusable reasoning behavior. |
| Require manual Opus review for every generated neighbor | The user cannot automate that step. This probe records the lower evidence status instead of claiming evaluator readiness. |
