# Wave 1C Counteroffer N4 Direct Luna Medium versus Max Baseline — Test Protocol, Version 1

Status: **complete; frozen for execution**

## Decision question

Does removing VALL change the absolute legal-work score for the same N4
question, and does Luna Max outperform Luna Medium on the direct baseline?

## Target and hypothesis

- Target: one stored `experimental_coverage_only` question,
  `W1CCOUNTEROFFER-N4`.
- Models: `chatgpt / gpt-5.6-luna`, Medium and Max effort.
- Primary hypothesis: direct answers score higher than the corresponding VALL
  answers, and Max scores at least as high as Medium.
- Observed leader: higher absolute weighted aggregate and stronger dimension,
  item, guard, and material-error profile.
- No consistency claim is possible from one question.

## Rival hypotheses

| Rival | Distinguishing observation |
|---|---|
| VALL path is not causal | Direct answers have similar scores and the same FCRA error. |
| Effort dominates | Max is higher than Medium in both direct and VALL paths. |
| VALL path causes the error | Direct answers avoid the FCRA error and score materially higher. |

## Experimental unit and arms

One unit is one direct answer for the frozen N4 question. Each arm receives the
same question-specific official packet, with no VALL teaching packet, draft,
verifier ledger, or revision prompt.

| Arm | Process | Changed factor |
|---|---|---|
| Luna Medium direct | One direct answer call | effort=medium |
| Luna Max direct | One direct answer call | effort=max |

## Held constant

| Factor | Frozen value |
|---|---|
| Question and facts | Exact stored `W1CCOUNTEROFFER-N4`. |
| Candidate authority | Exact official question-specific packet only. |
| Other aids | None. |
| History | None. |
| Provider and model | ChatGPT Luna; effort is the only candidate factor. |
| Output | One answer call per arm; same answer schema and 500-word instruction. |
| Judge | One blind paired Sol Medium judge; same weights, items, guards, and private reference as prior N4 judging. |

## Analysis

Report absolute aggregate and all five dimension scores for both direct arms.
Report required items, guards, material errors, direct Max-minus-Medium, and a
descriptive comparison with prior VALL scores. Do not claim population
uncertainty from one question.

## Evaluation and retries

The judge receives neutral Candidate A/B labels, scores both independently, and
then compares them. It returns eight required items, four guards, five
dimensions, material errors, omissions, and a comparison.

Any non-empty answer is usable, including malformed wrapper output. Retry only
empty output or transient connection, timeout, rate, quota, 429, or 5xx errors,
up to three attempts. Preserve all attempts. Do not replace weak usable text or
assign a legal-quality zero for no answer.

## Expected resources

| Item | Expected |
|---|---:|
| Candidate calls | 2 |
| Judge calls | 1 |
| Independent review | Main-agent manual review |
| Tokens and cost | Provider-reported when available |
| Latency | Every attempt, summed by role |

## Authorized scope

Allowed: this experiment folder, two fresh Luna calls, one paired Sol call,
frozen source reuse, analysis, manual review, and control-plane updates.
Excluded: VALL calls, application changes, new questions, prompt changes
outside this experiment, promotion, commits, pushes, and deployment.

## Freeze checklist

- [x] Origin, source coverage, and protocol complete.
- [x] Candidate/evaluator separation verified.
- [x] Models and efforts verified.
- [x] One-cell blind label map recorded.
- [x] Call counts and exact input hashes recorded.
- [x] Freeze status set to `frozen`.
