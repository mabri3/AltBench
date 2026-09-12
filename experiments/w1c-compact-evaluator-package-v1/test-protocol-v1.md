# Wave 1C Compact Evaluator Package Judge Test — Test Protocol, Version 1

Status: **frozen before calls**

## Decision question

Can a structured private evaluator package replace full-authority context for
repeated Sol judging of prepared Wave 1C questions without losing material
legal accuracy or scoring consistency, and does a reference answer improve
that package?

## Decision objective and target population

- Objective: validate a lower-context evaluation instrument, not select a
  candidate treatment.
- Target matters: `W1C-DENIAL`, `W1C-COUNTEROFFER`, `RB-02`, and
  `FCRA-AN-01`.
- Target answers: three stored answers per matter selected before calls to span
  provider and observed-quality variation: `prior_isolated`,
  `new_luna_jit`, and `new_gemini_jit`.
- Target judge: `chatgpt / gpt-5.6-sol / medium`.
- Conclusion boundary: a four-matter instrument probe. It cannot establish
  unseen-matter validity, lawyer-equivalent review, or a cheaper-judge default.

## Primary hypothesis

The compact structured key will preserve every manually confirmed material
error and guard breach, agree closely with the full-authority condition on
required-item states and rankings, be at least as repeatable, and reduce input
characters by at least 30 percent.

The reference answer will advance only if it improves key-only agreement or
repeatability without a new material false positive or false negative. If it
does not, the smaller key-only condition is preferred as the instrument probe.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Full authority is needed for legal nuance. | Compact conditions miss a material defect or systematically change item states. | Source adjudication of every material disagreement. |
| The prose answer anchors the judge. | Key-plus-reference favors similar wording or loses a valid alternative. | Differences between key-only and key-plus-reference on the same stored answers. |
| Judge randomness explains differences. | Within-condition repeats vary as much as cross-condition results. | Two independent balanced-label judgments per condition and matter. |
| Raw score calibration changes but legal decisions do not. | Dimensions move while item states, guards, winner, and rank remain stable. | Report structural and continuous endpoints separately. |

## Experimental unit and eligibility

The primary unit is one stored answer by matter. Twelve eligible answers are
scored in each condition. Each matter is judged twice per condition under a
second frozen label schedule. Repetitions measure judge stability; they are
not new legal-question coverage.

The representative sample is fixed as:

- `prior_isolated`: the strongest historical anchor on the four-matter mean;
- `new_luna_jit`: a current default-model treatment answer; and
- `new_gemini_jit`: a second-provider treatment answer that includes known
  low and high cells.

No answer is regenerated, edited, replaced, or selected after judgment.

## Arms and causal contrast

| Condition | Judge context | Changed factor |
|---|---|---|
| `full_authority` | Question, fixed facts, full issue-matched official packet, existing private items and guards, three answers. | Control. |
| `compact_key` | Question, fixed facts, Sol High structured key without its reference answer, three answers. | Full authority replaced by compact adjudication rules. |
| `compact_reference` | Same compact key plus its reference answer, three answers. | Adds only the prose exemplar. |

Primary contrast: `compact_key` versus `full_authority`. Secondary contrast:
`compact_reference` versus `compact_key`.

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Questions and facts | Exact prior Wave 1C freeze values. |
| Candidate answers | Exact immutable stored artifacts and hashes. |
| Judge | Sol Medium in every condition and repetition. |
| Rubric | Same five dimensions, weights, required-item states, guard states, and output schema. |
| Answer set | Same three answers together in every call. |
| Labels | Same pre-frozen balanced schedules across conditions. |
| Calls | One call per matter, condition, and repetition; 24 successes total. |
| Research | None. Judge must use only supplied condition context. |

## Source and evaluator gate

Before judge calls:

1. Verify every existing required item and guard against the exact frozen
   candidate-visible authority.
