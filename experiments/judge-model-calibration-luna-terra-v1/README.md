# Luna and Terra Medium judge calibration against Sol Medium

Status: **version 6 complete; Sol Light does not advance**

## Decision

Version 3 supplies Luna and Terra the exact historical Sol judge prompts and
schemas. Luna exact-context matched 4/4 winners, 91.7% pair order, 91.7% score
bands, and 2.28-point MAE. Read `results-v3.md` first. Version 2 sample-only is
diagnostic and does not answer the final matched-context question.

Version 4 adds the compact package's model answer as an explicit substantive
benchmark. Terra improves to 3/4 winners and 91.7% pair order, but score-scale
similarity worsens. Read `results-v4.md` for that prompt ablation.

Version 5 uses the simpler direct-similarity wording. Terra's MAE improves to
4.22 and band agreement to 66.7%, but winner agreement falls to 2/4. Read
`results-v5.md`.

Version 6 extends the same prompt to Sol Light (`gpt-5.6-sol / low`). It has
6.94 MAE, 50% band agreement, 75% pair order, and 2/4 winners. Terra remains
the leading compact-similarity model. Read `results-v6.md`.

## Purpose

Test whether Luna Medium or Terra Medium can provide Sol Medium-like evaluation
utility on 12 exact reviewed answers.

## Standard record

| Artifact | Purpose |
|---|---|
| `origin-v1.md` | Discussion history and reason for the experiment. |
| `test-protocol-v1.md` | Frozen quality objective, causal design, and decision rules. |
| `source-coverage-v1.md` | Candidate-source and evaluator alignment. |
| `freeze-manifest-v1.json` | Exact frozen inputs, models, schedules, and hashes. |
| `run-log-v1.md` | Append-only attempts, failures, retries, and deviations. |
| `analysis-v1.json` | Machine-readable results and validation. |
| `manual-review-v1.md` | Answer-level legal and judge review. |
| `results-v1.md` | Quality ranking, consistency, evidence, cause analysis, and next test. |

## Scope boundary

Authorized: at most 48 grouped judge calls across package-only and
sample-answer-only contexts, frozen retries, analysis, and
control-plane updates. Excluded: candidate generation, application changes,
promotion, commit, push, deployment, and external communication.
