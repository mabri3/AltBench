# W1C Counteroffer N4 Oracle V-ALL Luna Medium Adaptive Loop — Protocol v1

Status: **frozen for execution**

## Decision question

On frozen `W1CCOUNTEROFFER-N4`, does the exact Oracle V-ALL packet improve absolute legal-answer quality when Luna Medium uses the same adaptive plan-and-work loop?

## Unit and contrast

One treatment unit is one fresh Luna Medium loop and final answer. It is blind-paired with the frozen official-authority adaptive answer from `w1c-counteroffer-n4-adaptive-counterargument-loop-v1`.

| Arm | Process | Candidate packet |
|---|---|---|
| Stored control | Luna Medium adaptive loop, 6–20 iterations | Frozen official-authority oracle packet |
| Fresh treatment | Same model, effort, loop prompt, schema, bounds, question, and core prompt | Exact frozen Oracle V-ALL packet |

No verifier, revision prompt, prior draft, private reference, or judge content enters the treatment. The stored control is not regenerated. This is a one-sample packet-content probe, not stability evidence.

## Hypotheses and rivals

| Hypothesis | Supporting result | Falsifying result |
|---|---|---|
| V-ALL helps an adaptive loop find and transfer the independent FCRA branch | Treatment improves coverage and I04/G02 without new material error | Treatment still omits or misstates that branch |
| V-ALL distracts or anchors the loop | Treatment repeats the fixed V-ALL wrong-branch pattern or loses accuracy | Treatment preserves correct branch selection |
| Score change is judge-context variation | Item findings do not support the paired aggregate difference | Paired item and final-text differences explain it |

## Endpoint and evaluation

Sol Medium receives both answers under neutral labels and scores each independently using the same complete evaluator authority, private reference, eight items, four guards, rubric, and weights. Report absolute aggregate and five dimensions first; then items, guards, errors, paired treatment-minus-control change, loop trace, and resources. Main-agent review checks all artifacts.

## Completion and retry rules

The adaptive loop has at least 6 and at most 20 calls. It may finish from iteration 6. At iteration 20 the host requests a best-effort final. A non-empty schema-valid state is usable. Retry only empty, malformed, or transient failed output, up to three attempts per iteration. Never replace a weak usable answer. A missing final is a technical no-answer, not a score of zero.

Expected calls: 6–20 treatment calls and one judge call. Runtime, tokens, latency, cost, and answer length have no quality-selection weight.

## Scope

Authorized: treatment calls, paired Sol Medium judgment, analysis, manual review, and experiment/control-plane records. Excluded: application changes, live research, prompt promotion, commits, pushes, deployment, and generalization beyond this one question and sample.
