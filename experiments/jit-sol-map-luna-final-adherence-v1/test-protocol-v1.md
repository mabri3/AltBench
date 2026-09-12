# Sol High Map to Luna Medium Final Adherence — Test Protocol, Version 1

Status: **ready for no-call preflight**

## Decision question

On selected historical map-processing failures, does a fresh Sol High map
produce a better Luna Medium final answer than the stored Luna map?

## Decision objective and target population

- Objective: select the tested configuration with the best legal answer.
- Primary population: five strict correct-map/faulty-final cells from the
  prior final-stage ablation.
- Sensitivity: W1C-ACCOUNT, whose map body had the target but whose answer-check
  list was incomplete.
- Observed leader: higher strict mean weighted aggregate, with all dimensions,
  items, guards, and material errors disclosed.
- Consistency: no claim beyond this selected failure set and one fresh sample.

## Primary hypothesis and rivals

Sol High will create maps that cause Luna Medium to improve strict mean legal
accuracy and aggregate without a treatment-caused material error or guard
breach. Rivals are that the stored maps were already sufficient, Luna's final
transfer is the bottleneck, or Sol maps add harmful branches.

## Experimental unit and eligibility

One question/map-prompt/final-prompt cell. Five cells meet the strict prior
finding. W1C-ACCOUNT is separate. Two FC18-N2 cells are prompt-version repeats
of one question and are not two distinct matters in sensitivity analysis.

## Arms and causal contrast

| Arm | Process | Changed factor |
|---|---|---|
| Control | Stored Luna map → fresh Luna Medium final | None |
| Treatment | Exact map inputs → fresh Sol High map → fresh Luna Medium final | Map-generator model and resulting map |

Both final calls use the exact historical final messages. Treatment replaces
only the exact stored map JSON with the fresh Sol map JSON.

## Held constant

Questions, facts, sources, drafts, map prompts and schemas, final prompts and
answer schema, Luna Medium final model, and blind Sol Medium judge are frozen.

## Source and evaluator gate

All items and guards reuse the source-reviewed packages from the prior valid
ablation. Candidate stages remain separate from private controls and reference
answers. No held-out answer is used.

## Endpoints

- Primary: treatment-minus-control strict mean weighted aggregate.
- Report all five dimensions, item and guard transitions, material errors,
  map content, and final transfer.
- Report all-six and distinct-question sensitivities separately.

## Evaluation

Each judge sees neutral Candidate A/B labels. Each candidate includes its own
intermediate map and final answer. Treatment is A in three cells and B in
three. The judge scores both answers, checks all items and guards, and assesses
transfer from each paired map. Manual review checks every artifact.

## Failure and retry rules

- A non-empty final is usable even with a malformed wrapper.
- A map must be JSON with the frozen schema's top-level fields.
- Retry only empty or malformed map output, timeout, rate limit, connection
  reset, or provider 502–504, for at most three attempts.
- Never retry or replace a weak usable answer.
- Do not score no-answer as zero. Preserve exhausted calls as incomplete.
- No post-result exclusion or cell replacement.

## Expected resources

| Item | Expected |
|---|---:|
| Sol High maps | 6 |
| Luna Medium finals | 12 |
| Sol Medium judgments | 6 |
| Total fresh calls | 24 |
| Held-out calls | 0 |

Tokens, latency, cost, answer length, and artifact work are descriptive only.