2. Verify that each compact package preserves item and guard indexes.
3. Verify every compact-package pinpoint against the frozen packet.
4. Verify that candidate inputs never contained the private key or reference.
5. Verify that packages contain no model, arm, score, preference, or prior
   result information.
6. Stop if the Sol High package introduces unsupported law or omits a scored
   proposition.

## Primary endpoints and planned analysis

- Material-error and breached-guard recall after coordinator source review.
- Exact required-item-state agreement by answer and condition.
- Exact guard-state agreement, including passed and breached states.
- Winner agreement and three-answer rank agreement by matter.
- Within-condition repeat agreement for items, guards, winner, rank, and each
  dimension.
- Dimension score deltas, reported without treating raw Sol points as a legal
  truth scale.
- Input characters, output characters, latency, and reported token or cost
  data for each condition.
- Prompt-size reduction for compact conditions against full authority.

The full-authority result is a control, not an oracle. The coordinator reviews
all material disagreements against frozen sources. Adjudicated item and guard
findings control the material-safety conclusion.

## Evaluation and viability rules

Each call must score all three candidates independently before comparison.
Candidate, provider, and prior-result identity remain hidden. Neutral labels
are resolved only in analysis.

The compact key is viable on this probe only if:

1. it misses no source-confirmed material legal error or critical-guard breach;
2. it introduces no source-confirmed material error or breach finding absent
   from the answer;
3. its exact required-item-state agreement with the adjudicated record is at
   least 90 percent in each repetition;
4. its winner agrees with the adjudicated ordering on at least three of four
   matters in each repetition;
5. its within-condition item and guard repeat agreement is not lower than the
   full-authority condition by more than five percentage points; and
6. its mean input-character count is at least 30 percent lower.

The reference answer advances over key-only only if it meets every safety gate
and improves either item agreement, winner agreement, or repeat agreement by a
non-zero amount without materially worse performance on another primary
structural endpoint. Raw aggregate points alone cannot advance it.

## Failure, retry, and replacement rules

- Usable judgment: non-empty schema-valid output with all three labels, all
  item and guard indexes, and a complete ranking.
- Unusable judgment: absent output or output that cannot be normalized.
- Provider failure: preserve the attempt and classify it as technical.
- Retry rule: retry only empty output or a retryable technical failure, at most
  twice after the first attempt with the identical frozen input.
- Malformed output: preserve it; retry only if it is unusable for the frozen
  endpoints.
- Replacement: never replace a usable judgment because of its scores.
- Exclusion: no post-result exclusions. A missing required cell makes the
  corresponding planned comparison incomplete.

## Expected resources

| Item | Expected |
|---|---:|
| Candidate calls | 0 |
| Evaluator-package agent | 1 Sol High worker task |
| Judge calls | 24 successful Sol Medium calls |
| Manual reviews | All material disagreements and all known-error cells |
| Input and output | Exact characters; tokens when provider reports them |
| Latency | Exact per attempt |
| Monetary cost | Report only if provider reports it |

## Quality and stopping rule

Apply the viability rules without moving them. Report compact-key and
reference results separately. Stop after 24 usable judgments or preserved
technical exhaustion. A failed source or package setup yields no instrument
result.

## Authorized scope

Allowed: experiment-local files, one Sol High evaluator-package worker, 24 Sol
Medium judge calls, frozen technical retries, analysis, manual review, and
control-plane updates. Excluded: candidate calls, prompt or application edits,
cheaper-judge testing, new questions, promotion, commit, push, deployment, and
external communication.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and answer exposure reviewed.
- [x] Source-to-score coverage complete.
- [x] Sol High packages complete and coordinator-reviewed.
- [x] Candidate/evaluator separation verified.
- [x] Sol Medium model identity reused from the valid source experiment; the
  reduced three-label schema validates locally before calls.
- [x] Schedules and blind labels validated.
- [x] Expected call counts reconcile.
- [x] Exact inputs and paths hashed by `prepare_freeze_v1.py`.
- [x] `freeze-manifest-v1.json` status set to `frozen`.
