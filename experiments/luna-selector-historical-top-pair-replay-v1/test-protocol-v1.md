# Luna Selector Historical Top-Pair Replay V1 — Test Protocol, Version 1

Status: **frozen**

## Decision question

Can the Luna Medium Partner selector reliably choose the frozen answer with the
higher historical blind Sol Medium aggregate score when it sees the two best
historical answers from each compatible packet-tournament cell?

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer,
  unless another objective is stated explicitly.
- Target matters: 56 non-tied historical model–matter–repetition cells from
  five completed Regulation B packet tournaments.
- Target models: historical Luna Medium and Gemini Flash Medium answer lanes;
  Luna Medium is the new selector in every cell.
- Observed quality-leader rule: the stored higher primary Sol Medium aggregate
  is the target answer for that cell.
- Consistent quality-leader rule: not tested. This is a retrospective
  selection-agreement screen, not a new answer-quality ranking.

## Primary hypothesis

Luna selects the stored higher-scoring answer in at least 45 of 56 non-tied
cells, without a material position imbalance.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Position or style bias | Luna favors one label or a longer answer | Target labels are 28/28; report side and length slices. |
| Shared model/judge preference | Luna agrees with the prior Sol score but not legal quality | This replay cannot distinguish it; a new blind judge or lawyer review is required. |
| Packet-anchor bias | Luna prefers an answer with a particular aid pattern | Arm identities are withheld; both answers receive the same official authority. |

## Experimental unit and eligibility

The unit is one original primary-judge cell. The schedule includes every valid
non-tied top-two aggregate pair from the five named compatible tournaments.
Exact repeated candidate samples in R2 and R3 remain separate stability cells.
Cells tied on the original aggregate are excluded because they cannot test a
higher-score selection. The latest FCRA screen is excluded because its Sol
numeric scale was invalid for pooled use.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Historical winner | Frozen answer with the higher original Sol Medium aggregate | Answer content |
| Historical challenger | Frozen answer with the next-highest original Sol Medium aggregate | Answer content |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact historical candidate-visible question text in `schedule-v1.json` |
| Candidate authority | Exact historical official-authority prefix in `schedule-v1.json`; no aids, drafts, or evaluator controls |
| Other aids | None supplied to the selector |
| Draft or history | Frozen final answers only; no prior scores, arm names, or judge comments |
| Provider, model, effort | New selector: `chatgpt / gpt-5.6-luna / medium` |
| Calls and output budget | One structured selector call per cell; no retry for weak usable output |
| Judge and rubric | Historical blind Sol Medium aggregate is the target label; no new judge call |

## Source and evaluator gate

All selection inputs and legal source packets must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Primary endpoint: exact match with the higher historical aggregate.
- Historical quality score of selected answer: its frozen aggregate and five
  dimension scores; do not call these new scores.
- Primary contrast: selected aggregate minus challenger aggregate.
- Planned slices: source experiment, answer lane, R2/R3 repeat, label position,
  and historical score-gap band.
- Report selection count, percentage, Wilson interval, selected-versus-best
  score retention, and losses. No post-hoc exclusions.

## Evaluation

The schedule assigns the higher historical score to Candidate A in 28 cells and
Candidate B in 28 cells. Luna sees question, candidate-visible official
authority, and neutral answer labels only. It does not see historical packet
names, scores, evaluator controls, judge reasoning, rankings, or answer paths.
Manual review classifies any selection loss using the frozen answer pair and
stored original judge findings. No new legal quality judgment is generated.

## Failure, retry, and replacement rules

- Usable answer: valid JSON with one valid label and at least 20 characters of reasoning.
- Unusable answer: empty output, invalid JSON, invalid label, or missing reasoning.
- Provider failure: preserve the failed attempt and record the cell missing.
- Retry rule: none. A failed cell is reported, not replaced.
- Malformed but usable output: not applicable; output must validate the frozen schema.
- No-answer rule: missing, not scored as a legal-quality zero.
- Replacement rule: none.
- Exclusion rule: only pre-frozen tied primary-score cells and the invalid-scale FCRA screen.

## Expected resources

Resource measures are reported separately from legal quality. They have no
selection weight unless this protocol defines their unit and a validated
tradeoff rule.

| Item | Expected |
|---|---:|
| Candidate calls | 56 Luna selector calls |
| Judge calls | 0 new calls |
| Independent reviews | 0 new reviews |
| Input tokens | Provider-reported where available |
| Output tokens | Provider-reported where available |
| Latency | Measured per selector call |
| Cost | Provider-reported where available |
| Artifact-development effort | Reported descriptively |

## Quality selection and stopping rule

The run passes its bounded selection screen at 45/56 correct or more and no
label side differs by more than 15 percentage points. A passed screen supports
only selection agreement with old Sol Medium scores. It cannot make an
application-default decision, validate the old score as legal truth, or prove
that the selected answer is globally best. A failed setup gives no result.

## Authorized scope

Authorized: prepare, freeze, preflight, 56 Luna Medium selector calls, analysis,
manual review, and results artifacts in this experiment folder. Not authorized:
new answer generation, new judge calls, packet changes, application work,
promotion, commit, push, or deployment.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and exposure reviewed.
- [x] Source-to-score coverage complete.
- [x] Candidate/evaluator separation verified.
- [x] Models and efforts verified from the immediately prior selector run.
- [x] Schema reused from the immediately prior selector run.
- [x] Schedules and blind labels balanced.
- [x] Expected call counts reconcile.
- [x] Exact inputs and paths hashed.
- [x] `freeze-manifest-v1.json` status set to `frozen`.
