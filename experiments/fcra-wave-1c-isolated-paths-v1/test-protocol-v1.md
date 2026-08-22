# Wave 1C isolated legal paths versus combined VALL — Test Protocol, Version 1

Status: **frozen**

## Decision question

Should an isolated legal-path flow replace the current combined VALL verifier
as the observed quality leader for combined-law matters?

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer.
- Target matters: W1C-DENIAL, W1C-COUNTEROFFER, and W1C-ACCOUNT.
- Target models: GPT-5.6 Luna Medium and Gemini 3.7 Flash Medium.
- Observed quality-leader rule: higher absolute aggregate and stronger full
  dimension profile, with required items and material errors controlling ties.
- Consistent quality-leader rule: the winner must avoid a material legal error
  and must not depend on one model or one matter only.

## Primary hypothesis

The isolated-path treatment will reduce cross-law collisions and improve legal
accuracy and material issue coverage compared with the combined VALL baseline.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Model capability drives the gap | Luna stays much better than Gemini in both arms; path isolation has little within-model effect. | Compare paired arm effects within each model. |
| Long context drives the gap | Both models improve when each active path packet is smaller. | Compare omissions and unsupported mixing with packet load. |
| Extra calls drive the gap | Treatment improves broadly, including issues unrelated to cross-law collisions. | Compare the type of repaired and new errors. |
| Integration loses correct path work | Verified path blocks are correct but the final answer drops or changes them. | Compare stored path blocks, integration, audit, and final revision. |

## Experimental unit and eligibility

There are six paired units: three frozen matters by two candidate models. Each
unit starts with one fresh source-free draft. Both arms receive the same fixed
question and facts. Each answer must be non-empty to be scored.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| `combined_vall` control | Shared draft → one verifier with the full combined VALL packet → one revision with the same packet. | Current model-plus-verifier baseline. |
| `isolated_paths` treatment | Each law gets a separate analysis and same-law verification call. Verified blocks then enter one integration call with a small interaction packet, followed by audit and revision. | Configuration-defined routing, selective active context, and added calls. |

This is a workflow-level contrast. It does not identify the effect of packet
size, call count, or isolation alone.

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact Wave 1C v3 question records. |
| Candidate authority | Same frozen official Regulation B, FCRA, and Regulation V source family. |
| Teaching-aid source | Same reviewed Regulation B and Wave 1B v5 aid families. Treatment selects question and path subsets. |
| Draft or history | One exact source-free draft is shared by both arms in each model-question unit. |
| Provider, model, effort | Luna Medium or Gemini 3.7 Flash Medium within each paired unit. |
| Output limit | Candidate answer schema and 500-word final instruction. Provider defaults otherwise. |
| Judge and rubric | Blind Sol Medium, existing five weighted dimensions, frozen required items and guards. |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Absolute aggregate ranking: compare all final answers and paired means.
- Absolute dimension ranking: report all five dimensions by arm and model.
- Required-item and material-error review: report each question separately.
- Primary paired contrast: isolated paths minus combined VALL within the same
  model and question.
- Ceiling report: report absolute score and remaining headroom.
- Planned slices: model, matter, legal path, and integration-stage loss.
- Effect report: six paired deltas and the mean; do not claim statistical power.
- Multiple-contrast rule: no secondary slice can override a material-error
  failure in the primary answer.

## Evaluation

Sol Medium receives two neutral labels in a balanced mapping. It scores each
answer before comparison. The judge receives official question-specific
authority, private required items, and private critical guards. After scoring,
manual legal review checks each final answer and traces any treatment error back
to the path, verification, integration, audit, or revision stage.

## Failure, retry, and replacement rules

- Usable answer: any non-empty candidate text is preserved.
- Unusable answer: no non-empty text.
- Provider failure: logged with the provider error.
- Retry rule: up to three attempts for a technical failure; no content retry.
- Malformed but usable output: preserve and score the text with the wrapper
  error logged.
- No-answer rule: do not invent an answer and do not score that arm.
- Replacement rule: none after freeze.
- Exclusion rule: a setup or source-gate failure produces no hypothesis result.

## Expected resources

Resource measures are separate from legal quality.

| Item | Expected |
|---|---:|
| Candidate calls | 68 |
| Judge calls | 6 |
| Independent packet reviews | 1 |
| Input tokens | Measured after run |
| Output tokens | Measured after run |
| Latency | Measured after run |
| Cost | Provider-reported when available |
| Artifact-development effort | Recorded in run log |

## Quality selection and stopping rule

Report the observed leader from absolute aggregate, dimension profile,
required-item results, and consistency. Do not promote the treatment if it
creates a material legal error, loses a verified path result during integration,
or wins only for one model or matter without a supported model-specific rule.
A failed setup produces no result.

## Authorized scope

Authorized: experiment-local scripts, configuration, prompts, packets, skill and
validator updates, Luna and Gemini candidate calls, Sol Medium judge calls,
independent legal review, analysis, and experiment records. Not authorized:
application architecture changes, default promotion, commit, push, deployment,
or external communication.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and exposure reviewed.
- [x] Source-to-score coverage complete.
- [x] Candidate/evaluator separation verified.
- [x] Models and efforts verified.
- [x] Candidate and judge schemas dry-probed.
- [x] Schedules and blind labels balanced.
- [x] Expected call counts reconcile.
- [x] Exact inputs and paths hashed.
- [x] `freeze-manifest-v2.json` status set to `frozen`.
