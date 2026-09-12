# Dimension Analysis — Luna Historical Top-Pair Selector Replay V1

Status: **complete diagnostic**

## Result

No historical score dimension explains Luna's selections well. Among the pairs
where the two answers differ on a dimension, Luna selected that dimension's
higher-scoring answer only 52.6% to 57.7% of the time. That is too close to a
coin-flip to say that the current Partner selector reliably optimizes legal
accuracy, coverage, usefulness, source support, or communication.

The largest score loss is material issue coverage. In the 20 cells where Luna
selected the lower aggregate answer, the historical winner had a mean coverage
advantage of 2.40 points. But legal accuracy also fell by 1.35 points in those
same lost cells. Luna is not simply trading coverage for sounder legal analysis.

## Full 56-cell dimension profile

| Historical dimension | Higher-aggregate answer | Luna-selected answer | Mean loss | Luna selected the dimension leader |
|---|---:|---:|---:|---:|
| Legal accuracy | 96.839 | 96.357 | 0.482 | 22/39 (56.4%) |
| Material issue coverage | 94.786 | 93.929 | 0.857 | 21/39 (53.8%) |
| Practical usefulness | 96.518 | 96.196 | 0.321 | 15/26 (57.7%) |
| Source support | 97.018 | 96.714 | 0.304 | 20/38 (52.6%) |
| Communication | 95.857 | 95.625 | 0.232 | 20/36 (55.6%) |

“Dimension leader” excludes ties. It asks only: when one of the two historical
answers had a higher score for that dimension, did Luna choose that answer?

## What was lost in the 20 wrong selections

| Dimension | Mean loss per wrong selection | Historical winner higher | Challenger higher | Tie |
|---|---:|---:|---:|---:|
| Material issue coverage | 2.40 | 17 | 0 | 3 |
| Legal accuracy | 1.35 | 14 | 1 | 5 |
| Practical usefulness | 0.90 | 9 | 1 | 10 |
| Source support | 0.85 | 14 | 1 | 5 |
| Communication | 0.65 | 12 | 3 | 5 |

Coverage is the clearest recurring loss. In 17 of the 20 wrong selections, the
historical winner had better coverage; the selected challenger was never better
on coverage. The second largest loss is legal accuracy: 14 of the 20 winners
also had the better legal-accuracy score.

## Pattern by benchmark

| Benchmark | Main dimension loss from Luna's selected answer |
|---|---|
| Answerable-now transfer | Coverage: 0.667 mean loss; legal accuracy had no mean loss. |
| Five-arm consistency | Coverage: 1.500 mean loss. |
| Candidate repeat | All dimension losses were small: 0.10–0.25. |
| VRP replication | Usefulness: 1.300, then accuracy and coverage: 1.200 each. |
| VRP stability | Coverage: 1.556, then accuracy: 0.778. |

The poor VRP results were not one simple coverage failure. In the first VRP
replication, Luna lost practical usefulness, accuracy, and coverage together.
In the stability replication, coverage was the dominant loss.

## What Luna's written reasons emphasize

The selector used the word “coverage” zero times and “citation” zero times in
its 56 explanations. It used “required” 34 times and “prudent” 16 times. This
matches the prompt: Luna was checking whether an answer treated a control as a
legal duty. It was not asked to audit a public checklist of material issues.

This is supporting evidence about the selector's stated reasoning, not proof of
its internal reasoning.

## Interpretation

The best explanation is not “Luna cares only about legal accuracy.” The stored
scores show the opposite in many lost cells: Luna selected an answer that the
historical Sol judge scored lower on legal accuracy as well as coverage.

The more precise explanation is that Luna applies its own narrow legal-path
test. It often rejects an answer for overstating a duty or calling a prudent
control mandatory. That can be useful. But it does not consistently recover
the historical evaluator's full legal-accuracy assessment, and it does not
systematically compare completeness.

## Limit

This analysis uses the same historical Sol Medium profiles that supplied the
target aggregate. It does not independently prove that the historical
dimension scores are correct. It identifies where Luna's choices disagree with
that frozen score system.
