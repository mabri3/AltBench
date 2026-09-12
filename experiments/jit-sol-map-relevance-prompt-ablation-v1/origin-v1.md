# Sol High Graph-Relevance Prompt Ablation — Origin

Status: **ready for no-call preflight**

## Decision at stake

Whether the graph instructions, rather than only graph-model capability, are a
material cause of the remaining Sol High map errors before Luna Medium writes
the final answer.

## Discussion summary

The user asked whether a stronger graph creator would help. The completed
`jit-sol-map-luna-final-adherence-v1` probe found that fresh Sol High maps plus
Luna Medium finals improved strict mean legal accuracy by 10.8 points and
aggregate by 7.5 points over stored Luna maps. It also found one treatment-
caused counteroffer error: Sol introduced an unresolved Regulation V coverage
caveat and Luna preserved it. Four of six Sol-map finals had only partial map
adherence.

The next diagnosis found that the historical graph prompts had accumulated
matter-specific repair rules. Some prompts required every definition,
alternative, and exception to become a branch and also asked for a source
scan. That can conflict with the instruction not to add a branch merely to
mention a source. The FC-18 prompts also contained an unrelated external-
aggregate-output rule. The user then authorized fixing the graph instructions,
regenerating the graphs with Sol High, and sending them to Luna Medium for
scored analysis.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| Sol-map/Luna-final ablation | Sol maps improved all six pairs, but one Sol map added an irrelevant unresolved coverage caveat. | Controlled model-stage probe | Used stored Luna maps as control and did not vary the graph prompt. |
| Historical prompt inspection | Graph instructions accumulated broad and matter-specific repair rules with internal tension. | Direct artifact observation | Does not show that a rewrite improves answers. |

## Unresolved question

Does a compact present-decision relevance rule improve fresh Sol High maps and
their Luna Medium finals when compared with fresh Sol High maps made from the
current instructions in the same run window?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Reuse the prior Sol maps as control | Faster, but model-sample and execution-window differences would remain confounded with the prompt change. |
| Add one more exception instruction | It would preserve the accumulated prompt and worsen the duplicate-rule problem identified by the construction review. |
| Build a router now | The present error occurs inside an already selected map task. This smaller prompt ablation tests the point of failure first. |
