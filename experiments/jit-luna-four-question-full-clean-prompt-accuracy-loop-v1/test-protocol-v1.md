# Luna four-question full-clean-context JIT prompt accuracy loop — Test Protocol, Version 1

Status: **frozen before calls**

## Decision question

Whether branch-map prompt wording alone can produce one full-clean-context
iteration in which all four Luna answers exceed `95` legal accuracy.

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer,
  unless another objective is stated explicitly.
- Target matters: `W1C-DENIAL`, `W1C-COUNTEROFFER`, `RB-02`, `FCRA-AN-01`.
- Target models: `chatgpt / gpt-5.6-luna / medium` only.
- Observed quality-leader rule: highest mean aggregate, with full dimensions,
  item states, guards, and material errors reported.
- Consistent quality-leader rule: all four legal-accuracy scores are greater
  than `95` in the same iteration and manual review finds no hidden material
  error that defeats that result.

## Primary hypothesis

The full-context defects begin in branch selection and application. One small
general map rule can reduce those errors without changing revision behavior or
question-specific content.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Sampling variation | Scores can cross the threshold with unchanged v8. | Iteration 1 passes without a prompt change. |
| Revision transfer is the main cause | Correct maps still become wrong finals. | A failing final is contradicted by its correct map. |
| Evaluator error is the main cause | Sol misses or invents material defects. | Manual review disagrees with the judgment on a stop-relevant issue. |

## Experimental unit and eligibility

One iteration contains four fresh maps, four fresh revisions, and four fresh
absolute judgments. These are previously tested matters and measure adaptive
prompt performance, not unseen-question transfer or stability.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Baseline | Map v8 plus fixed revision v19. | Fresh full-context resample. |
| Later iteration | Current observed branch-map prompt leader plus one small general branch-map rule; revision v19 fixed. | Branch-map prompt wording only. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact four full-clean run inputs. |
| Candidate authority | Same 13-file, 266,237-character full clean bundle for all questions and calls. |
| Other aids | None. |
| Draft or history | Exact four stored source-free Luna drafts; fresh context per logical call. |
| Provider, model, effort | `chatgpt / gpt-5.6-luna / medium`. |
| Calls and output budget | Four maps, four revisions, four judges per iteration; existing limits. |
| Judge and rubric | `chatgpt / gpt-5.6-sol / medium`; fixed five dimensions, 30 required items, and 14 guards. |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Absolute aggregate ranking: report every question and iteration.
- Absolute dimension ranking: report accuracy, coverage, usefulness, support,
  and communication after every iteration.
- Required-item and material-error review: report changes and all material
  findings after every iteration; complete manual review at stop.
- Primary paired contrast for causal interpretation: current iteration versus
  its selected prompt parent on the same four fixed matters.
- Ceiling and remaining-headroom report: show each accuracy score against the
  strict greater-than-95 endpoint.
- Planned model and matter slices: four matter rows; Luna only.
- Planned uncertainty or effect-size report: adaptive one-sample results do
  not establish stability; deltas are diagnostic.
- Multiple-contrast rule, if applicable: no pooling or replacement; retain the
  highest observed leader when a new prompt declines.

## Evaluation

Each Sol call sees neutral Candidate A, the exact question and full clean
authority, and that question's private items and guards only after the answer
freezes. It returns all five scores, item states, guard states, material
errors, omissions, citation findings, changed facts, and rationale. The judge
is unchanged during the loop. Manual review checks every stop-candidate answer
and judgment, including the known counteroffer evaluator weakness.

## Failure, retry, and replacement rules

- Usable answer: any non-empty final that can be shown and scored.
- Unusable answer: no non-empty final.
- Provider failure: nonzero technical failure or empty output.
- Retry rule: up to three attempts only for empty or retryable technical
  failure; never retry a weak usable answer.
- Malformed but usable output: preserve and score the readable answer.
- No-answer rule: preserve the incomplete iteration and stop; do not score zero.
- Replacement rule: none.
- Exclusion rule: none after results are seen.

## Expected resources

Resource measures are reported separately from legal quality. They have no
selection weight unless this protocol defines their unit and a validated
tradeoff rule.

| Item | Expected |
|---|---:|
| Candidate calls | 8 per iteration; maximum 800 successful calls. |
| Judge calls | 4 per iteration; maximum 400 successful calls. |
| Independent reviews | Manual review at stop; no extra model judge. |
| Input tokens | Provider report when available. |
| Output tokens | Provider report when available. |
| Latency | Record every wrapper call. |
| Cost | Provider report when available. |
| Artifact-development effort | One versioned map prompt rule per later iteration. |

## Quality selection and stopping rule

Iteration 1 uses map v8 and revision v19. Later iterations start from the
current observed prompt leader and change only one small general rule in a new
immutable branch-map prompt version. Stop at the first completed iteration in
which every legal-accuracy score is strictly greater than `95`, or at 100
completed iterations. A failed setup produces no hypothesis result. A score
pass remains subject to manual review and does not prove transfer or stability.

## Authorized scope

Authorized: versioned branch-map prompts, this experiment's scripts and
records, up to 100 iterations under the frozen retry rules, and control-plane
updates. Not authorized: revision-prompt changes, source or evaluator changes,
application work, promotion, commits, pushes, deployment, or external messages.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and exposure reviewed.
- [x] Source-to-score coverage complete.
- [x] Candidate/evaluator separation verified.
- [x] Models and efforts verified from the successful immediately prior run.
- [x] Candidate and judge schemas verified by the successful prior run.
- [x] Schedules and neutral labels fixed.
- [x] Expected call counts reconcile.
- [ ] Exact iteration inputs and paths hashed by the no-call preflight.
- [ ] Iteration 1 freeze status set to `frozen` by the runner.
