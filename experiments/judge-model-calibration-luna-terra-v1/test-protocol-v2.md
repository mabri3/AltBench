# Luna and Terra Historical-Sol Comparison — Test Protocol, Version 2

Status: **frozen before calls**

## Decision question

Do Luna Medium or Terra Medium give similar evaluation utility to the stored
historical Sol Medium judgments on the same 12 answers?

## Corpus and reference

- Four historical questions and three exact answers per question.
- Twelve answer scores, rankings, and seven source-adjudicated material findings
  from the stored Sol Medium record.
- No answer generation, editing, replacement, exclusion, or new Sol call.

## Conditions

1. Luna Medium with the reviewed evaluator package, excluding its sample answer.
2. Luna Medium with only the reviewed sample answer.
3. Terra Medium with the reviewed evaluator package, excluding its sample answer.
4. Terra Medium with only the reviewed sample answer.

Every condition uses the same question, fixed facts, exact candidate answers,
five dimensions, weights, neutral labels, and medium reasoning effort. The
sample-only condition contains no required-item list, guard list, source map, or
other evaluator-package text.

## Endpoints

- Mean absolute aggregate-score error and mean score bias versus historical Sol.
- Pearson and Spearman score correlation.
- Score-band agreement using cutoffs 80 and 90.
- Within-question pairwise order and winner agreement.
- Mean absolute difference for each of the five dimensions.
- Recall of the seven source-adjudicated material findings and false material
  findings after manual normalization.
- Calls, reported tokens, latency, prompt size, and output size.

This is a direct utility comparison. Thresholds are descriptive screens, not a
prerequisite to making calls. Report the full profile. Do not average judges or
fit a score conversion on this sample.

## Execution and failure rules

Run one grouped call per model, context, and question: eight calls total. A
usable judgment is complete schema-valid output for all three answers. Retry
only empty output or a retryable technical failure, at most twice. Never retry
or replace a usable judgment because of its scores. Preserve every attempt.

## Authorization

The user's correction on 2026-08-23 explicitly authorizes these Luna and Terra
calls and supersedes the version 1 stop condition for this direct historical
comparison. Excluded: new candidate answers, new Sol calls, application changes,
promotion, routing, commit, push, deployment, and external communication.
