# Luna Selector Historical Top-Pair Replay V1 — Results, Version 1

Status: **complete**

## Decision

The current Luna Medium Partner selector is not the best-score selector across
the compatible historical packet tournaments. It chose the historical higher
Sol Medium aggregate in **36/56** non-tied cells (**64.3%**, Wilson 95% interval
51.2%–75.5%). This fails the frozen **45/56** selection screen.

The selected-answer mean historical aggregate was **95.698**, compared with
the available-best mean of **96.190**. The mean loss from the best available
answer was **0.492** points per cell, or **27.55** points across the 56 cells.

This is a result about agreement with historical blind Sol Medium scores. It is
not legal truth, a new answer-quality ranking, or an application-default
decision.

## Integrity

- 56/56 scheduled Luna Medium selections completed on attempt 1.
- No answer, packet, historical score, or judgment was changed.
- No retries, replacements, missing cells, or new judge calls occurred.
- The historical higher-scoring answer was Candidate A in 28 cells and
  Candidate B in 28 cells.
- The replay included every non-tied top-two primary-aggregate pair from five
  compatible multi-answer packet tournaments. It excluded tied-score cells and
  the invalid-scale FCRA screen.

## Selection result by benchmark

| Historical benchmark | Cells | Higher-score selections | Rate | Mean historical-score loss |
|---|---:|---:|---:|---:|
| Answerable-now verifier aids transfer | 9 | 7 | 77.8% | 0.139 |
| Oracle five-arm consistency | 8 | 5 | 62.5% | 0.575 |
| Oracle packet candidate repeat | 20 | 16 | 80.0% | 0.193 |
| Oracle VRP replication | 10 | 4 | 40.0% | 1.065 |
| Oracle VRP stability replication | 9 | 4 | 44.4% | 0.800 |
| **Total** | **56** | **36** | **64.3%** | **0.492** |

## Position and score-gap checks

| Condition | Cells | Higher-score selections |
|---|---:|---:|
| Historical winner was Candidate A | 28 | 16 (57.1%) |
| Historical winner was Candidate B | 28 | 20 (71.4%) |
| Historical gap ≤ 0.25 | 10 | 8 (80.0%) |
| Historical gap 0.25–0.5 | 8 | 7 (87.5%) |
| Historical gap 0.5–1.0 | 18 | 14 (77.8%) |
| Historical gap > 1.0 | 20 | 7 (35.0%) |

The position split is not enough to explain the result. The more important
pattern is adverse: Luna missed 13/20 pairs where the historical score gap was
greater than one point. The larger historical quality difference was not easier
for this prompt to recover.

## Why this happened

The current selector is instructed to reject unsupported legal reasoning and
choose the sounder statutory path. The old Sol aggregate uses a wider,
five-dimension rubric that also rewards required-item coverage, practical
actionability, source traceability, and communication. Luna did not receive
the private required-item checks and was not told to reproduce that rubric.

This is a supported objective mismatch, not a conclusion that either model is
legally right. The new Luna explanation often favors a narrower legal path or
rejects a purported duty; the old Sol score sometimes favors the other answer
because it covers more required detail. See `manual-review-v1.md` and the
per-cell reasons in `analysis-v1.json`.

## Limits

- This is a retrospective replay over Regulation B packet tournaments, not an
  unseen-question test.
- Historical Sol Medium scores are the target. A lawyer did not validate each
  historical winner in this experiment.
- The test compares only the top two historical aggregate answers in each
  cell. It cannot establish global ranking among all configurations.
- The test has no new Sol ranking step. It tests the Luna selection component
  proposed for historical-score recovery.

## Next discriminating test

Do not promote the current selector as a general best-score chooser. If the
goal is to recover the historical quality winner, test a revised selector that
is given a public, source-grounded version of the five quality dimensions and
must compare required coverage as well as legal correctness. Run it on a new,
pre-frozen holdout of paired answers, with a separate rank-only or
scale-validated judge and lawyer review for material disagreements.

Status: **not run**

## Decision

[Lead with the observed quality leader, whether it is also consistent across
the target population, failed setup, or blocked. Keep application-default and
resource decisions separate.]

## Integrity

[Report expected/completed calls, usable outputs, failures, retries, hashes,
model identities, schema status, missing cells, and deviations.]

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| | | | |

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| | | | | | | |

[Identify where each configuration exceeds or falters.]

## Consistency by matter and model

[Show whether the observed leader remains strongest across the stated target
population. Do not hide model- or matter-specific harm in the aggregate.]

## Paired causal contrasts

[Use matched deltas to explain what each changed factor did. Report sample size,
effect size, uncertainty, positive/negative cells, remaining score headroom,
and fraction of headroom recovered when useful.]

## Required items and critical errors

[Show counts and transitions. Review all treatment-caused losses.]

## Resource measurements

[Report calls, tokens, latency, monetary cost, artifact-development effort,
length, and review burden separately from legal quality. Do not use them to
discount the quality leader unless the protocol defined a valid tradeoff rule.]

## What caused the answers

### Error evidence matrix

| Error | Cells | Input coverage | Intermediate evidence | Final evidence | Matched contrast | Rival cause | Status |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### Hypothesis disposition

| Hypothesis | Prediction | Evidence for | Evidence against | Status |
|---|---|---|---|---|
| | | | | |

Separate verified observations, supported causes, plausible causes, contradicted
causes, and unknowns.

## Where the method went wrong

[Record setup, execution, measurement, and interpretation failures. Do not hide
failed calls or invalid assumptions.]

## Limits

[State matter, model, judge, source, repetition, ceiling, and transfer limits.]

## Next step

[State the smallest new contrast that distinguishes the largest unresolved
cause. State supporting and falsifying observations. Also state what not to
repeat or build.]
