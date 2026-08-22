---
name: prompt-training-loop
description: Run a bounded, prompt-only AltBench training experiment. Use when the user asks to improve one or more candidate prompts through repeated experiment-and-evaluation loops for a named model and effort, until a score threshold is met or an iteration limit is reached. Diagnose each lower score, state a hypothesis, version each changed prompt, make one small general rule change at a time, reject question-specific overfitting, and report every iteration's scores.
---

# Prompt Training Loop

Use this skill only in the AltBench repository. Use `$run-altbench-experiment`
for the experiment record, preflight, execution, score analysis, and updates to
the repository control plane.

## Inputs and authorization

Require these inputs:

- experiment or frozen experiment inputs;
- evaluation definition and score field;
- candidate provider, model, and effort (`default` only when the model has no
  supported effort control);
- threshold;
- positive integer iteration limit; and
- exact prompt files that may change.

Treat an explicit request to run this skill with all inputs as authorization
for the bounded prompt-only loop. If an input is missing or ambiguous, inspect
the named experiment and its frozen records first. If it still cannot be
resolved safely, ask one question. Do not start model calls before that answer.

Do not change the question, facts, sources, evaluator, private checks, model,
effort, schemas, code, configuration, call schedule, or stop rule. Do not run
this skill against a completed protocol unless the user explicitly authorizes a
new version of that protocol.

## Establish the experiment

1. Read `AGENTS.md`, `current.md`, `contextmap.md`, the relevant
   `decisions.md` entries, `experiments/experiment_methodolgies.md`, and the
   nearest prior experiment artifacts. Read the root-cause reference from
   `$run-altbench-experiment` before diagnosing a result.
2. Create a new experiment record, or create a new version inside the named
   experiment. Record the user authorization, frozen inputs, editable prompt
   paths, score field, threshold, iteration limit, and expected calls.
3. Define success before calls. For one evaluated answer, its selected score
   must meet or exceed the threshold. For a test set, every test must meet or
   exceed the threshold in the same iteration. Do not replace this rule with an
   average unless the user explicitly chose an average endpoint.
4. Run the no-call preflight. Hash every frozen input and verify source
   coverage, model availability, evaluator separation, versioned output paths,
   and expected call counts. Stop on a failed preflight.

## Run one iteration

For iteration 1, use the supplied frozen prompt as the baseline. For later
iterations, use the current observed score leader as the baseline.

1. Run the exact experiment for every scheduled test with fresh isolated
   context. Run the exact evaluation after candidate outputs freeze.
2. Record the aggregate, every dimension, the selected score, every test score,
   required-item states, material errors, calls, tokens, latency, and cost.
   Preserve all outputs and failures. A usable lower-scoring answer remains
   valid evidence; never retry or replace it because its score is low.
3. Check the success rule. If it passes, report the iteration and stop. If the
   iteration limit is reached, report the iteration and stop.
4. Diagnose only from stored evidence. Trace the most important loss through
   candidate-visible input, intermediate work when present, final answer, and
   evaluation. Distinguish setup, missing input, issue selection, legal
   application, intermediate-to-final transfer, presentation, and evaluator
   causes. Mark the conclusion as verified, supported, plausible,
   contradicted, or unknown.
5. State one hypothesis for the next iteration. Name the failed behavior, the
   expected general behavior, the smallest proposed prompt rule, and what score
   or required-item observation would weaken the hypothesis.
6. Select the best candidate change: prefer the smallest rule that addresses
   the largest scored loss and can apply to other matters. Change one prompt
   rule, or one tightly connected sentence, in one editable prompt file. Do
   not bundle stylistic rewrites or several unrelated safeguards.
7. Test the proposed wording for overfitting. Reject it if it includes the
   current question's facts, parties, product names, statutes, citations,
   source IDs, answer text, private evaluation items, or an instruction to
   optimize a particular score. Rewrite it as a domain-general reasoning or
   communication behavior, or stop and report that no safe prompt-only change
   is supported.
8. Create a new immutable versioned prompt file. Never overwrite a frozen or
   evaluated prompt. Use the repository's existing version convention, record
   its parent version and a one-sentence change note, hash it, and update the
   next iteration freeze. If the candidate score falls, retain the earlier
   observed leader as the next iteration baseline; preserve the lower-scoring
   version and its diagnosis.

## Report after every loop

After every completed iteration, publish a compact report before beginning the
next one. Include:

| Field | Required content |
|---|---|
| Iteration | Number, prompt version, and parent version |
| Scores | Selected score, aggregate, dimensions, and each test score |
| Score status | Threshold pass/fail for each test and remaining iterations |
| Findings | Required-item changes and material errors |
| Cause | Evidence level and concise root-cause statement |
| Hypothesis | One next-iteration hypothesis and falsifier |
| Prompt change | Exact file, one-sentence general rule, and overfit check result |
| Resources | Calls, tokens, latency, and cost |

At completion, lead with the stop reason and the observed prompt leader. State
the score result without claiming unseen-question, repeated-sample, or
cross-model transfer unless the frozen protocol tested it. Preserve all prompt
versions and append-only experiment artifacts. Update `current.md`, update
`contextmap.md` when the record becomes authoritative, and append a durable
decision to `decisions.md` when the loop stops or parks a treatment.
