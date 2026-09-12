# CX-17 Derived-Neighbor Prompt Loop — Results, Version 1

Status: **adaptive stop rule met; held-out transfer failed**

## Decision

The adaptive loop stopped at iteration 16. The observed adaptive leader is
`prompts/jit-branch-map-v10.md` with the unchanged
`prompts/jit-branch-map-revision-v24.md`. It passed every adaptive constraint
for three consecutive fresh iterations.

The treatment is not a consistent leader under the full protocol. Held-out
question CX17-N4 scored 92 for legal accuracy, below the frozen threshold of
95. The held-out result does not reopen this loop. Do not promote the prompt or
build a router from this result.

This is a process-transfer result. The derived questions and answer keys did
not receive lawyer or Opus review and are not production legal truth.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Adaptive legal accuracy | Every question >= 95 | Iterations 14-16 minima: 96, 96, 97 | Pass |
| Adaptive material errors | Zero per answer | Zero in iterations 14-16 | Pass |
| Adaptive critical guards | All pass | All passed in iterations 14-16 | Pass |
| Stability | Three consecutive passes with one prompt | v10 passed iterations 14-16 | Pass |
| Held-out transfer | Each held-out question passes the same gates | N4 accuracy 92; N5 accuracy 98 | Fail |
| Maximum iterations | Stop by 100 | Stopped at 16 | Pass |

## Final adaptive scores by dimension

Iteration 16 was the third consecutive pass.

| Question | Accuracy | Coverage | Usefulness | Source support | Communication | Aggregate | Gate |
|---|---:|---:|---:|---:|---:|---:|---|
| CX-17 | 99 | 100 | 98 | 99 | 97 | 98.85 | Pass |
| CX17-N1 | 97 | 100 | 99 | 97 | 99 | 98.35 | Pass |
| CX17-N2 | 100 | 100 | 99 | 100 | 99 | 99.70 | Pass |
| CX17-N3 | 98 | 100 | 99 | 99 | 98 | 98.85 | Pass |

The complete per-question, per-dimension record for all 16 loops is in
`iteration-dimension-scores-v1.md`.

## Repeated v10 profile

These are means across iterations 14, 15, and 16. Repetition tests sampling
stability on the same four questions. It does not add question coverage.

| Question | Accuracy | Coverage | Usefulness | Source support | Communication | Aggregate |
|---|---:|---:|---:|---:|---:|---:|
| CX-17 | 98.67 | 99.33 | 98.67 | 99.00 | 98.00 | 98.82 |
| CX17-N1 | 98.00 | 99.33 | 99.00 | 97.33 | 98.67 | 98.50 |
| CX17-N2 | 99.00 | 100.00 | 98.67 | 98.33 | 99.00 | 99.08 |
| CX17-N3 | 96.67 | 100.00 | 97.00 | 97.00 | 97.33 | 97.68 |
| All 12 answers | 98.08 | 99.67 | 98.33 | 97.92 | 98.25 | 98.52 |

## Held-out scores by dimension

| Question | Accuracy | Coverage | Usefulness | Source support | Communication | Aggregate | Gate |
|---|---:|---:|---:|---:|---:|---:|---|
| CX17-N4 | 92 | 100 | 94 | 86 | 96 | 93.90 | Fail |
| CX17-N5 | 98 | 100 | 99 | 98 | 99 | 98.80 | Pass |

N4 tested the Regulation B reasons-on-request path. The answer covered every
private required item and had no material error or guard breach. The judge
still reduced accuracy and source support for imprecise handling of the
request statement and response form. This shows a transfer weakness in legal
mechanics and source wording outside the trained immediate-reasons path.

N5 was the changed-result control. It correctly kept the FCRA path off because
the denial rested only on application-derived debt-to-income information.

## Iteration course

| Iteration | Map prompt | Minimum accuracy | Mean accuracy | Mean aggregate | Batch gate | Consecutive passes |
|---:|---|---:|---:|---:|---|---:|
| 1 | v36 baseline | 72 | 91.50 | 94.49 | Fail | 0 |
| 2 | v2 | 96 | 98.00 | 98.05 | Pass | 1 |
| 3 | v2 | 98 | 99.00 | 98.83 | Pass | 2 |
| 4 | v2 | 91 | 96.50 | 96.95 | Fail | 0 |
| 5 | v3 | 88 | 95.75 | 97.03 | Fail | 0 |
| 6 | v4 | 84 | 94.75 | 96.28 | Fail | 0 |
| 7 | v5 | 82 | 92.25 | 94.30 | Fail | 0 |
| 8 | v6 | 92 | 97.00 | 97.06 | Fail | 0 |
| 9 | v7 | 96 | 97.75 | 98.46 | Pass | 1 |
| 10 | v7 | 80 | 94.00 | 95.81 | Fail | 0 |
| 11 | v8 | 99 | 99.00 | 99.05 | Pass | 1 |
| 12 | v8 | 93 | 97.00 | 97.78 | Fail | 0 |
| 13 | v9 | 90 | 95.25 | 96.53 | Fail | 0 |
| 14 | v10 | 96 | 98.50 | 98.45 | Pass | 1 |
| 15 | v10 | 96 | 97.25 | 98.17 | Pass | 2 |
| 16 | v10 | 97 | 98.50 | 98.94 | Pass | 3 |

## What changed the answers

The main supported mechanism is a small routing rule inside the map prompt:

1. If the actor selected reasons or a reason method, use those fixed facts.
2. If only an external output caused the action, keep the actor's exact reason
   mapping unresolved. Do not copy the external system's components.
3. Apply a system-specific reason rule only when the actor used that system or
   component as its own reason method.

The later versions added source-fidelity checks. They preserve exact limits
and lists, keep examples optional, respect incorporated-subpart boundaries,
and bind each duty to its actor and triggering event. The final actor/event
rule in v10 repaired the v9 regression and then held for three repetitions.

The experiment does not show that a generic similarity router can select this
prompt. It shows that a rule-family translator can work on four adaptive
members while still failing one materially different held-out path.

## Integrity and resources

- 209 model calls completed: 6 corpus/reference calls, 5 frozen draft calls,
  192 adaptive calls, and 6 held-out calls.
- Candidate: `chatgpt / gpt-5.6-luna / medium`.
- Judge: `chatgpt / gpt-5.6-sol / medium`.
- Question and reference builder: `chatgpt / gpt-5.6-sol / high`.
- All scheduled answers and judgments are present. One iteration-10 judge cell
  was resumed after the local runner returned before its output was visible.
  The stored answer was not replaced and no low-score retry occurred.
- Summed recorded call latency is about 175.3 minutes. Calls ran concurrently,
  so this is not wall-clock duration.
- Token counts and monetary cost were not returned in these manifests. They
  are recorded as unavailable, not estimated.
- Map prompt size grew from 676 words to 1,190 words.

## Limits

- Only one seed family, one candidate model, and one judge model were tested.
- The adaptive set has four questions. The held-out set has two questions.
- Three repetitions measure output stability on the same questions only.
- Sol High drafted the derived references. Sol Medium judged the answers.
  Model agreement is not independent legal review.
- Only the original CX-17 package had the reused source rereview. No derived
  question received lawyer or Opus review.
- N4 failed held-out transfer. This blocks a production or general-routing
  claim.

## Next diagnostic

Create a separate, versioned N4-family experiment. Treat N4 as training, add
new unseen reasons-on-request neighbors, and test one general rule about
actor, trigger, response form, and deadline. Do not edit v10 or reuse N4 as a
held-out question in that new experiment.
