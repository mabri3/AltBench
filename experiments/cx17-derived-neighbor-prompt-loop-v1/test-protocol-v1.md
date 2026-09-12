# CX-17 Derived-Neighbor Prompt Loop — Test Protocol, Version 1

Status: **completed without changing the frozen decision rules**

## Decision question

Can one CX-17-family graph/compiler prompt reach the frozen quality gate on
the seed, two generated training neighbors, and one changed-result control,
then transfer once to two held-out neighbors?

## Decision objective and target population

- Objective: select the prompt configuration with the strongest valid legal
  answers under the frozen gate.
- Target matters: CX-17 plus five source-bounded derived questions in the same
  reasoning family.
- Target model: `chatgpt / gpt-5.6-luna / medium`.
- Observed quality-leader rule: highest minimum adaptive-set legal accuracy,
  then fewest material errors and guard breaches, then highest mean accuracy,
  then highest mean weighted aggregate.
- Consistent quality-leader rule: three consecutive adaptive iterations pass
  every frozen constraint, followed by one frozen held-out run that passes the
  same per-question constraints.

## Primary hypothesis

A small domain-general instruction that requires each legal duty to use its
own legally defined output and causal inputs will stop the ECOA/FCRA role
substitution across materially changed CX-17-family facts.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| The v36 result was sampling luck | The same prompt will not produce three consecutive passing adaptive batches. | Repeated unchanged treatment misses the gate. |
| Generated controls are wrong | Manual source inspection will disagree with a derived required item, guard, or Sol High reference. | A source-supported evaluator defect appears. |
| The model memorizes the seed | The adaptive set can pass while held-out neighbors fail. | Frozen held-out accuracy or guard failure. |
| The prompt is too broad | A changed-result negative control will be forced into the seed result. | Control answer ignores its changed controlling fact. |

## Experimental unit and eligibility

The adaptive unit is one completed iteration across CX-17, two training
neighbors, and one negative control. Each call uses fresh isolated context.
The held-out unit is one final run across two neighbors after the prompt
freezes. Generated questions must be answerable under the complete frozen
CX-17 source packet and must pass the neighbor-set and coverage checks.

Derived questions have status `experimental_coverage_only`. They are not
lawyer-reviewed, evaluator-ready, or evidence of production legal validity.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Historical seed | Map v36 plus revision v24, selected from audited stored CX-17 history. | Starting prompt only. |
| Adaptive descendants | One small general change to one prompt from the current valid leader. | Prompt wording. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Frozen after corpus build; unchanged during the loop. |
| Candidate authority | Exact complete CX-17 v3 packet for every question. |
| Other aids | None. Private controls and references remain judge-only. |
| Draft or history | One frozen source-free Luna draft per question; prompt history is present but is not required by the skill. |
| Candidate | `chatgpt / gpt-5.6-luna / medium`. |
| Question/reference builder | `chatgpt / gpt-5.6-sol / high`, isolated from candidate calls. |
| Calls and output budget | Map, revision, and judge per scheduled question; up to three technical attempts only. |
| Judge and rubric | `chatgpt / gpt-5.6-sol / medium`; frozen five-dimension rubric, items, and guards. |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Absolute aggregate ranking: report each completed prompt configuration.
- Absolute dimension ranking: report all five dimensions by question.
- Required-item and material-error review: every adaptive failure and every
  held-out answer.
- Primary paired contrast: each descendant versus its exact parent on the
  same adaptive questions.
- Ceiling report: legal-accuracy headroom for every question.
- Planned slices: seed, training neighbors, negative control, and held-outs.
- Uncertainty: repetitions measure stability, not new question coverage.
- Multiple contrasts: diagnostic only; the frozen stop rule controls success.

## Evaluation

The judge sees one answer as neutral `Candidate A`; it does not see prompt
version, history, split, or provider label. It returns the five dimensions,
all required-item states, every guard state, material errors, omissions,
citations, changed facts, and rationale. The original CX-17 controls come from
the independently source-reviewed v3 package. Derived controls and reference
answers are Sol High drafts with source and structure checks only. Root reviews
all stop-relevant judgments against the frozen source packet.

## Failure, retry, and replacement rules

- Usable answer: any nonempty final answer.
- Unusable answer: no nonempty final output.
- Provider failure: preserve the attempt and error.
- Retry rule: up to three attempts only for empty or retryable technical
  failure.
- Malformed but usable output: preserve and judge readable text.
- No-answer rule: no score; stop an incomplete iteration.
- Replacement rule: never replace a weak usable answer.
- Exclusion rule: no post-result exclusions.

## Expected resources

Resource measures are reported separately from legal quality. They have no
selection weight unless this protocol defines their unit and a validated
tradeoff rule.

| Item | Expected |
|---|---:|
| Corpus-generation calls | 1 grouped neighbor call plus 5 isolated Sol High reference/control calls. |
| Candidate calls | 5 frozen source-free derived drafts, then 8 adaptive calls per iteration; 4 held-out calls after freeze. |
| Judge calls | 4 per adaptive iteration; 2 held-out calls after freeze. |
| Independent reviews | Existing CX-17 source rereview; no derived Opus or lawyer review. |
| Input tokens | |
| Output tokens | |
| Latency | |
| Cost | |
| Artifact-development effort | |

## Quality selection and stopping rule

Structured stop rule:

1. Every adaptive question has `legal_accuracy >= 95`.
2. Every adaptive answer has zero material legal errors.
3. Every adaptive critical guard passes.
4. Conditions 1-3 hold for three consecutive completed iterations using the
   same prompt configuration.
5. Stop after the third consecutive pass or 100 completed adaptive
   iterations, whichever happens first.

After an adaptive pass, freeze the prompt and run the two held-out questions
once. Each held-out question must separately satisfy conditions 1-3. A
held-out failure does not reopen this loop. It is a failed transfer result.

A failed setup produces no prompt result. Derived answer-key uncertainty can
invalidate a question or the process probe; it cannot be repaired after seeing
candidate scores inside this experiment version.

## Authorized scope

Authorized: experiment-local artifacts and scripts, the named skill and
methodology changes, immutable prompt descendants, corpus-build calls, up to
100 adaptive iterations under the frozen schedule, technical retries, one
held-out run after success, analysis, manual artifact review, and control-plane
updates.

Excluded: router, application integration, prompt promotion, evaluator
calibration, derived-question Opus calls, claims of lawyer review or legal
truth, commits, pushes, deployment, or external communication.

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
- [x] `freeze-manifest-v1.json` status set to `frozen`.
