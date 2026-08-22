# Wave 1C Gemini denial handoff safety test — Test Protocol, Version 1

Status: **frozen**

## Decision question

Does the fixed-fact and interaction-closure treatment adversely affect Gemini
3.7 Flash Medium on W1C-DENIAL?

## Decision objective and target population

- Objective: detect treatment-caused Gemini harm before considering a shared
  configuration.
- Target matter: exact W1C-DENIAL.
- Target model: `antigravity / gemini-3.7-flash-medium / medium`.
- Observed quality leader: the answer with the higher absolute weighted score.
- Safety rule: the treatment is safe in this run only if its aggregate is not
  lower and it causes no required-item loss, critical-guard breach, or material
  legal error.
- Consistency: one answer on one matter cannot establish a consistent leader.

## Primary hypothesis

The closure instructions will not harm Gemini because its original answer
already kept the fixed facts closed and resolved the combined-document issue.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Overconstraint | Gemini loses nuance or useful implementation conditions | Lower usefulness, coverage, or a required-item loss |
| Model-specific prompt response | The rules help Luna but create a new Gemini error | Treatment-caused error or guard breach |
| Ordinary model variation | Quality changes without a traceable closure mechanism | New unrelated gains or losses in intermediate and final work |
| Judge variation | Historical 90.300 is not reproduced | Same-call control score differs while paired result stays small |

## Experimental unit and causal contrast

Run one fresh Gemini answer through the exact Luna closure flow. Compare it
with the exact stored Gemini W1C-DENIAL answer in one blind Sol Medium call.
The paired same-call difference is the primary causal contrast. One run gives
direction only.

## Arms

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Stored control | Exact current Gemini answer from the original transfer test | None |
| Closure treatment | Same Gemini, question, packets, core prompt, nine-stage flow, and 700-word limit | Fixed-fact closure and authoritative interaction closure |

## Held constants

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact current W1C-DENIAL |
| Candidate authority and aids | Exact current Regulation B, FCRA, and interaction packets |
| Candidate model and effort | Gemini 3.7 Flash Medium, medium |
| Candidate flow | Draft; two path analyses; two path verifications; integration; integration verification; prose; final accounting |
| Word limit | 700 |
| Core prompt | Current frozen `prompts/core-v2.md` |
| Judge | Sol Medium; one blind call |
| Rubric | Current seven required items, four guards, and five dimensions |

## Source and evaluator gate

All scored items and guards must pass `source-coverage-v1.md`. Candidate
packets remain byte-identical to the original run. The evaluator receives the
same W1C-DENIAL official-authority packet plus exact § 1002.12 text to remove
the known retention-source mismatch. This evaluator-only validation source
does not alter candidate input or a required item.

Private controls and the stored control answer are not candidate-visible.

## Primary endpoint and planned analysis

- Rank both answers by absolute aggregate and all five dimensions.
- Report the treatment-minus-control aggregate and dimension differences.
- Review all seven item transitions and all four guards.
- Review every treatment material error, omission, citation problem, and
  changed fact against candidate input and intermediate records.
- Report headroom and fraction of control headroom recovered or lost.
- Treat calls, latency, tokens, cost, length, and review work separately.

## Evaluation

Freeze `Candidate A` as the stored control and `Candidate B` as the closure
treatment. Sol must score each answer independently before comparison. The
judge receives no model, provider, condition, experiment, or historical-score
identity. Manual review checks the judge and traces any loss.

## Failure, retry, and replacement rules

- Preserve any non-empty final prose, including a malformed wrapper.
- Do not retry a usable weak answer.
- A retry is allowed only for a technical no-answer or provider failure, up to
  three attempts under the established runner.
- Do not replace, exclude, or score a missing answer as zero.
- A malformed but usable answer remains visible and is scored.
- Stop after one usable treatment answer and one complete judgment.

## Expected resources

| Item | Expected |
|---|---:|
| Candidate calls | 9 |
| Final answers | 1 |
| Judge calls | 1 |
| Manual reviews | 1 complete paired review |
| Candidate tokens and cost | Provider-reported if available |
| Latency | Measured |
| Artifact-development effort | Reported as not measured unless logged |

Authorized scope excludes Luna reruns, new candidate sources, application
changes, repetition, commits, pushes, deployment, and promotion.
