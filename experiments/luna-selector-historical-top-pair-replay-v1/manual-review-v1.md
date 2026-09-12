# Luna Selector Historical Top-Pair Replay V1 — Manual Review, Version 1

## Review boundary

This is a selection-agreement analysis. The old Sol Medium aggregate is a
frozen evaluation output, not lawyer-reviewed legal truth. The new Luna reasons
are also not independent legal opinions. This review therefore records what the
selection disagreement means; it does not declare the historical winner or the
newly selected answer legally correct.

## Findings

- Luna selected the historical top score in 36/56 cells and selected the
  runner-up in 20/56.
- The strongest subgroup was the candidate-repeat experiment: 16/20 correct.
  The weakest were VRP replication (4/10) and VRP stability (4/9).
- The target answer appeared as Candidate A and B equally often. Luna selected
  the top answer 16/28 when it was A and 20/28 when it was B. This is not a
  pure position explanation for the misses.
- The 20 losses sum to 27.55 historical aggregate points. Four individual
  losses were 2.60 points or more. See `analysis-v1.json`.

## Cause classification

The supported explanation is a measurement-objective mismatch. The selector
prompt asks Luna to choose the answer with the sounder legal path from official
authority. The historical aggregate also rewards complete coverage, practical
usefulness, source traceability, and communication under private required-item
checks. The selector did not receive those private checks and was not asked to
replicate the five-dimension rubric.

This is not proof that the old Sol score is wrong or that Luna misapplied the
law. It is evidence that the current Partner selector does not reliably recover
the historical composite-quality winner from a two-answer comparison.

The largest loss, Gemini RB-12 in the VRP replication, is 3.95 points. Luna
preferred `oracle:VR` because it rejected what it described as extra legal
duties. The frozen Sol Medium score preferred `oracle:VRP` for broader required
coverage. That is a direct example of the different objectives.

Status: **not started**

## Review coverage

[State which candidate answers, intermediate artifacts, judgments, and sources
were read. State any sampling.]

## Material answer findings

| Cell | Arm | Correct result | Incorrect or missing item | Source evidence | Treatment-caused? | Severity |
|---|---|---|---|---|---|---|
| | | | | | | |

## Item transitions

| Transition | Count | Material examples |
|---|---:|---|
| correct → correct | | |
| incorrect → correct | | |
| missing → correct | | |
| incorrect → incorrect | | |
| missing → missing | | |
| correct → incorrect | | |
| correct → missing | | |

## Evaluator review

[Record judge mistakes, checklist gaps, unsupported answer-key rules, and
reviewer disagreements.]

## Manual gate

[Pass or fail the pre-registered material-error rule.]
