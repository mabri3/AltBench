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
- evaluation definition;
- candidate provider, model, and effort (`default` only when the model has no
  supported effort control);
- grading provider, model, and effort;
- exact prompt files that may change.

Prior prompt-experiment history is optional. When suitable history exists,
audit it and use one or more valid leaders as starting candidates. When no
history exists, start from the supplied base prompt. Never invent history as a
required input.

The candidate identity is the model that creates the tested work product,
including a graph or branch map when the experiment has that stage. The
grading identity is a separate frozen model call. Do not infer one from the
other. A question generator or reference-answer builder is a third role and
may not silently act as candidate or judge.

Freeze a structured stop rule. Unless the user or protocol supplies another
rule, use:

- maximum: 100 completed fresh iterations; and
- a three-run stability window for one exact prompt configuration and one
  exact frozen experiment identity.

Classify each scheduled question in each valid run separately:

- `Green`: legal accuracy is at least 95, there is no material legal error,
  every critical guard passes, and no outcome-determinative required item is
  incorrect.
- `Yellow`: legal accuracy is 90 through 94 and the same safety conditions
  pass.
- `Red`: legal accuracy is below 90, or any material legal error, critical
  guard breach, or incorrect outcome-determinative required item exists.

The default prompt candidate passes adaptive stability only when three valid
unchanged-prompt runs contain no Red result, every scheduled question is Green
at least once, and every other result is Green or Yellow. Do not use an
average, mean, or median to offset a weak question.

Treat fresh unchanged-prompt runs as end-to-end stability samples. Each one
regenerates the candidate work and obtains a fresh judgment, so its variation
combines candidate-answer variation and judge variation. To measure judge
variation alone, rescore byte-identical frozen answers in a separately frozen
evaluator-calibration experiment. Do not substitute judge-only rescoring for
fresh candidate runs or use it to erase a Red candidate answer.

A protocol may select another named score, item state, guard state, error
count, aggregate, or combination. It may also add constraints such as no
material legal error, every critical guard passing, or consecutive passing
iterations. Record every measure, operator, value, quantifier, and repetition
requirement before calls. A positive iteration limit is always required. Do
not add, remove, or relax a constraint after results exist.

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
   experiment. Record the user authorization, frozen inputs, optional history
   or absence of history, editable prompt paths, candidate identity, grading
   identity, structured stop rule, iteration limit, and expected calls.
   Preserve old frozen protocols and their original decisions. Put a later
   threshold reassessment in a new versioned record.
3. Define success before calls. Apply the frozen quantifier and every frozen
   constraint exactly. Do not replace an every-test rule with an average or a
   score rule with an item proxy unless the protocol expressly chose it.
4. When comparable prompt history exists, group it by exact prompt hashes and
   exact frozen identity: question set, facts, sources, candidate and judge
   identities and efforts, schemas, and relevant prompt files. Deduplicate
   exact prompt configurations. Disclose every comparable stored repetition;
   never omit a known Red run. An existing Red disqualifies that candidate
   from passing the new gate but remains diagnostic evidence.
5. Rank historical candidates eligible for retest by: fewest material and
   guard findings, most Green question results, highest minimum legal
   accuracy, then the complete dimension and aggregate profile. Retest every
   eligible historical candidate before creating a new prompt rule. A
   three-run evidence window may reuse up to two comparable stored runs but
   must contain at least one fresh run.
6. Run the no-call preflight. Hash every frozen input and verify source
   coverage, model availability, evaluator separation, versioned output paths,
   and expected call counts. Stop on a failed preflight.

## Run one iteration

For iteration 1, use the supplied frozen prompt as the baseline. For later
iterations, use the strongest supported historical candidate or current
observed leader as the baseline. Retest eligible historical candidates before
creating new prompt rules.

1. Run the exact experiment for every scheduled test with fresh isolated
   context. Run the exact evaluation after candidate outputs freeze.
2. Record the aggregate, every dimension, the selected score, every test score,
   required-item states, material errors, calls, tokens, latency, and cost.
   Preserve all outputs and failures. A usable lower-scoring answer remains
   valid evidence; never retry or replace it because its score is low.
3. Classify every question Green, Yellow, or Red. If any question is Red,
   reject that prompt candidate immediately; do not add repetitions to average
   away the Red. If every result is Green or Yellow and fewer than three valid
   comparable runs exist, report the run and repeat the exact unchanged prompt.
   A Yellow result alone does not justify a prompt change. If three safe runs
   exist and every question was Green at least once, report adaptive stability
   and stop. If three safe runs exist but a question was never Green, diagnose
   that question before changing one rule. Stop at the iteration limit.
