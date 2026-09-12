# Sol High Branch-Admission Prompt Ablation — Test Protocol, Version 1

Status: **frozen; not run**

## Decision question

Should AltBench retain the exact branch-admission mutation as the observed quality leader on the selected diagnostic cells, or reject it and preserve the current graph messages?

## Decision objective and target population

- Objective: select the tested configuration that produces the best legal answers on the five strict cells.
- Target matters: W1C-COUNTEROFFER, FC-18, FC18-N2, and FC18-N1. W1C-ACCOUNT is a sensitivity cell.
- Target models: Sol High graph generation followed by Luna Medium final generation.
- Observed quality-leader rule: rank by absolute strict mean weighted aggregate and the complete five-dimension profile, then apply every frozen safety and branch-preservation rule.
- Consistent quality-leader rule: not available from one fresh matched run. No consistency or default claim is permitted.

## Primary hypothesis

A narrow branch-admission rule will remove the unsupported generic Regulation V coverage caveat in W1C-COUNTEROFFER without removing useful legal-application rules or the controlling FC-18 and FC18-N2 branches, without lowering strict mean aggregate or legal accuracy, and without new material errors or guard breaches.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| The caveat is model-sample variation, not prompt-linked over-admission. | Fresh control may omit it, or treatment may retain it. | Compare fresh matched maps and finals. |
| Narrow admission will still over-prune controlling branches. | FC-18 or FC18-N2 loses collection, transfer, repurchase, or refurnishing structure. | Inspect every map and final against frozen items and guards. |
| The graph improves but Luna transfer fails separately. | Treatment map is correct, but its final loses or reverses it or adds unsupported content. | Compare exact map-to-final adherence in each arm. |

## Experimental unit and eligibility

The primary units are five strict diagnostic cells. Two are prompt versions of the same FC18-N2 matter and are not counted as two distinct matters in sensitivity analysis. W1C-ACCOUNT is a sixth sensitivity cell. All six exact frozen cells are included. There is one fresh matched sample per arm. No held-out question or answer is used. Derived questions remain `experimental_coverage_only`.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Control | Exact current per-cell graph messages → fresh Sol High graph → exact frozen final messages with only the embedded map replaced → fresh Luna Medium answer. | None. |
| Treatment | Same process, with only the exact branch-admission mutation applied to each graph system message. | Branch admission only. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact six frozen cells from the prior relevance experiment. |
| Candidate authority | Exact same source packets and source IDs. |
| Other aids | Exact same schemas and non-system candidate messages. |
| Draft or history | Exact same final-stage messages; only embedded fresh map replacement differs. |
| Provider, model, effort | Graph: `chatgpt / gpt-5.6-sol / high`; final: `chatgpt / gpt-5.6-luna / medium`. |
| Calls and output budget | One fresh graph and one fresh final per cell and arm. Same schemas. |
| Judge and rubric | One blind paired `chatgpt / gpt-5.6-sol / medium` judgment per cell; same items, guards, dimensions, and 30/25/20/15/10 weights. |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Absolute aggregate ranking: compare strict means and report every cell and arm.
- Absolute dimension ranking: report accuracy, coverage, usefulness, support, and communication for every cell and arm.
- Required-item and material-error review: report all item transitions, guards, errors, adherence, unsupported additions, and lost or reversed graph conclusions.
- Primary paired contrast: treatment minus control within each cell.
- Ceiling and remaining-headroom report: report absolute score and headroom; do not use a raw-point promotion threshold.
- Planned model and matter slices: one model lane; report strict, all-cell, and distinct-question sensitivity.
- Planned uncertainty: one-run matched ablation; no adaptive stability or unseen-transfer claim.
- Multiple-contrast rule: the two FC18-N2 prompt versions remain separate strict cells but count as one matter in distinct-question sensitivity.

## Evaluation

Use the exact balanced blind-label schedule from the prior relevance experiment. The judge scores both candidates independently before comparison. It returns every required item and critical guard in order, all five dimensions, weighted aggregate, material findings, and map-to-final adherence. Manual reconciliation inspects every map, final, item, guard, and material judge finding. This is evaluator-only reconciliation, not lawyer office review.

## Failure, retry, and replacement rules

- Usable answer: any non-empty final answer; weak usable work is preserved and never retried.
- Unusable answer: empty final output; a graph is unusable if empty, non-JSON, or missing a required top-level key.
- Provider failure: timeout, rate limit, connection reset, or provider 502–504.
- Retry rule: retry only an unusable graph, empty final, invalid judge wrapper, timeout, rate limit, connection reset, or provider 502–504; at most three attempts total.
- Malformed but usable output: preserve non-empty final text even if answer-wrapper parsing fails.
- No-answer rule: preserve the failure and do not assign a legal-quality zero.
- Replacement rule: never replace a weak usable answer.
- Exclusion rule: no post-result exclusion or outlier removal.

## Expected resources

Resource measures are reported separately from legal quality. They have no
selection weight unless this protocol defines their unit and a validated
tradeoff rule.

| Item | Expected |
|---|---:|
| Candidate calls | 24: 12 graphs and 12 finals |
| Judge calls | 6 blind paired judgments |
| Independent reviews | 1 complete manual artifact reconciliation |
| Input tokens | Reported after run if available |
| Output tokens | Reported after run if available |
| Latency | Reported after run |
| Cost | Reported after run if provider supplies it |
| Artifact-development effort | One bounded prompt-only experiment |

## Quality selection and stopping rule

Select the observed quality leader from the five strict cells by absolute weighted aggregate and the complete dimension profile. Also report every required-item transition, material error, guard result, and map-to-final adherence finding. Do not let a mean hide a weak cell.

The hypothesis is supported only if all nine user-frozen conditions pass: counteroffer caveat removal; preservation of two valid paths and one-way substitution; strict mean aggregate not lower; strict mean accuracy not lower; no strict Green-to-Red; no treatment-caused material error; no treatment-caused guard breach; all controlling FC-18 and FC18-N2 collection, transfer, repurchase, and refurnishing branches retained; and W1C-ACCOUNT does not materially worsen.

The hypothesis is falsified by any new strict material error or guard breach, any lost controlling FC-18 or FC18-N2 branch, another direct-collection error, or persistence of the counteroffer caveat without a compensating quality improvement.

Color each cell and arm as Green when accuracy is at least 95 with no material error, guard breach, or incorrect outcome-determinative item; Yellow for accuracy 90–94 with the same safety conditions; otherwise Red.

Stop after this one mutation and one matched run. A failed setup produces no hypothesis result. No consistency, stability, unseen-transfer, production-validity, or lawyer-approval claim is permitted.

## Authorized scope

Allowed: files inside this new experiment, 30 planned fresh calls, rule-compliant retries, complete analysis, manual reconciliation, and consequential updates to `current.md`, `contextmap.md`, and `decisions.md`.

Not authorized: changes to completed experiments, repository-wide prompts, application code, final-answer prompts, questions, facts, sources, schemas, evaluator packages, required items, guards, models, efforts, held-outs, a second mutation, commits, pushes, deployment, routing, or product promotion.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and exposure reviewed.
- [x] Source-to-score coverage complete.
- [x] Candidate/evaluator separation verified.
- [x] Models and efforts verified by no-call preflight.
- [x] Candidate and judge schemas verified by no-call preflight.
- [x] Schedules and blind labels balanced.
- [x] Expected call counts reconcile.
- [x] Exact inputs and paths ready to hash after all checks passed.
- [x] `freeze-manifest-v1.json` ready for atomic freeze before calls.
