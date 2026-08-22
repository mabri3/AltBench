# JIT v6/v17 answerable-rest model replication — Test Protocol, Version 1

Status: **frozen before calls**

## Decision question

Do map v6 and revision v17 improve Luna and Gemini JIT answers over their exact
prior v16 answers across the same four matters?

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer,
  unless another objective is stated explicitly.
- Target matters: `W1C-DENIAL`, `W1C-COUNTEROFFER`, `RB-02`, and `FCRA-AN-01`.
- Target models: Luna Medium and Gemini 3.7 Flash Medium.
- Observed quality-leader rule: highest mean weighted aggregate, with all five
  dimensions and material findings reported.
- Consistent quality-leader rule: four usable answers per updated lane, no
  guard breach or repeated material error, and no gain caused by one outlier.

## Primary hypothesis

The updated generic prompts will improve each model's mean legal quality over
its old v16 answers, led by a repaired independent FCRA analysis on the
counteroffer matter, without causing a material regression elsewhere.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Prompt effect is Luna-specific | Luna improves but Gemini does not. | Within-model new-minus-old deltas. |
| Counteroffer gain overfits | Counteroffer improves but another matter has a material loss. | Per-matter dimensions, items, guards, and manual review. |
| Judge context changes scores | Rescored old answers differ greatly from historical scores. | Same-judge old scores versus prior recorded scores. |
| Sampling variation controls result | Deltas are small or inconsistent despite unchanged inputs. | Cell signs and size; one-sample limit remains explicit. |

## Experimental unit and eligibility

The primary unit is one model-by-matter updated JIT result. There are eight
units and one sample per cell. These are previously tested, answerable-now
matters. They measure regression and transfer, not unseen-question coverage or
stability. Account, research, new drafts, and other models are excluded.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Updated Luna JIT | Fresh Luna map v6 and revision v17 over the stored Luna draft. | Updated prompts. |
| Previous Luna JIT | Exact stored v16 answer. | Historical prompt condition, rescored now. |
| Updated Gemini JIT | Fresh Gemini map v6 and revision v17 over the same draft. | Updated prompts. |
| Previous Gemini JIT | Exact stored v16 answer. | Historical prompt condition, rescored now. |
| Prior control and isolated guide | Exact immutable stored answers. | Historical quality anchors. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact prior v16 freeze values. |
| Candidate authority | Exact prior packets and resolved source records. |
| Other aids | Same v3 component/schema, core prompt, and answer schema. |
| Draft or history | Exact stored Luna source-free draft; no history; fresh client each call. |
| Provider, model, effort | Same Luna Medium and Gemini 3.7 Flash Medium. |
| Calls and output budget | One map and revision per model/matter; 650-word revision cap. |
| Judge and rubric | One blind six-answer Sol Medium call per matter; same dimensions, items, and guards. |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Absolute aggregate ranking: all six arms.
- Absolute dimension ranking: mean of each named dimension for all arms.
- Required-item and material-error review: all profiles plus manual map/final review.
- Primary paired contrast for causal interpretation: updated minus old within each model.
- Ceiling and remaining-headroom report: new absolute score and remaining points to 100.
- Planned model and matter slices: each matter, combined-law, and single-law.
- Planned uncertainty or effect-size report: cell deltas and positive/negative counts;
  one sample per cell does not establish stability.
- Multiple-contrast rule: prompt deltas are primary; cross-model and anchor
  comparisons are secondary.

## Evaluation

Freeze one six-label map per matter. Each arm receives four distinct labels;
each label is used once per matter. Perfect arm-by-six-position balance is not
possible with four matters. Sol scores each answer independently, then ranks
all six. It returns every dimension, item, guard, error, omission, citation
finding, changed fact, rationale, preference, and ranking. Manual legal review
covers all new maps and finals and all judge findings.

## Failure, retry, and replacement rules

- Usable answer: any non-empty model text, including text in an extra wrapper.
- Unusable answer: no non-empty text after allowed technical attempts.
- Provider failure: preserve the attempt and classify it as technical.
- Retry rule: only empty output or a predeclared retryable technical failure;
  at most three attempts for one logical call.
- Malformed but usable output: preserve and score; do not retry.
- No-answer rule: record failure; do not assign a legal-quality zero.
- Replacement rule: never replace a weak usable answer.
- Exclusion rule: no post-result exclusions.

## Expected resources

Resource measures are reported separately from legal quality. They have no
selection weight unless this protocol defines their unit and a validated
tradeoff rule.

| Item | Expected |
|---|---:|
| Candidate calls | 16 successful calls: 8 maps and 8 revisions |
| Judge calls | 4 successful calls |
| Independent reviews | One complete manual review |
| Input tokens | Report provider metrics if available |
| Output tokens | Report provider metrics if available |
| Latency | Record exactly |
| Cost | Report if available |
| Artifact-development effort | One experiment record and scripts |

## Quality selection and stopping rule

Rank absolute quality first. Interpret prompt effects from within-model paired
deltas. The updated prompts are consistent only under the rule above. Stop
after 20 successful logical calls. A failed setup gives no hypothesis result.
No fixed raw-point gate and no application promotion applies.

## Authorized scope

Allowed: experiment-local files, 8 Luna candidate calls, 8 Gemini candidate
calls, 4 Sol calls, frozen technical retries, analysis, review, and control
files. Excluded: all prompt edits, component/application changes, new source or
draft work, research, repetitions, promotion, commit, push, deployment, and
external communication.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and exposure reviewed.
- [x] Source-to-score coverage complete.
- [x] Candidate/evaluator separation verified.
- [x] Models and efforts verified.
- [x] Candidate and judge schemas checked locally.
- [x] Schedules and blind labels valid for four matters and six arms.
- [x] Expected call counts reconcile.
- [x] Exact inputs and paths hashed.
- [x] `freeze-manifest-v1.json` status set to `frozen`.
