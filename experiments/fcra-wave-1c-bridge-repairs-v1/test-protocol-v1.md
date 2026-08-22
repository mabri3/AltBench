# Wave 1C bounded prompt and material bridge repairs — Test Protocol, Version 1

Status: **ready to freeze**

## Decision question

Which separate repair—one bounded prompt or one aligned interaction-material
bridge—produces the strongest legal answers with the least candidate-visible
intervention when compared with the exact stored control?

## Decision objective and target population

- Objective: select the observed legal-quality leader; report prompt words and
  packet words separately.
- Target matter: previously tested `W1C-DENIAL` only.
- Target models: Luna Medium and Gemini 3.7 Flash Medium.
- Unit: one model-by-replicate repaired answer paired with its stored control.
- A repair is directionally supported for a model when mean paired aggregate
  is positive, at least two of three pair deltas are positive, and it causes
  no required-item loss, guard breach, or material legal error.
- A shared repair must pass that rule in both models. One question cannot
  establish transfer or an application default.

## Hypotheses

| Hypothesis | Prediction | Distinguishing observation |
|---|---|---|
| H1: bounded prompt raises all boats | It closes Luna's handoff and does not worsen Gemini source support. | Positive direction in both models, item 6 preserved, no new timing overclosure. |
| H2: aligned materials are sufficient | Material bridge matches or exceeds prompt repair without special downstream wording. | Material arm closes item 6 and has equal or better source support. |
| H3: current gain was a workaround for contradictory aids | Material repair helps Luna more consistently than the bounded prompt. | Luna material pair deltas and item transitions lead prompt repair. |
| H4: model behaviour dominates | Repairs retain opposite model directions or unstable signs. | Negative/variable Gemini or Luna cells despite corrected bridge. |
| H5: judge calibration explains changes | The rescored stored controls move materially between the two same-model judge calls. | Large control-score differences with unchanged stored answers. |

## Arms and causal contrasts

| Comparison | Reused control | New repaired arm | Only changed factor |
|---|---|---|---|
| Bounded prompt | Exact three stored controls per model. | Same exact verified path records and original interaction packet; append the frozen bounded instruction only at integration and integration verification. | One 53-word instruction at two stages; no final-accounting insertion. |
| Material bridge | Same exact stored controls. | Same exact verified path records and control prompts; use the experiment-local interaction packet with aligned R7, C1, and P4 statements. | Three small teaching-aid corrections; official authority unchanged. |

The two repairs are never combined in a candidate arm. Each comparison has a
separate blind six-answer Sol judgment containing its three stored controls
and three new repaired answers.

## Held constant

| Factor | Frozen value |
|---|---|
| Question and facts | Exact prior `W1C-DENIAL` configuration. |
| Upstream work | Exact stored verified Regulation B and FCRA records for each model and replicate. |
| Core prompt and base stages | Exact prior frozen strings. |
| Candidate authority | Exact prior official authority; material repair changes teaching aids only. |
| Prose and final accounting | Exact prior control strings for both repairs. |
| Models | `chatgpt/gpt-5.6-luna/medium`; `antigravity/gemini-3.7-flash-medium/medium`. |
| Judge | `chatgpt/gpt-5.6-sol/medium`; same rubric and six-answer schema. |
| Final budget | 700 words. |

## Source and evaluator gate

`source-coverage-v1.md` must pass before calls. The material repair may state
only the result supported by Official Comment 9(b)(2)-9 and its Appendix C
reference. It may not create an FCRA deadline or merge reason and factor
functions. The judge receives the exact prior aligned authority. Known
stage-time authority limits apply equally to the stored control and each new
arm and must be reported as a limitation.

## Analysis and evaluation

- Report absolute aggregate and all five dimensions for every answer.
- Primary contrasts are paired repair minus stored control within model and
  replicate, separately for each repair.
- Report mean, range, sample SD, signs, required-item transitions, guards,
  legal errors, source findings, wrapper results, answer length, calls,
  tokens, latency, and cost.
- Review item 6, FCRA timing/source boundaries, reason-factor separation,
  fifth enquiries factor, and the 25-month retention trigger manually.
- Do not pool the two judge calls. Report the unchanged control's rescore
  difference as judge-call calibration evidence.
- Do not average Sol with Opus or historical scores.

## Failure and retry rules

- Any non-empty text is a usable answer, including malformed structured text.
- Provider failures may retry twice with identical messages.
- A weak usable answer is never replaced.
- A judge technical/schema failure may retry once with identical prompt,
  labels, answers, and schema.
- Missing answers are not scored and are not assigned zero.

## Expected resources

| Item | Expected |
|---|---:|
| New candidate logical calls | 48 |
| New final answers | 12 |
| Reused control answers | 6 |
| Blind Sol judgments | 4 |
| New draft or single-law calls | 0 |

## Authorized scope

The user authorized both separate repairs, reuse and same-call rescoring of the
stored controls, candidate and judge calls, analysis, and local experiment and
control-plane artifacts. Application changes, skill promotion, defaults,
additional questions, commits, pushes, and deployment are excluded.

## Freeze checklist

- [x] Origin complete.
- [x] Stored matter and exposure recorded.
- [x] Source-to-score coverage complete.
- [x] Candidate/evaluator separation checked.
- [x] Exact models and schemas inherited from the same-day valid run.
- [x] Blind maps balanced.
- [x] Expected call count reconciled.
- [ ] Exact inputs and upstream records hashed by preflight.
- [ ] Freeze status set to `frozen`.
