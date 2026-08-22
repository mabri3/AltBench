# Oracle Packet Candidate Repeat Stability — Test Protocol, Version 1

Status: **frozen; not run**

## Decision question

Are the observed packet rankings and the four stable matter winners on RB-21
through RB-25 repeatable across fresh candidate samples, or are they mainly
one-realization generation noise at a high quality ceiling?

## Decision objective and target population

- Objective: identify the observed and repeatable legal-quality leader across
  V, VR, VC, VP, VRP, and VALL.
- Target matters: the fixed RB-21 through RB-25 Regulation B matters. These are
  repetitions and do not add new question coverage.
- Target models: Luna Medium and Gemini 3.7 Flash Medium.
- Observed leader: highest absolute weighted aggregate across the two fresh
  repetitions, with all dimensions shown.
- Repeatable leader: remains in the top two in each fresh repetition and each
  model, has no repeated material legal error, and does not depend on one large
  model-matter outlier.

## Primary hypothesis

Packet value interacts with the legal rule pattern. At least three of the four
previously stable matter winners will win or place within 0.5 aggregate points
of the winner in both fresh repetitions when pooled across models.

## Rival hypotheses

| Rival | Different prediction | Discriminating observation |
|---|---|---|
| Candidate generation noise | Matter winners and pooled packet ranks change materially between R1, R2, and R3. | Fewer than three prior stable winners repeat or the pooled top cluster changes order widely. |
| One generic packet is robust | The same packet is first or second across both repetitions, both models, and most matters. | One packet meets the repeatable-leader rule. |
| Model-specific packet response | Luna and Gemini repeat different packet preferences within both fresh repetitions. | Per-model leaders are stable within model but differ across models. |
| Judge noise is the main cause | Fresh candidates look stable but judgment changes drive ranks. | Not directly isolated here because one judge is used; item review can only flag this rival. |

## Experimental unit and eligibility

The primary unit is one independent repetition × model × matter judgment cell.
R2 and R3 each use a fresh source-free draft, then six isolated verifier and
revision arms that share only that repetition's draft. The prior completed run
is R1 comparison evidence. It is not regenerated or counted as new coverage.

All usable outputs remain included. No model, matter, arm, repetition, or
outlier can be removed after scores are visible.

## Arms

| Arm | Candidate input after the shared draft |
|---|---|
| V | Exact oracle authority and verifier/revision only. |
| VR | V plus rules summary. |
| VC | V plus casebook. |
| VP | V plus playbook. |
| VRP | V plus rules and playbook. |
| VALL | V plus rules, casebook, and playbook. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and facts | Exact RB-21 through RB-25 text from the prior valid run. |
| Authority and aids | Exact copied bytes and hashes from the prior valid run. |
| Candidate process | Source-free draft → claim ledger → revision. |
| Within-cell draft | One fresh draft shared across all six arms in that repetition. |
| Candidate models | Luna Medium and Gemini 3.7 Flash Medium. |
| Output budget and prompts | Exact prior prompts and schemas. |
| Judge | One blind `gpt-5.6-sol` Medium judge in an empty temporary directory. |
| Rubric | Same five dimensions, weights, eight items, and critical guard per matter. |

## Source and evaluator gate

The exact legal package already passed `40/40` item coverage, `5/5` critical
guards, deterministic validation, and independent Sol High material review
with no finding. Before calls, the new validation must prove that every copied
question, authority file, aid, and prompt matches the prior hash. Candidate and
evaluator paths must remain separate. Any mismatch stops the run.

## Primary endpoint and planned analysis

- Rank all six arms by absolute aggregate and all five dimensions across the
  20 fresh repetition-model-matter cells.
- Report ranks separately for R2, R3, Luna, Gemini, and each matter.
- Compare the R2 and R3 matter winners with the prior R1 winners.
- Report rank agreement, winner recurrence, per-arm between-repetition score
  difference, and pooled paired contrasts.
- Report every required-item state, correct-to-lower transition from V,
  incorrect item, critical breach, and material finding.
- Show the combined R1-R3 Sol Medium record only as an equal-instrument
  stability synthesis. Repetitions remain distinct.
- Report headroom, confidence intervals, positive/zero/negative cells, calls,
  tokens, latency, answer length, wrappers, and available cost separately.

## Evaluation

Each repetition-model-matter cell is one six-way blind Sol Medium judgment.
Neutral labels are rotated across all 20 fresh cells and balanced within one.
The judge sees the fixed matter, exact oracle authority, private checklist,
critical guard, and six final answers. It does not see model, arm, repetition,
prior scores, or experiment identity.

There is one judge configuration only. There is no Sol High trigger, second
judge, Opus review, or automatic replacement. Manual review covers all 120
fresh final answers, all 20 judgments, every incorrect or missing item, every
V-to-arm loss, material finding, and apparent evaluator conflict.

## Failure, retry, and replacement rules

- Usable answer: any non-empty final answer text.
- Unusable answer: no non-empty answer after wrapper recovery.
- Provider failure: connection, timeout, rate limit, unavailable service,
  empty output, or unusable wrapper.
- Retry: up to three technical attempts. After exhaustion, one delayed
  recovery is allowed only after a successful health check.
- Malformed but usable output: preserve and unwrap once; record the deviation.
- No answer: do not score as zero. Preserve the incomplete cell.
- Replacement: never replace weak but usable work.
- Exclusion: no post-score exclusion.

## Expected resources

Resource measures have no quality-selection weight.

| Item | Expected |
|---|---:|
| Fresh drafts | 20 |
| Fresh claim ledgers | 120 |
| Fresh revisions | 120 |
| Candidate calls | 260 |
| Sol Medium judgments | 20 |
| Other judgment calls | 0 |
| Endpoint/schema probes | 3 |
| New legal-material review | 0; exact hash reuse only |

## Quality selection and stopping rule

The test is complete when all usable cells and the one frozen judgment set are
reconciled, every treatment-caused loss is reviewed, and R1-R3 stability is
reported. The observed leader is the top absolute fresh aggregate. A packet is
repeatable only under the predeclared cross-repetition and cross-model rule.
The primary hypothesis is supported if at least three of four prior stable
matter winners meet the stated win-or-within-0.5 rule in both fresh repetitions.
A failed setup produces no hypothesis result.

## Authorized scope

Authorized: experiment-local copied materials, validation, scripts, three
probes, two fresh candidate repetitions, technical retries under the frozen
rule, one Sol Medium judgment set, analysis, manual review, results, and control-
plane updates. Excluded: second judge, Sol High, Opus, DeepSeek, application
code, routing, default changes, commit, push, deployment, and further tests.

## Freeze checklist

- [x] Origin record complete.
- [x] Repetition purpose and prior exposure recorded.
- [x] Exact source-to-score package matches prior hashes.
- [x] Candidate/evaluator separation verified.
- [x] Models and efforts verified.
- [x] Candidate and one judge schema dry-probed.
- [x] Schedules and blind labels balanced.
- [x] Expected call counts reconcile.
- [x] Exact inputs and paths hashed.
- [x] `freeze-manifest-v1.json` status set to `frozen`.
