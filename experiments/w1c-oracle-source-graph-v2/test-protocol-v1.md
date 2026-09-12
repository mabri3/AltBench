# Wave 1C Oracle Source Graph Applicability Probe — Audit-Driven Repair Loop — Test Protocol, Version 1

Status: **designing**

## Decision question

Can a graph-closed, strict-schema, audit-driven repair loop produce a supported
source graph and improve the matched Luna Medium final answer?

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer,
  unless another objective is stated explicitly.
- Target matters: W1C-DENIAL, W1C-COUNTEROFFER, W1C-ACCOUNT.
- Target models: Sol High graph/repair/audit/analysis and Luna Medium final.
- Observed quality-leader rule: rank absolute weighted quality first, then inspect the full dimension profile, required items, guards, and material errors.
- Consistent quality-leader rule: a leader must remain best across the target matters without an accuracy loss, new material error, guard breach, independent-path loss, or failed ledger-to-final transfer.

## Primary hypothesis

After a real repair loop, at least one graph will pass the all-supported audit;
among eligible passing questions, treatment will have the higher aggregate
without accuracy loss, new material error, guard breach, independent-path loss,
or failed ledger-to-final transfer.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Oracle excerpts are not structurally closed. | Closure audit fails before calls. | Structural packet audit. |
| Schema permits unstable shapes. | Strict fixtures reject malformed or extra structures. | Contract tests. |
| Edge vocabulary cannot express statutory structure. | Audits require unsupported relations or missing common parents. | Audit findings. |
| Sol High cannot repair from exact findings. | Repair messages differ but audits still fail. | Repair diff and audit sequence. |
| All-supported gate is too brittle. | A substantively adequate graph is marked revise without source defect. | Interpretation only; gate is not weakened. |

## Experimental unit and eligibility

One fresh paired sample per question whose graph passes. Failed graph questions
receive no candidate or judge calls. These are reviewed base questions, not
held-out transfer. No Version 1 outputs enter candidate context.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Control | Exact graph-closed authority packet + question and facts + fresh Sol High structured analysis → Luna Medium final. | No graph intermediate. |
| Treatment | Same inputs + passing graph + fresh Sol High applicability ledger → Luna Medium final. | Graph-ledger intermediate. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | |
| Candidate authority | Exact V2 graph-closed packet plus the same question/facts for both arms |
| Other aids | Control: fresh Sol High structured analysis. Treatment: fresh Sol High applicability ledger from the passing graph. |
| Draft or history | None; isolated fresh call histories |
| Provider, model, effort | Sol High `chatgpt/gpt-5.6-sol/high`; Luna Medium `chatgpt/gpt-5.6-luna/medium`; judge `chatgpt/gpt-5.6-sol/medium` |
| Calls and output budget | One graph build plus at most three repairs and one audit per version; two intermediate calls, two final calls, and one blind judge per passing question |
| Judge and rubric | Same frozen five-dimension judge and W1C required items/guards as Version 1 |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Absolute aggregate ranking:
- Absolute dimension ranking:
- Required-item and material-error review:
- Primary paired contrast for causal interpretation:
- Ceiling and remaining-headroom report:
- Planned model and matter slices:
- Planned uncertainty or effect-size report:
- Multiple-contrast rule, if applicable:

## Evaluation

Randomize neutral Candidate A/B labels per question. Score both independently
before comparison. Use the Version 1 weights: accuracy 30%, coverage 25%,
usefulness 20%, source support 15%, communication 10%. Keep required items,
critical guards, material errors, graph-to-ledger transfer, and intermediate-to-
final transfer separate. A graph question is eligible only if every graph node
and edge is supported.

## Failure, retry, and replacement rules

- Usable answer: non-empty final model text, including text with wrapper or schema diagnostics.
- Unusable answer: no final text.
- Provider failure: record the error and retry only under the frozen retry policy.
- Retry rule: retry transient provider errors; do not repair wrapper failures by hidden model calls.
- Malformed but usable output: preserve and display the text; record the parse failure.
- No-answer rule: only no final output fails an arm; a failed graph question gets no answer calls.
- Replacement rule: none.
- Exclusion rule: exclude only cells that did not meet the explicit eligibility gate, with the reason recorded.

## Expected resources

Resource measures are reported separately from legal quality. They have no
selection weight unless this protocol defines their unit and a validated
tradeoff rule.

| Item | Expected |
|---|---:|
| Candidate calls | |
| Judge calls | |
| Independent reviews | |
| Input tokens | |
| Output tokens | |
| Latency | |
| Cost | |
| Artifact-development effort | |

## Quality selection and stopping rule

Rank the absolute aggregate and full dimension profile. Review all required
items, guards, and material errors. Report matter slices and resource measures
separately. A failed setup produces no hypothesis result. Stop a question after
two consecutive repairs fail to reduce revise/reject findings, unsupported
repair changes a supported item, or source closure fails.

## Authorized scope

Allowed: this experiment directory, frozen reviewed source artifacts, no-call
tests, up to four graph versions per question, eligible answer/judge calls, and
the required local records. Excluded: application work, promotion, replication,
commit, push, deployment, external review, and unrelated experiment edits.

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
