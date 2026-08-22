# JIT revision v16 answerable-rest model transfer — Test Protocol, Version 1

Status: **frozen before calls**

## Decision question

Does JIT revision prompt v16 transfer from `W1C-ACCOUNT` to the four remaining
previously tested Answerable matters, how do the new Luna answers compare with
the exact stored Luna control and isolated-guide answers, and which candidate
model is the observed JIT map-and-revision leader on the four new matters?

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer.
- Target matters: `W1C-DENIAL`, `W1C-COUNTEROFFER`, `RB-02`, and `FCRA-AN-01`.
- Target models: `chatgpt / gpt-5.6-luna / medium` and `antigravity /
  gemini-3.7-flash-medium / medium`.
- Observed leader: highest mean weighted aggregate for the stated four-matter,
  combined-law, or single-law slice, with the full dimension profile shown.
- Consistent leader: four usable answers, no guard breach, no repeated material
  legal error, no one-outlier-only win, and a passing manual map and final review.

## Primary hypothesis and rivals

Prompt v16 will transfer useful JIT map branches into all four final answers
without a critical-guard breach or material legal error. The direct
Gemini-minus-Luna contrast will show whether transfer depends on the candidate
model when the complete candidate input is held fixed.

| Rival | Different prediction | Distinguishing observation |
|---|---|---|
| Map selection controls quality | The lower final already lacks the issue or branch in its map. | Compare maps before finals and trace each required branch. |
| Draft anchoring controls quality | Both models repeat the same draft omission despite a correct map. | Correct map branch followed by the same final omission in both lanes. |
| Model capability controls quality | One model leads across maps, transfer, and scores on several matters. | Same-input model deltas and manual trace. |
| Judge variation controls ranking | Sol conflicts with required items, guards, or source review. | Review all 16 profiles against exact packets and outputs. |

## Experimental unit and arms

The primary unit is one model-by-matter JIT map-and-revision result. There are
eight units: two isolated model lanes over four previously tested Answerable
matters, with one sample per cell. These matters test transfer and regression,
not unseen-question generalization. `W1C-ACCOUNT`, drafts, research,
repetitions, and other models are excluded.

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Luna JIT v16 | Fresh Luna map, then Luna v16 revision of the exact stored Luna draft. | Candidate model. |
| Gemini JIT v16 | Fresh Gemini map, then Gemini v16 revision of the same exact stored Luna draft. | Candidate model. |
| Prior Luna control | Exact immutable stored answer. | Historical comparison only; not regenerated. |
| Prior Luna isolated guide | Exact immutable stored answer. | Historical comparison only; not regenerated. |

## Held constants

| Factor | Frozen value |
|---|---|
| Question and facts | Exact objects from the isolated-guide v2 freeze. |
| Candidate authority | Exact clean packet for the same matter. |
| JIT aids | Exact map prompt, v3 schema/component behavior, v16 revision prompt, and core prompt. |
| Draft and history | Exact stored source-free Luna draft; no history; fresh client per logical call. |
| Provider/model/effort | Candidate model is the named factor; both use Medium effort. |
| Calls and output limit | One map and one revision per model/matter; v16 maximum 650 words. |
| Judge and rubric | One blind four-answer `gpt-5.6-sol / medium` call per matter; same five dimensions, weights, items, and guards. |

## Source and evaluator gate

All scored items and guards must pass `source-coverage-v1.md`. Candidate
messages must contain no prior answers other than the authorized shared draft,
no private evaluator controls, and no other matter. The judge gets the exact
same packet plus the private instrument only after all candidate answers freeze.

## Endpoints and planned analysis

1. Absolute scores for all 16 answers and four-arm mean rankings.
2. Full dimension profiles and remaining headroom.
3. Primary same-input Gemini JIT minus Luna JIT deltas overall and by matter.
4. Secondary Luna JIT minus prior Luna control and isolated-guide deltas.
5. Combined-law and single-law model means.
6. Required-item and guard differences, unique errors, and every JIT loss.
7. Map-selection and map-to-final transfer differences before final comparison.
8. Calls, latency, tokens, answer length, cost, and artifact effort separately.

Gemini versus a prior Luna answer is descriptive. It is not a clean harness
effect. One sample per model and matter is not stability evidence.

## Evaluation

Freeze one independently randomized four-label map per matter before calls.
The balanced schedule gives every arm each ordinal label once. Hide provider,
model, prompt, treatment, experiment, runtime, and token data. Sol must score
each answer independently before ranking all four. It returns every dimension,
item, guard, error, omission, citation finding, changed fact, rationale,
preference, and full ranking. Manual review covers every map, final, judgment,
packet, and matched prior answer.

## Failure, retry, and replacement rules

- Usable output: any non-empty model text, including text inside an extra wrapper.
- Unusable output: no non-empty text after the allowed technical attempts.
- Retry: only empty output or a predeclared retryable technical failure, with
  at most three attempts for one logical call.
- Malformed but usable output: preserve the raw response and usable text;
  record the wrapper or schema problem; do not retry.
- Weak usable output: never retry, replace, or exclude it.
- No answer: record failure and do not assign a legal-quality zero.
- Failed setup: stop before calls and make no hypothesis claim.

## Expected resources

| Item | Expected |
|---|---:|
| Candidate calls | 16: 8 maps and 8 revisions |
| Judge calls | 4 |
| Total successful calls | 20 |
| Independent reviews | One complete manual review |
| Tokens and cost | Report if providers expose them |
| Latency and answer words | Record exactly |

Resources have no quality-selection weight.

## Quality selection and stopping rule

Apply the observed and consistent leader rules above. Prompt v16 transfers only
if all four new JIT answers are usable, have no guard breach or material legal
error, do not hide a material loss behind one outlier, and pass manual review.
No result promotes JIT or a model. Stop after the frozen 20 successful calls.

## Authorized scope

Allowed: one experiment folder, experiment-local scripts, 8 Luna candidate
calls, 8 Gemini candidate calls, 4 Sol judgments, frozen-rule technical
retries, analysis, manual review, and control-plane updates. Excluded: edits to
prompts, component, application, questions, facts, packets, drafts,
comparators, evaluator controls, models, efforts, or schemas; research;
browser work; other questions; repetitions; promotion; defaults; commit; push;
deployment; and external communications.

## Freeze checklist

- [x] Origin and exposure reviewed.
- [x] Source-to-score coverage complete.
- [x] Candidate/evaluator separation verified.
- [x] Models and efforts verified.
- [x] Candidate and judge schemas checked locally.
- [x] Gemini usable-wrapper preservation path tested without a model call.
- [x] Context isolation and separate output paths verified.
- [x] Balanced blind labels frozen.
- [x] Expected calls reconcile to 20.
- [x] Exact inputs and paths hashed.
- [x] `freeze-manifest-v1.json` status set to `frozen`.
