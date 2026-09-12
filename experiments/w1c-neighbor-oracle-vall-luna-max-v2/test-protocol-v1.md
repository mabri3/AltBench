# Wave 1C Near-Neighbor Oracle VALL Luna Max Comparison V2 — Test Protocol, Version 1

Status: **complete; freeze pending**

## Decision question

Does changing only Luna reasoning effort from Medium to Max improve the exact
Oracle VALL flow on all ten stored Wave 1C near-neighbor questions?

## Decision objective and target population

- Objective: select the configuration that produces the best legal answers.
- Target matters: ten stored `experimental_coverage_only` Wave 1C denial and
  counteroffer neighbors.
- Target models: `chatgpt / gpt-5.6-luna` at Medium and Max effort.
- Observed quality-leader rule: higher mean absolute aggregate, with the full
  dimension profile, paired preferences, items, and material findings shown.
- Consistent quality-leader rule: the observed leader has no new material
  error or guard breach, is not worse in either family or any split, and every
  question is Green.

## Primary hypothesis

Luna Max will outscore Luna Medium on mean aggregate, introduce no new material
legal error or guard breach, and produce a Green answer for all ten questions.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| More effort changes style but not law | Aggregate and accuracy are flat while length or communication changes. | Legal dimensions and items remain unchanged despite longer answers. |
| More effort amplifies a wrong verifier branch | Max loses cells where the verifier selects the wrong path. | Max creates or preserves material branch errors that Medium avoided. |
| Max improves selection but final transfer remains weak | Max ledgers repair errors, but finals omit or reverse them. | Ledger-to-final review shows correct Max intermediate work and wrong Max finals. |
| Judge pair preference drives small deltas | Numeric deltas do not match item and guard changes. | Manual review rejects the judge's material findings or ranking. |

## Experimental unit and eligibility

One experimental unit is one Medium/Max answer pair for one frozen question.
Include the same ten version 1 questions. N1-N2 are training variants, N3 is a
changed-result control, and N4-N5 are holdouts within each family. Reuse the
exact stored Medium final. Generate one fresh Max sample. These questions are
previously tested and are not evidence of unseen generalization. Exclude seed
questions and account because no account near-neighbor set exists.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Medium control | Exact stored Medium verifier-plus-revision final from version 1. | None; frozen control. |
| Max treatment | Fresh verifier and revision from the exact same draft, packet, prompts, and model, with effort set to Max for both calls. | Candidate reasoning effort only. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact version 1 records and hashes. |
| Candidate authority | Exact question-specific Oracle official sections. |
| Other aids | Exact family VALL teaching suffix. |
| Draft or history | Exact stored source-free draft; no chat history. |
| Provider and model | `chatgpt / gpt-5.6-luna`; effort is the named factor. |
| Calls and output budget | One verifier and one revision; same schemas and 500-word final instruction. |
| Technical execution | Candidate concurrency two; 1,200-second per-call timeout; retry text includes `timeout` and `timed out`. These mechanics do not change candidate content. |
| Judge and rubric | One blind paired `chatgpt / gpt-5.6-sol / medium` judgment using the same authority, reference, items, guards, weights, and score scale. |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Absolute aggregate ranking: Medium and Max means, then every question.
- Absolute dimension ranking: all five means for both efforts.
- Required-item and material-error review: all transitions, every new loss,
  every guard breach, and all material errors.
- Primary paired contrast for causal interpretation: Max minus Medium
  aggregate and dimension deltas on the ten exact question pairs.
- Ceiling and remaining-headroom report: absolute means and headroom to 100.
- Planned model and matter slices: denial, counteroffer, training,
  changed-result, and holdout.
- Planned uncertainty or effect-size report: mean paired delta, sample standard
  deviation, positive/negative/zero cells, and paired preferences. One sample
  per question does not support a population confidence claim.
- Multiple-contrast rule: none.

## Evaluation

Max is Candidate A in five cells and Candidate B in five cells. The judge sees
no model, effort, arm, split, runtime, or experiment identity. It scores each
candidate independently before comparing them. Items use `correct`, `partial`,
`incorrect`, and `not_addressed`; guards use `passed` or `breached`. The main
agent reads every Medium final, Max draft, Max ledger, Max final, paired
judgment, private reference, and relevant official source. No external Opus or
lawyer review occurs.

## Failure, retry, and replacement rules

- Usable answer: any non-empty final candidate text.
- Unusable answer: no non-empty output after the frozen retry rule.
- Provider failure: preserve the attempt, error, latency, and diagnostics.
- Retry rule: retry empty output or transient connection, timeout, rate,
  quota, 429, or 5xx failure up to three total attempts. Never retry weak
  usable legal work or a nontransient error.
- Malformed but usable output: preserve and score the text; record the wrapper
  error.
- No-answer rule: report missing; do not assign a legal-quality zero.
- Replacement rule: none.
- Exclusion rule: no post-result exclusion. A fatal frozen-input, source,
  identity, or leakage defect invalidates setup.

## Expected resources

Resource measures are reported separately from legal quality. They have no
selection weight unless this protocol defines their unit and a validated
tradeoff rule.

| Item | Expected |
|---|---:|
| Candidate calls | 20 fresh Max calls: 10 verifiers and 10 revisions. |
| Judge calls | 10 fresh paired judgments. |
| Independent reviews | 0 external; complete main-agent review. |
| Input tokens | Provider-reported when available. |
| Output tokens | Provider-reported when available. |
| Latency | Record every attempt and sum successful calls by role. |
| Cost | Provider-reported when available; otherwise unavailable. |
| Artifact-development effort | Report setup and review facts descriptively. |

## Quality selection and stopping rule

The higher mean aggregate is the observed quality leader. The full profile,
paired preferences, item transitions, and material findings remain visible.
Max is a consistent leader only if it introduces no material loss, is not
worse in a planned family or split, and every Max question is Green. Resource
use has no quality weight. A failed setup yields no effort result. Stop after
one valid Max sample and one paired judgment per question; do not adapt prompts
or packets after results appear.

## Authorized scope

Allowed: files inside this new experiment, exact version 1 input and control
reuse, 20 Max calls, 10 paired judge calls, frozen technical retries, complete
analysis, manual review, and control-plane updates. Excluded: changes to prior
experiments, questions, packets, prompts, judge policy, models other than the
named effort change, application code, promotion, commits, pushes, deployment,
external communication, and new questions.

V1 is excluded from the quality analysis. Do not reuse its one successful Max
verifier or pool any V1 call with V2.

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