4. Diagnose only from stored evidence. Trace the most important Red result, or
   the safe-window question that never became Green, through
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
8. Run a prompt construction review on the exact proposed diff and the full
   resolved prompt. Follow the result-first principles in the
   [OpenAI prompting guide](https://learn.chatgpt.com/docs/prompting). Record
   `pass`, `revise`, or `reject`, with one sentence of evidence for each
   applicable check:
   - state the desired result first;
   - include only useful context;
   - make the required output clear;
   - keep only important boundaries that prevent a real failure;
   - remove conflicting or duplicate instructions;
   - avoid unnecessary process directions when the process is not the tested
     mechanism; and
   - include a proportionate final check for material legal conclusions,
     source support, uncertainty, and the requested practical answer.
   Do not force a rigid template or add unrelated rules to make the review
   pass. Treat this as a construction screen, not another quality score. A
   pass means only that the mutation is safe to test; frozen experiment
   evidence still decides whether to retain it. Keep held-out answers and
   private evaluator material outside the review.
9. Create a new immutable versioned prompt file. Never overwrite a frozen or
   evaluated prompt. Use the repository's existing version convention, record
   its parent version and a one-sentence change note, hash it, and update the
   next iteration freeze. If the candidate score falls, retain the earlier
   observed leader as the next iteration baseline; preserve the lower-scoring
   version and its diagnosis.

## Escalate repeated prompt interference

Treat the default one-rule loop as discrete coordinate search. An LLM may
propose a general prompt mutation, but frozen scores, item states, guards, and
manual findings select the winner. Do not let the proposer grade its own
change or choose the leader without the frozen evaluation.

When repeated rule changes repair one scheduled question but regress another,
record cross-question interference instead of indefinitely enlarging one
universal prompt. Stop the affected prompt-only version and propose the
smallest new controlled protocol that can distinguish:

- a small universal reasoning core;
- a process or rule-family router;
- separate process-specific translators; and
- a final answer-transfer check.

A separately authorized protocol may compare a small population of general
prompt mutations with a predeclared equal-budget or successive-halving
schedule. Keep proposal separate from selection, version every component and
combination, and preserve an unchanged control. Do not tune model weights from
`experimental_coverage_only` questions or other unreviewed answer keys. Weight
training requires a sufficiently large lawyer-reviewed corpus and frozen
training, validation, and final-test splits.

## Generated neighbor sets

When the test set comes from `build-neighbor-question-set`:

- require a source-validated seed and a frozen derivation manifest;
- keep training, negative-control, and held-out roles explicit;
- permit adaptive changes only from training and negative-control results;
- do not run or expose held-out answers, scores, items, guards, or reference
  answers until the adaptive prompt is frozen;
- if a held-out result changes the prompt, create a new experiment version and
  relabel that question as training;
- preserve `experimental_coverage_only` on derived questions that lack manual
  evaluator-package and lawyer review; and
- state that such a run tests process transfer, not production legal validity.

The prompt may contain only a general reasoning behavior. Reject changes that
copy a derived question's facts, expected branch, reference wording, private
items, guards, or score rationale.

## Report after every loop

After every completed iteration, publish a compact report before beginning the
next one. Include:

| Field | Required content |
|---|---|
| Iteration | Number, prompt version, parent version, and exact prompt hashes |
| Evidence window | Comparable stored runs counted and fresh runs added |
| Scores | Selected score, aggregate, dimensions, and each test score |
| Score status | Green, Yellow, or Red for each question and remaining iterations |
| Findings | Material errors, outcome-determinative item states, and guard results |
| Cause | Evidence level and concise root-cause statement |
| Hypothesis | One next-iteration hypothesis and falsifier |
| Prompt change | Exact file, one-sentence general rule, overfit check, and prompt construction review result |
| Resources | Calls, tokens, latency, and cost |

The score report must use one row per scheduled question. Show these columns
for every row: legal accuracy, material issue coverage, practical usefulness
and actionability, source support and traceability, communication quality,
weighted aggregate, and Green/Yellow/Red status under the frozen gate. Do not report only a
minimum, mean, aggregate, selected dimension, or winning question. After the
table, state the iteration minimum and mean only as descriptive data, then the
safe-window count, Green coverage by question, and stop-rule status. Never use
the minimum, mean, or median to override a question's color. If a dimension is
unavailable, show `missing`; do not omit the column or infer a value.

At completion, lead with the stop reason and the observed prompt leader. State
the score result without claiming unseen-question, repeated-sample, or
cross-model transfer unless the frozen protocol tested it. Preserve all prompt
versions and append-only experiment artifacts. Update `current.md`, update
`contextmap.md` when the record becomes authoritative, and append a durable
decision to `decisions.md` when the loop stops or parks a treatment.
