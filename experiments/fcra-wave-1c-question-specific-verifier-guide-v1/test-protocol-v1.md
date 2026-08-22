# Wave 1C question-specific verifier guide — Test Protocol, Version 1

Status: **frozen and executed without deviation**

## Decision question

Does the frozen question-specific guide repair denial causation and account permissible purpose without losing counteroffer quality or single-law safety?

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer,
  unless another objective is stated explicitly.
- Target matters: `W1C-DENIAL`, `W1C-COUNTEROFFER`, `W1C-ACCOUNT`, `RB-02`, and `FCRA-AN-01`.
- Target models: Luna Medium only.
- Observed quality-leader rule: higher absolute aggregate and stronger dimension profile.
- Consistent quality-leader rule: positive or non-harmful direction in all five cells, no treatment-caused material error, and repair of the named denial/account branches.

## Primary hypothesis

The guide repairs both named branches, retains the counteroffer gain, and causes no single-law material loss.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Guide merely adds another sampled answer. | Named verifier errors remain or new errors appear. | Verifier-to-final trace and paired item changes. |
| Irrelevant entries distract single-law work. | RB-02 or FCRA-AN-01 loses material content. | Single-law safety pairs. |

## Experimental unit and eligibility

One matched stored-control/new-treatment pair per frozen question. No repetition, Statement A, Statement B, VALL, Gemini, routing, or application work.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Control | Exact stored final from the prior exact-authority flow. | None. |
| Treatment | Exact stored draft, exact authority, original verifier plus the frozen question-ID guide, and unchanged revision. | Guide only. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact prior frozen values. |
| Candidate authority | Exact prior question-specific official authority; identical for judge. |
| Other aids | Only the guide in treatment; no VALL material. |
| Draft or history | Exact prior draft per question. |
| Provider, model, effort | `chatgpt / gpt-5.6-luna / medium`. |
| Calls and output budget | Two treatment calls per question; original schemas and limits. |
| Judge and rubric | One same-call blind pair per question, `gpt-5.6-sol / medium`. |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Absolute aggregate ranking: guide versus stored control over five questions.
- Absolute dimension ranking: all five dimensions per arm.
- Required-item and material-error review: compare all statuses and trace every
  treatment-caused loss or error through verifier and final.
- Primary paired contrast for causal interpretation: guide minus stored control within each same-call judgment.
- Ceiling and remaining-headroom report: report both arms' distance from 100.
- Planned model and matter slices: combined-law and single-law means, plus all
  five question-level pairs. No cross-model slice.
- Planned uncertainty or effect-size report: paired mean, sample standard
  deviation, and positive, negative, and tied pair counts.
- Multiple-contrast rule, if applicable: none; this is one treatment contrast.

## Evaluation

Balanced neutral labels. Sol scores each candidate independently before comparison. Manual review traces every changed item through verifier and final.

## Failure, retry, and replacement rules

- Usable answer: any nonempty candidate text.
- Unusable answer: no nonempty final output.
- Provider failure: technical error or empty output.
- Retry rule: up to three technical attempts; never replace weak usable text.
- Malformed but usable output: preserve and judge it.
- No-answer rule: retain the cell as a no-answer failure and judge the other
  usable answer when possible.
- Replacement rule: no replacement of a weak usable answer.
- Exclusion rule: exclude no planned cell after seeing quality results.

## Expected resources

Resource measures are reported separately from legal quality. They have no
selection weight unless this protocol defines their unit and a validated
tradeoff rule.

| Item | Expected |
|---|---:|
| Candidate calls | 10 |
| Judge calls | 5 |
| Independent reviews | 1 complete manual review |
| Input tokens | |
| Output tokens | |
| Latency | |
| Cost | |
| Artifact-development effort | One bounded guide and experiment-local scripts |

## Quality selection and stopping rule

The higher aggregate and stronger full dimension profile identify the observed
quality leader. Treatment advances only if it repairs denial and account,
retains counteroffer quality, causes no material single-law loss, and creates
no treatment-caused material error. A failed setup produces no hypothesis
result.

## Authorized scope

Allowed: this experiment directory, control-plane records, ten Luna Medium
candidate successes, five Sol Medium judgments, and technical retries under the
rule above. Excluded: Statements A and B, VALL, Gemini, routing, repetitions,
application work, promotion, replication, commit, push, and deployment.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and exposure reviewed.
- [x] Source-to-score coverage complete.
- [x] Candidate/evaluator separation verified.
- [x] Models and efforts verified.
- [x] Candidate and judge schemas dry-probed.
- [x] Schedules and blind labels balanced.
- [x] Expected call counts reconcile.
- [x] Exact inputs and paths hashed.
- [x] `freeze-manifest-v1.json` status set to `frozen`.
