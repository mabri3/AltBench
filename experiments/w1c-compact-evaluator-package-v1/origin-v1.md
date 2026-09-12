# Wave 1C Compact Evaluator Package Judge Test — Origin

Status: **complete before freeze**

## Decision at stake

Should later AltBench benchmark runs replace repeated full-authority Sol
judging with a compact, frozen, private evaluator package for already prepared
questions? If so, should that package include a prose reference answer?

## Discussion summary

On 2026-08-22, the user asked whether AltBench could create a model answer once
and have an AI compare later answers against it. The goal is more intelligent
and consistent judging with fewer repeated tokens. The proposed correction was
to use a structured answer key as the primary truth and a prose reference as
an optional example, because one model answer can freeze an error or reward
similar wording. The user then authorized this test on the four established
Wave 1C answerable-now questions, requested a representative sample instead of
all prior runs, and required a Sol High agent to build the evaluator package.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| `jit-v6-v17-answerable-rest-replication-v1` | The same stored answers changed scores when placed in a new six-answer judge context. | Direct same-answer evidence. | It did not isolate source context from candidate-set context. |
| `oracle-vrp-stability-replication-v1` | Sol Medium and Sol High selected different pooled leaders while agreeing on four of five matter winners. | Fresh second-judge evidence. | Different effort is not a compact-key test. |
| `focused-rules-matched-budget-transfer-v1` | Sol and Opus tracked cell effects but used materially different raw score scales. | Independent model-family review. | It used a different question set and pairwise design. |
| `jit-luna-four-question-full-clean-context-v1` | Manual review found a material notice-substitution error missed by Sol. | Direct evaluator false-negative evidence. | One stored candidate set. |
| Existing Wave 1C judge packets | Private required items and critical guards already reduce open-ended judging. | Direct design continuity. | Full authority is still reread in every judgment. |

## Unresolved question

Can a compact key preserve legally material judgments and stable candidate
ordering on representative stored answers while materially reducing prompt
size? Does adding the reference answer help, harm, or merely add tokens?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Use one prose model answer as the sole oracle. | It can freeze an error and penalize valid alternative wording. |
| Change to a cheaper judge immediately. | That would confound package quality with judge capability. |
| Rejudge every historical answer. | The user requested a representative sample, and it would add cost without improving the causal contrast. |
| Treat the full-authority judge as unquestioned truth. | Prior manual review found judge errors; disagreements require source review. |
