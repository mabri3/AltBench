# Luna reviewer selection between clean and oracle answers on five new Regulation B matters — Test Protocol, Version 1

Status: **frozen**

## Decision question

Whether to retain the rule-interaction reviewer as a candidate for a later
held-out legal-answer selection test.

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer,
  unless another objective is stated explicitly.
- Target matters: RB-01, RB-02, RB-03, RB-04, and RB-05.
- Target models: `chatgpt / gpt-5.6-luna / medium` reviewer.
- Observed quality-leader rule: the reviewer succeeds only if it selects the
  frozen source-adjudicated stronger answer on each matter.
- Consistent quality-leader rule: descriptive only; five distinct matters are
  a bounded transfer screen, not proof of universal reliability.

## Primary hypothesis

With the same question-specific oracle law supplied to both candidates, Luna
Medium will select the answer with the higher frozen source-adjudicated legal
profile on at least four of five matters.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Position or label preference | It selects the same side regardless of answer content. | Balanced labels and answer-hash comparison. |
| Oracle anchoring | It selects the oracle-produced answer even when the clean answer is stronger. | Any mismatch in a cell where the frozen pair preference is clean:V. |
| Shared-error blindness | It selects an answer even when both candidates share a material defect. | Existing manual review and item-level review identify shared defects; report them separately. |

## Experimental unit and eligibility

The unit is one distinct Regulation B matter. Include the five frozen
answerable-now questions. The candidate answers were generated previously by
Luna Medium, so this is new reviewer-task exposure, not new answer-model
exposure. There is one reviewer call per matter and no repetition.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Control | Frozen pair preference from the prior corrected source-adjudicated judgment. | Reference only; no new model call. |
| Treatment | One blinded Luna Medium reviewer sees the question, oracle packet, and two neutral-labeled existing answers. | New reviewer call and rule-interaction prompt. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact prior frozen RB-01–RB-05 question text and facts. |
| Candidate authority | Exact existing oracle packet for the same matter, supplied to both candidates and reviewer. |
| Other aids | None. No answer scores, arm names, private checklist, or judge output. |
| Draft or history | Exact stored `clean:V` and `oracle:V` revision texts; no candidate history. |
| Provider, model, effort | `chatgpt / gpt-5.6-luna / medium`. |
| Calls and output budget | Five reviewer calls; one JSON selection per matter; no quality retry. |
| Judge and rubric | No new judge. Frozen prior corrected pair preference plus manual review. |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Absolute aggregate ranking: not applicable to one reviewer choice.
- Absolute dimension ranking: report the frozen candidate profiles used for
  the pair reference.
- Required-item and material-error review: compare the reviewer choice with
  the frozen preferred arm and report shared/manual defects.
- Primary paired contrast: reviewer choice versus frozen preferred arm, with
  labels randomized.
- Ceiling and remaining-headroom report: not applicable.
- Planned model and matter slices: one Luna reviewer slice and five matter
  rows.
- Planned uncertainty or effect-size report: five-cell accuracy with exact
  positive, negative, and tie counts; no stability claim.
- Multiple-contrast rule: no post-hoc target changes or answer replacement.

## Evaluation

For each matter, map `clean:V` and `oracle:V` to neutral Candidate A/B labels
with a balanced schedule. The reviewer receives the exact question, facts,
decision request, oracle packet, and both answer texts. It must select one
candidate and state the legal reason. The reference preference is frozen from
the prior corrected blind judgment after manual review; it is not treated as
independent legal truth. Manual review checks every selection and any shared
material defect against the existing packet.

## Failure, retry, and replacement rules

- Usable answer: non-empty reviewer output with a valid selected label and
  non-empty reasoning.
- Unusable answer: empty output, invalid label, or missing reasoning.
- Provider failure: preserve the failed attempt and classify it.
- Retry rule: retry only empty output or a genuine retryable technical error,
  at most three attempts; never retry for legal-quality disagreement.
- Malformed but usable output: preserve text and classify wrapper failure; do
  not replace it.
- No-answer rule: report the cell as incomplete; do not assign a legal zero.
- Replacement rule: no sample replacement.
- Exclusion rule: no post-result exclusion of a weak usable output.

## Expected resources

Resource measures are reported separately from legal quality. They have no
selection weight unless this protocol defines their unit and a validated
tradeoff rule.

| Item | Expected |
|---|---:|
| Candidate calls | 0 new answer calls; 5 reviewer calls |
| Judge calls | 0 |
| Independent reviews | Existing corrected source review plus one manual result review |
| Input tokens | Provider-reported after run |
| Output tokens | Provider-reported after run |
| Latency | Per call and total recorded after run |
| Cost | Provider-reported if available |
| Artifact-development effort | Experiment-local record and runner |

## Quality selection and stopping rule

The primary gate is at least 4/5 reviewer choices matching the frozen pair
preference, with no invalid or missing cell. Report the exact matter profile,
label balance, answer hashes, reasoning, and shared defects. A failed setup
produces no hypothesis result. Passing this screen does not establish stable
or lawyer-ready performance.

## Authorized scope

Authorized: experiment-local records, preflight, five reviewer calls, analysis,
manual review, and control-plane updates. Out of scope: new candidate answers,
Sol Light packet construction, new judge calls, prompt promotion, application
changes, web research, commit, push, and deployment.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and exposure reviewed.
- [x] Source-to-score coverage complete.
- [x] Candidate/evaluator separation verified.
- [x] Models and efforts verified.
- [x] Candidate schema dry-probed locally.
- [x] Schedules and blind labels balanced.
- [x] Expected call counts reconcile.
- [x] Exact inputs and paths hashed.
- [x] `freeze-manifest-v1.json` status set to `frozen`.
