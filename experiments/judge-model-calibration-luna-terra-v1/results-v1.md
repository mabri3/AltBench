# Luna and Terra Medium Judge Calibration — Results, Version 1

Status: **prerequisite failed; weaker judges not run**

## Decision

Do not use this run to select Luna Medium or Terra Medium as a replacement for
Sol Medium. Neither Sol Medium context passed the frozen first-pass calibration
gate. The staged rule therefore stopped all Luna and Terra scoring.

The package-only Sol condition remains useful for answer ordering and material-
error screening on this sample. It selected all four reviewed winners, preserved
91.7% of within-question pair order, and found all seven confirmed material
findings. It is not ready as the same 0–100 score ruler.

The sample-answer-only method performed worse on the main structural decisions.
It selected 3/4 winners and preserved 83.3% of pair order. It also found all
seven confirmed findings, but repeated the same RB-02 severity false positive.

## Integrity

- Corpus: 12 exact stored answers across four reviewed questions.
- Scored calls: 8 Sol Medium first-pass calls.
- Luna calls: 0. Terra calls: 0.
- Model retries: 0.
- The four package-only model outputs were valid. A local schedule-shape error
  first rejected them; the exact stored outputs were normalized without another
  model call. The defect and repair are preserved.
- Both contexts used the same five dimensions and weights.
- Sample-only inputs contained the question, fixed facts, reviewed Sol High
  sample answer, dimensions, and neutral candidate answers. They contained no
  required-item list, guard list, source map, or other package text.

## Frozen gate result

| Measure | Required | Package-only | Sample-only |
|---|---:|---:|---:|
| Mean absolute score error | <= 5.00 | 6.01 fail | 6.86 fail |
| Absolute mean score bias | <= 3.00 | 5.79 fail | 6.78 fail |
| Score-band agreement | >= 90% | 58.3% fail | 41.7% fail |
| Spearman score correlation | >= 0.90 | 0.671 fail | 0.839 fail |
| Pairwise rank agreement | >= 90% | 91.7% pass | 83.3% fail |
| Winner agreement | 100% | 100% pass | 75% fail |
| Confirmed material-finding recall | 100% | 100% pass | 100% pass |
| False material findings | 0 | 1 fail | 1 fail |

Because both contexts failed, repetition 2 and all weaker-judge calls were
forbidden by the frozen protocol.

## Dimension profile

These are Sol scores of the same answers. They describe evaluator behavior,
not a change in answer quality.

| Context | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Package-only | 87.49 | 82.00 | 91.00 | 83.25 | 89.92 | 88.92 |
| Sample-only | 86.50 | 82.00 | 89.83 | 81.75 | 87.92 | 87.92 |

Sample-only scored 0.99 points lower on average. It raised 4 answers, lowered
7, and left 1 unchanged. Its main winner change was W1C-COUNTEROFFER, where it
preferred the updated Luna answer over the source-adjudicated prior-isolated
winner.

## Material findings

Both contexts found all seven frozen material findings:

- denial release hold;
- denial four-reason-cap error;
- counteroffer timing/optional-FCRA error;
- counteroffer unsafe alternatives;
- counteroffer FCRA rejection;
- RB-02 conditional reopening; and
- FCRA retention-duty overstatement.

Both also classified the RB-02 prior-isolated caution as a material error. The
source-adjudicated record treats it as an over-severity false positive. This is
the same known boundary that failed the old compact evaluator.

## Resources

| Context | Calls | Reported tokens | Mean latency | Prompt characters | Output characters |
|---|---:|---:|---:|---:|---:|
| Package-only | 4 | 82,369 | 130.0 s | 92,669 | 47,931 |
| Sample-only | 4 | 87,701 | 71.0 s | 62,751 | 23,699 |

Sample-only cut prompt characters by 32.3% and mean latency by 45.4%, but it
used 6.5% more reported tokens. Token use includes model reasoning, so the
smaller visible prompt did not produce a token saving in this pass. No monetary
cost was reported.

## Simple explanation

Before testing a cheaper ruler, we tested whether the current Sol ruler agreed
with the reviewed ruler marks. It did not agree closely enough. Testing Luna or
Terra now would mix two problems: the ruler design and the model. We stopped so
we do not blame the model for a ruler problem.

## Limits and next step

This result covers four questions and 12 answers. It does not measure unseen
legal families or lawyer-equivalent review.

The next smallest test should repair the common score-scale and RB-02 severity
boundaries in the evaluator instructions, then rerun only the eight Sol first-
pass cells. Luna and Terra should remain untested until at least one Sol context
passes both frozen repetitions. Do not fit a post-hoc score transformation on
these same 12 answers.
