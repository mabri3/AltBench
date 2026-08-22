# Wave 1C clean interaction-resolution-only replication — Test Protocol, Version 1

Status: **ready to freeze**

## Decision question

Does one narrow interaction-resolution instruction improve `W1C-DENIAL`
without the broader stage-prompt rewrite that confounded the prior retests?

## Decision objective and target population

- Objective: measure legal-quality direction before any prompt or aid promotion.
- Target matter: `W1C-DENIAL` only.
- Target models: Luna Medium and Gemini 3.7 Flash Medium.
- This test cannot establish transfer to another matter or model.
- The observed quality leader is the arm with the higher mean aggregate after
  full dimension, required-item, guard, and material-error review.
- A consistent leader must have a positive paired delta in at least two of
  three replicates and no treatment-caused required-item loss, guard breach, or
  material legal error.

## Primary hypothesis

With identical upstream work and the original scaffold restored, the narrow
interaction-resolution instruction will improve Luna's combined-document
coverage and aggregate score relative to control.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| H2: broader scaffold caused the prior Luna gain | IR-only has little or no repeatable Luna benefit. | Luna mean is near zero or paired signs conflict. |
| H3: sampling caused the prior split | Within-arm variation is as large as or larger than the paired treatment effect. | Wide replicate ranges and unstable paired signs. |
| H4: IR-only harms Gemini by overreach | Gemini treatment adds unsupported timing or outside-law content. | Treatment-only source or accuracy losses recur. |
| H5: no model-specific effect | Both models show the same direction and similar failure pattern. | Aligned paired deltas and item transitions. |

## Experimental unit and eligibility

The causal unit is a matched model-by-replicate pair. Each pair has one fresh
source-free draft and one fresh verified record for each legal path. Those
three upstream artifacts are used unchanged by both downstream arms. There are
three pairs per model and six pairs total.

The one matter is eligible because every scored proposition passes the source
coverage gate. Replicates measure generation stability. They are not distinct
legal matters.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Control | Original nine-stage scaffold. It receives the shared draft, shared verified Regulation B record, shared verified FCRA record, and unchanged interaction packet. | None. |
| Interaction resolution | Same exact inputs and scaffold. At integration, integration verification, and final accounting, append the exact frozen combined-document resolution sentence. | One instruction, repeated at the three downstream preservation points. |

The fixed-fact closure rule is excluded. R7 and related aids are not repaired.

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact `W1C-DENIAL` text in `config-v1.json`. |
| Candidate authority | Original three packets plus exact § 1002.12(b)(1) addendum. |
| Other aids | Unchanged original packet aids, including the known R7/C1/P4 bridge defect. |
| Upstream work | Exact shared draft and both exact shared verified path records within each replicate. |
| Core prompt | `prompts/core-v2.md`. |
| Stage scaffold | Exact resolved strings in `stage-instructions-v1.json`. |
| Common setup correction | Same source-boundary definition in final accounting for both arms. |
| Provider, model, effort | Held within each matched pair; Luna Medium or Gemini Flash Medium. |
| Calls and output budget | Same four downstream calls per arm; 700-word final limit. |
| Judge and rubric | One blind Sol Medium six-answer judgment per candidate model. |

## Source and evaluator gate

Every item and guard must pass `source-coverage-v1.md`. Candidate and judge
receive the same operative authority, including exact § 1002.12(b)(1). The
candidate never receives the private item list, guards, blind map, or answer
key. A failed gate ends the experiment before candidate calls.

## Schedule

Within each replicate, common upstream work runs first. Downstream arm order
alternates. Luna uses control-first, treatment-first, control-first. Gemini
uses treatment-first, control-first, treatment-first. This balances order
across models and replicates. Runs occur in the same execution window.

## Primary endpoint and planned analysis

- Report absolute aggregate and all five dimensions for every answer.
- Report mean, range, and sample standard deviation by model and arm.
- Primary contrast: paired treatment minus control within model and replicate.
- Report mean paired delta, all three pair deltas, positive/negative/tied
  cells, and fraction of available headroom recovered when meaningful.
- Report every required-item transition, guard result, material error,
  omission, changed fact, and citation finding.
- Trace the combined-document result, deadline, reason/factor separation,
  fifth factor, retention, and source boundary through intermediate records.
- A within-arm aggregate range of 4 or more points is evidence that sampling
  variation is material. It does not invalidate the run.
- Do not average this judge with historical or Opus scores.

## Evaluation

Sol Medium receives all six final answers for one candidate model in one call.
The labels A-F mix arms and replicates. The prompt hides model and arm identity.
Sol scores each answer independently before ranking or comparing. The exact
label maps are frozen but are not included in the judge prompt. Luna and
Gemini use separate judge calls so one model's prose does not set the other
model's scoring anchor.

## Failure, retry, and replacement rules

- A usable answer is any non-empty candidate text. Preserve it even if wrapper
  or field parsing fails; record the failure.
- A technical provider failure can retry up to two times, for three attempts
  total, with the exact same messages.
- A failed upstream logical cell prevents both arms for that replicate. It is
  not replaced.
- A failed downstream cell prevents only that arm's final for that replicate.
- A judge technical or schema failure can retry once with the exact prompt,
  map, answers, and schema. No legal content repair is allowed.
- No missing answer receives a quality score.

## Expected resources

| Item | Expected |
|---|---:|
| Candidate logical calls | 78 |
| Candidate calls per model | 39 |
| Final answers | 12 |
| Judge logical calls | 2 |
| Independent reviews | 1 manual trace and judge review after scoring |

Provider retries, tokens, latency, cost, and artifact effort are reported
separately. They do not change legal-quality selection.

## Quality selection and stopping rule

IR-only is directionally supported for a model when its mean paired aggregate
delta is positive, at least two of three paired deltas are positive, and no
treatment-caused item loss, guard breach, or material legal error occurs.
The mechanism is not supported when the mean is nonpositive or paired signs do
not show a majority. A repeated treatment-only source overreach is evidence of
harm. No result from this one question promotes a default. It can only justify
the next bounded matter-level replication or a separate material-repair arm.

A failed setup produces no hypothesis result.

## Authorized scope

The user authorized this exact experiment, its 78 logical candidate calls,
two blind Sol judgments, technical retries, analysis, and local experiment and
control-plane artifacts. Application changes, skill changes, prompt promotion,
commits, pushes, deployment, and additional questions are out of scope.

## Freeze checklist

- [x] Origin record complete.
- [x] Matter and exposure reviewed.
- [x] Source-to-score coverage complete.
- [x] Candidate/evaluator separation verified.
- [x] Models and efforts verified from same-day successful provider use.
- [x] Candidate and judge schemas checked locally and matched to working schemas.
- [x] Schedule and blind labels balanced.
- [x] Expected call counts reconcile.
- [x] Exact inputs and stage instructions ready for hashing.
- [ ] `freeze-manifest-v1.json` status set to `frozen` by the no-call preflight.
