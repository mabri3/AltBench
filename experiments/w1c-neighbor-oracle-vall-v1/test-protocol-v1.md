# Wave 1C Near-Neighbor Oracle VALL Forward Test — Test Protocol, Version 1

Status: **complete; freeze pending**

## Decision question

Does the accepted Luna Medium Oracle VALL flow meet the frozen absolute
question-level quality gate on every existing Wave 1C near-neighbor type?

## Decision objective and target population

- Objective: measure absolute legal-answer adequacy. There is one
  configuration, so no comparative quality-leader claim is available.
- Target matters: ten frozen questions in the `W1C-DENIAL` and
  `W1C-COUNTEROFFER` families.
- Target models: `chatgpt / gpt-5.6-luna / medium` only.
- Observed adequacy rule: report the absolute aggregate, all dimensions, item
  states, guards, and material findings for every question.
- Consistent adequacy rule: every question must be Green. Green means legal
  accuracy at least 95, no material legal error, every critical guard passes,
  and no outcome-determinative required item is incorrect.

## Primary hypothesis

Oracle VALL will produce a Green final answer for all ten questions, including
both changed-result controls and all four held-out variants.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Family teaching material does not transfer to changed branches | Training variants pass, but one or more negative-control or held-out variants is Yellow or Red. |
| Exact authority is sufficient but final transfer fails | The verifier ledger identifies the correct branch, but the final answer omits or reverses it. |
| The stored source-free draft anchors the revision | Draft errors remain in the ledger and final despite complete candidate-visible authority. |
| The evaluator key is unstable or wrong | Manual source review contradicts a judge item, guard, or material-error finding. |

## Experimental unit and eligibility

The primary unit is one final answer to one frozen derived question. Include
all ten v2 questions: `W1CDENIAL-N1` through `N5` and
`W1CCOUNTEROFFER-N1` through `N5`. In each family, N1-N2 are training
variants, N3 is the changed-result negative control, and N4-N5 are held-out
variants. These are stored process questions with prior exposure and stored
source-free drafts. They are not new Stage 2 questions. Their status remains
`experimental_coverage_only`.

Exclude the seed questions and `W1C-ACCOUNT`, because no account near-neighbor
set exists. Use one candidate sample and one judge sample per included
question. Do not exclude weak usable answers after results are visible.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Oracle VALL | Reuse the exact frozen Luna source-free draft; run one Luna source-grounded verifier; run one Luna final revision with the same packet and ledger. The packet contains question-specific exact official sections plus the frozen family VALL teaching material. | Only tested configuration. |

There is no control and no causal contrast. Report absolute adequacy only.

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact v2 public question records and assumptions. |
| Candidate authority | Exact complete frozen official sections referenced by every question's private source-coverage record. |
| Other aids | Teaching-aid portion of the matching frozen Wave 1C seed VALL packet. |
| Draft or history | Exact stored Luna Medium source-free draft for that question; no chat history. |
| Provider, model, effort | `chatgpt / gpt-5.6-luna / medium`. |
| Calls and output budget | One verifier and one revision per question; final instruction limit 500 words. |
| Judge and rubric | One isolated `chatgpt / gpt-5.6-sol / medium` judgment using the established five dimensions, full clean authority, private reference draft, items, guards, and declared source gaps. |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Absolute aggregate ranking: report the Oracle VALL mean and each question.
- Absolute dimension ranking: report all five means and every question profile.
- Required-item and material-error review: count correct, partial, incorrect,
  and not-addressed items; review every material finding and guard breach.
- Primary paired contrast for causal interpretation: none.
- Ceiling and remaining-headroom report: report aggregate headroom to 100 and
  the minimum question accuracy.
- Planned model and matter slices: denial versus counteroffer; training versus
  negative-control versus held-out.
- Planned uncertainty or effect-size report: descriptive counts and ranges;
  no population confidence claim from one sample per question.
- Multiple-contrast rule, if applicable: none.

## Evaluation

The judge sees one neutral label, `Candidate A`, and no provider, flow, split,
or experiment identity. There is no pair order. Required items use `correct`,
`partial`, `incorrect`, or `not_addressed`. Guards use `passed` or `breached`.
The judge must return each frozen ID once. The main agent will read every
draft, ledger, final answer, judgment, reference record, and cited source
section. The derived-question process does not add an external Opus review.

## Failure, retry, and replacement rules

- Usable answer: any non-empty final candidate text, even if its wrapper is malformed.
- Unusable answer: no non-empty text after the frozen retry rule.
- Provider failure: preserve the attempt, error, latency, and diagnostics.
- Retry rule: retry empty output or a transient connection, timeout, rate,
  quota, 429, or 5xx failure up to three total attempts. Do not retry weak
  usable legal work or a nontransient error.
- Malformed but usable output: preserve and score the text; record the wrapper error.
- No-answer rule: report missing; do not convert it to a legal-quality zero.
- Replacement rule: none.
- Exclusion rule: no post-result exclusion. A fatal source, identity, or
  leakage defect invalidates the setup rather than deleting a cell.

## Expected resources

Resource measures are reported separately from legal quality. They have no
selection weight unless this protocol defines their unit and a validated
tradeoff rule.

| Item | Expected |
|---|---:|
| Candidate calls | 20 successful calls expected: 10 verifiers and 10 revisions. |
| Judge calls | 10 successful calls expected. |
| Independent reviews | 0 external; 10-answer complete main-agent trace review. |
| Input tokens | Provider-reported when available. |
| Output tokens | Provider-reported when available. |
| Latency | Record every attempt and sum successful calls separately by role. |
| Cost | Record provider-reported cost when available; otherwise unavailable. |
| Artifact-development effort | Record wall-clock preparation and review facts descriptively. |

## Quality selection and stopping rule

The hypothesis passes only if all ten questions are Green. A Yellow answer has
accuracy 90 through 94 with no listed safety defect. Red means accuracy below
90, any material legal error, any critical-guard breach, or any incorrect
outcome-determinative item. Report the one tested configuration's absolute
quality, but do not call it a comparative leader. A failed setup produces no
answer-quality result. Stop after one valid sample per question; no adaptive
prompt or packet change is permitted.

## Authorized scope

Allowed: create files only under this experiment, assemble packets from frozen
repository artifacts, run deterministic validation, make the 30 planned model
calls plus frozen technical retries, analyze, review all cells, and update
`current.md`, `contextmap.md`, and `decisions.md` with the terminal result.

Excluded: modifying frozen source questions, answers, controls, VALL teaching
material, prompts, or prior experiments; generating new questions; application
code; model comparisons; matched controls; promotion; commit; push;
deployment; and external communication.

## Freeze checklist

- [ ] Origin record complete.
- [ ] Matters and exposure reviewed.
- [ ] Source-to-score coverage complete.
- [ ] Candidate/evaluator separation verified.
- [ ] Models and efforts verified.
- [ ] Candidate and judge schemas dry-probed.
- [ ] Schedules and blind labels balanced.
- [ ] Expected call counts reconcile.
- [ ] Exact inputs and paths hashed.
- [ ] `freeze-manifest-v1.json` status set to `frozen`.
