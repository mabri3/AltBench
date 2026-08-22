# Polaris Raw Regulation B Baseline — Test Protocol, Version 1

Status: **prepared; freeze requires successful probes**

## Decision question

What is Polaris's raw legal-answer quality on the 20 frozen Regulation B
matters when it receives no authority or teaching packet?

## Decision objective and target population

- Objective: measure the absolute raw quality profile for Polaris.
- Target matters: RB-01 through RB-10, RB-12, RB-14, RB-15, RB-18, RB-19,
  and RB-21 through RB-25.
- Target model: `polaris / polaris-advisor / default`.
- Observed quality-leader rule: not applicable; there is one condition.
- Consistent quality-leader rule: not applicable; one candidate sample per
  matter cannot prove stability.

## Primary hypothesis

Polaris will return a usable answer for all 20 matters and achieve an absolute
aggregate of at least 80 with no repeated critical-guard failure.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Raw model capability is uneven by rule family | Scores and material findings cluster by one or more five-matter source families. | Report every matter and family; do not rely only on the pooled mean. |
| Single-sample generation noise drives the result | A later repeat changes scores materially. | Not isolated here; one sample is only a baseline. |
| Judge error distorts the score | Stored answer and authority contradict a material finding. | Manually review all material findings before accepting the score. |

## Experimental unit and eligibility

The primary unit is one distinct frozen matter. There are 20 units and one
candidate sample per unit. These questions are previously exposed to other
models, so the result measures Polaris baseline coverage, not new-question
generalization. No item or outlier is removed after scores are visible.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| P0 | Exact core prompt plus matter and fixed facts; one Polaris call. No sources, rules, casebook, playbook, tools, verifier, history, or research. | Single raw condition. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact normalized text copied from four frozen suites; only the obsolete “supplied authority” scope line is replaced with a neutral Regulation B scope line. |
| Candidate authority | None by explicit user direction. |
| Other aids | None. |
| Draft or history | None. |
| Provider, model, effort | Polaris / polaris-advisor / default. |
| Calls and output budget | One candidate call per matter; no automatic repair call. |
| Judge and rubric | One isolated blind Sol Medium absolute score per usable answer; existing five dimensions and weights. |

## Source and evaluator gate

This is an explicit raw-capability exception to candidate-visible source
coverage. The candidate intentionally receives no authority. Evaluator-only
oracle text supports all 160 scored items and guards. The judge is told about
the unequal source access and scores only the answer text. The result cannot
support a source-groundedness claim.

## Primary endpoint and planned analysis

- Report P0's mean absolute aggregate and all five mean dimensions.
- Report all 20 matter scores and the four five-matter family means.
- Review all judge material findings and every apparent guard breach.
- There is no paired causal contrast.
- Report calls, failures, latency, available usage, and answer length
  separately.

## Evaluation

After each Polaris answer, one Sol Medium call sees it only as Candidate A. It
receives exact evaluator authority, eight private required items, and the guard.
The candidate never sees those controls. All calls run candidate then judge,
one matter at a time. Manual review covers all material findings and guards.

## Failure, retry, and replacement rules

- Usable answer: any non-empty provider text, including prose outside JSON.
- Unusable answer: empty output.
- Provider failure: connection, timeout, rate limit, unavailable endpoint, or
  other transport failure.
- Retry rule: one retry only for a recorded transient provider failure.
- Malformed but usable output: preserve and score the text.
- No answer: preserve it and do not score it as zero.
- Replacement: never replace a weak usable answer.
- Exclusion: no post-score exclusion.

## Expected resources and stopping rule

- 20 sequential Polaris calls.
- 20 sequential Sol Medium judgments when every answer is usable.
- One small Polaris endpoint probe and one judge-schema probe before freeze.
- Stop with a failed setup if credentials, probes, hashes, counts, or evaluator
  authority fail. Otherwise complete all recoverable cells, analysis, and
  manual review.

## Authorized scope

Experiment-local preparation, credential check, probes, 20 sequential Polaris
calls, 20 Sol Medium scores, allowed retries, analysis, manual review, results,
and required control-plane updates. No packet call, application edit, routing,
default change, commit, push, or deployment.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and exposure reviewed.
- [x] Evaluator source coverage complete; candidate no-source exception explicit.
- [x] Candidate/evaluator separation verified.
- [x] Exact candidate and judge models verified.
- [x] Candidate endpoint and judge schema dry-probed.
- [x] Strict sequential matter order frozen.
- [x] Expected call counts reconcile.
- [x] Exact inputs and paths hashed.
- [x] `freeze-manifest-v1.json` status set to `frozen`.
