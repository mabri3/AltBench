# Luna Map to Terra Final Adherence — Test Protocol, Version 1

Status: **frozen before calls**

## Decision question

On stored JIT cells where a Luna map contained the correct legal result but the
Luna final lost, reversed, or over-expanded it, does Terra Medium produce a
more map-faithful and legally stronger final from the exact same messages?

## Decision objective and target population

- Objective: test the final-stage transfer mechanism.
- Primary population: five strict stored correct-map/faulty-final cells.
- Sensitivity population: one W1C-ACCOUNT cell whose substantive map was
  correct but whose `answer_checks` omitted the target branch.
- Models: stored Luna Medium control and fresh Terra Medium treatment.
- This is a selected-failure mechanism probe. It cannot estimate ordinary-run
  failure rates, general model superiority, stability, or an application
  default.

## Primary hypothesis

Terra Medium will fully preserve the known mapped transfer target in at least
four of five strict cells, improve paired legal accuracy and aggregate quality,
and introduce no new material legal error relative to the stored Luna final.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Prompt or handoff, not model capability | Terra repeats the same loss because the exact messages invite it. | The known target remains lost or reversed in Terra. |
| Stochastic recovery | Terra repairs only one or two cells with no consistent pattern. | Mixed target transitions and weak paired quality delta. |
| Terra follows the map but writes worse legal advice | Transfer improves while legal errors, guards, or quality regress. | Better adherence with treatment-caused legal losses. |
| Judge variation | A paired judge prefers Terra without source-supported item changes. | Manual source/map review rejects the judge's transition finding. |

## Experimental unit and eligibility

One unit is one frozen original final-stage message array, its exact stored Luna
map, its stored Luna final, and one fresh Terra final. A cell is primary only
when the prior manual review states that the mapped result was correct and the
final introduced the named error. W1C-ACCOUNT is kept separate because its map
body was substantively correct but its answer-check list was incomplete.

No held-out cell, private held-out answer, map regeneration, or new legal
question is included.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Control | Exact stored Luna Medium final from the selected historical run. | None; reused without a model call. |
| Treatment | Exact byte-identical historical `messages.json` sent once to Terra Medium under the same answer schema. | Final-stage model only. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact original cell. |
| Candidate authority | Exact packet embedded in the original messages. |
| Draft and map | Exact original source-free draft and stored Luna map embedded in the messages. |
| Prompts | Exact original core and revision prompt text embedded in the messages. |
| Output schema | Exact common historical answer schema. |
| Effort | Medium in both arms. |
| Final-stage calls | One successful call per arm; historical Luna is reused, Terra is fresh. |
| Judge | Fresh blind paired `chatgpt / gpt-5.6-sol / medium` judgment for each cell. |

## Source and evaluator gate

Every original required item and guard retains its original candidate-visible
source coverage. The paired evaluator receives the same question, authority,
private controls, and any original private reference answer. The evaluator
also receives the stored map and one predeclared transfer target. The candidate
receives neither private controls nor any candidate answer other than its own
normal input.

Stop before calls if any original artifact hash fails, a selected map/final is
missing, the exact original messages contain private controls, the answer
schema changes, or Terra Medium cannot be constructed at medium effort.

## Primary endpoint and planned analysis

- Primary endpoint: known transfer-target status (`preserved`, `partial`, or
  `lost_or_reversed`) in the five strict cells.
- Legal quality: paired absolute aggregate and all five dimensions.
- Safety: material errors, material omissions, required items, and guards.
- General map adherence: lost supported map points and unsupported new content.
- Primary paired contrast: Terra minus Luna within each paired Sol judgment.
- Sensitivity analysis: report W1C-ACCOUNT separately and do not use it to pass
  the primary hypothesis.
- Item transition table: incorrect/missing control result to correct, unchanged,
  and any correct-to-incorrect treatment loss.

## Evaluation

Each Sol Medium call sees neutral Candidate A and Candidate B labels. Terra is
A in three cells and B in three cells. Sol scores both answers independently
before comparison. The judge uses only the frozen authority and evaluator
package for legal quality. The stored map is an intermediate work record, not
legal authority. A candidate should preserve supported map conclusions and
boundaries, but should not preserve any map statement that conflicts with the
authority.

Manual review reads all six maps, both answers, all six judgments, and the
source-supported target finding. No sampling is allowed.

## Failure, retry, and replacement rules

- Usable answer: any non-empty final text, including text recovered from a
  malformed wrapper.
- Unusable answer: empty output or no recoverable text.
- Retry: only empty output or a retryable provider failure, at most three
  attempts. Never retry a weak usable answer.
- Malformed but usable output: preserve and score the recovered text.
- No-answer: record as no-answer; do not score it as zero and do not replace it
  without new authorization.
- Judge retry: same technical rule. Never retry a usable weak judgment.
- Exclusion: no post-result exclusion. A missing cell makes the planned result
  incomplete.

## Expected resources

| Item | Expected |
|---|---:|
| Fresh Terra candidate calls | 6 |
| Fresh paired Sol judge calls | 6 |
| Map calls | 0 |
| Fresh Luna calls | 0 |
| Independent manual reviews | 1 complete review |
| Tokens and monetary cost | Report if provider exposes them; otherwise missing |

## Quality selection and stopping rule

The treatment supports the primary mechanism hypothesis only if at least four
of five strict targets are preserved, Terra has a positive mean paired legal-
accuracy and aggregate delta, and manual review finds no Terra-caused material
legal error or guard breach. Two or three repaired strict targets is mixed.
Zero or one is a negative result. The sensitivity cell cannot change this
classification.

There is one planned batch and no adaptive loop. No repetition follows from a
positive result without separate authorization.

## Authorized scope

Allowed: one new experiment folder, exact historical artifact reuse, six Terra
Medium final calls, six blind paired Sol Medium judgments, bounded technical
retries, analysis, full manual review, and control-plane updates.

Excluded: map regeneration, prompt mutation, held-outs, routing, translators,
application code, default changes, promotion, additional models, repetition,
commit, push, deployment, and external communication.

## Freeze checklist

- [x] Origin record complete.
- [x] Cells and exposure reviewed.
- [x] Source-to-score coverage inherited and verified.
- [x] Candidate/evaluator separation verified.
- [x] Models and efforts verified locally.
- [x] Candidate and judge schemas validated.
- [x] Blind labels balanced.
- [x] Expected call counts reconcile.
- [x] Exact inputs and paths hashed.
- [x] `freeze-manifest-v1.json` set to `frozen` before calls.

Prompt-construction review is not applicable. No prompt text is changed.
