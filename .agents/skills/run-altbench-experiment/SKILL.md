---
name: run-altbench-experiment
description: Design, preflight, run, analyze, review, or extend an AltBench legal experiment with a consistent evidence-led record. Use only in the AltBench repository when a request concerns an experiment, ablation, benchmark, rerun, replication, hypothesis, failure analysis, model comparison, judge comparison, treatment promotion, or next experiment.
---

# Run an AltBench experiment

Create a result that another task can audit without chat history. Treat the
experiment as a decision test, not as a sequence of model calls.

## Start with the request boundary

Classify the request as one or more of:

- discuss or diagnose;
- design and scaffold;
- run an already authorized frozen protocol;
- analyze stored artifacts;
- independently review a blind package;
- plan a replication.

Do not turn design approval into run approval. Do not make candidate calls,
change the application, promote a treatment, or start a replication without
the matching authorization.

Read `AGENTS.md`, `current.md`, and `contextmap.md` first. Read the relevant
entries in `decisions.md`, then read `experiments/experiment_methodolgies.md`
and the nearest prior protocol, results, analysis, manual review, and run trace.

For the evidence standards learned from Examples 1–4, read
[references/standards.md](references/standards.md). For diagnosis after a run,
also read [references/root-cause-analysis.md](references/root-cause-analysis.md).

## Create the common record

For a new experiment, run:

```bash
python3 .agents/skills/run-altbench-experiment/scripts/init_altbench_experiment.py \
  <experiment-slug> --title "<Experiment title>"
```

This creates the standard files under `experiments/<experiment-slug>/`. Do not
overwrite an existing folder. Keep existing experiment names and frozen
artifacts unchanged.

Complete the files in this order:

1. `origin-v1.md` — summarize the discussion that led here, the product
   decision at stake, prior evidence, disagreements, and why this test has
   priority.
2. `test-protocol-v1.md` — state one decision question, the primary
   hypothesis, credible rival hypotheses, the causal contrast, primary unit,
   primary endpoint, gates, retry rules, and exact scope.
3. `source-coverage-v1.md` — map every scored legal item and critical guard to
   exact candidate-visible authority. Stop if an evaluated item lacks required
   support or narrow the evaluated universe before calls.
4. `freeze-manifest-v1.json` — record exact files, hashes, models, prompts,
   schedules, expected calls, and status. A placeholder is not a freeze.
5. `run-log-v1.md` — preserve every attempt, failure, retry, deviation, and
   replacement decision.
6. `analysis-v1.json` — store computed results and validation facts in
   machine-readable form.
7. `manual-review-v1.md` — record answer-level legal review, judge errors,
   material defects, and treatment-caused losses.
8. `results-v1.md` — lead with the quality-selection decision, then show
   integrity, absolute quality rankings, dimension profiles, consistency,
   paired contrasts, item findings, resource measurements, cause analysis,
   limits, and the next discriminating test.

The artifact roles are defined in
[references/artifact-standard.md](references/artifact-standard.md).

## Design from the decision backward

State the decision first. Distinguish these decisions instead of using
`promotion` for all of them:

- **Observed quality leader:** the tested configuration with the highest
  absolute weighted aggregate and strongest dimension profile in the stated
  target population.
- **Consistent quality leader:** the observed leader remains strong across
  target matters and models and survives required-item and material-error
  review.
- **Application default:** a later product decision that may consider
  integration and operations after quality is understood.

Unless the user states another objective, optimize for the legal-quality
leader. Do not assume that a new mechanism must clear an arbitrary raw-point
gain or justify an undefined cost.

Then freeze:

- the experimental unit: distinct matter, repeated sample, model lane, or
  paired answer;
- the target population of matters and models for which a winner will be
  selected;
- the treatment contrast and all held-constant inputs;
- the absolute weighted aggregate, all dimension scores, required-item states,
  and material-error review used to rank quality;
- the planned paired contrasts used to explain what changed;
- the consistency rule across target matters and models;
- source coverage for the exact evaluated items;
- usable-answer, no-answer, malformed-output, retry, exclusion, and
  replacement rules;
- judge identity, blindness, schema, label balance, and independent-review
  rule;
- calls, tokens, latency, monetary cost, artifact-development effort, word
  limits, and stopping rule.

Treat resource measures as separate descriptive outcomes. Give one decision
weight only when the protocol defines its unit, measurement method, and a
predeclared rule that relates it to legal quality. “More calls,” “more effort,”
or “more artifacts” is not by itself a reason to reject the quality leader.

Do not use a fixed raw-point improvement threshold near the top of a bounded
score without a stated ceiling-aware rationale. When headroom is small, report
the absolute score, remaining headroom, fraction of headroom recovered, full
dimension profile, and item-level changes. These explain the result; they do
not replace consistency and legal review.

Treat repetitions as stability evidence. Do not count them as new question
coverage. Treat a smoke test on one matter as a mechanism probe, not as
generalization evidence.

Use the smallest contrast that distinguishes the main hypothesis from its
strongest rival. If several factors change, use a planned factorial design or
split the work. Do not infer a mechanism from unmatched prior runs.

## Preflight before model calls

Run a no-call preflight that checks:

- every scored item is supported by candidate-visible material;
- candidate and evaluator packets are separate;
- held-out answers and private checks do not leak into candidate context;
- exact models and efforts are available;
- provider and judge schemas work in a one-request dry probe when schema
  support is uncertain;
- schedules and blinded label maps are balanced;
- paths are unique and no frozen output will be overwritten;
- expected call counts reconcile with the protocol;
- all exact inputs are hashed after the checks pass.

If a source packet is incomplete, a model is wrong, a judge schema is invalid,
or an evaluator scores law absent from candidate context, stop. Preserve the
attempt as a failed setup. Create a new version only after authorization. Do
not repair and pool the invalid run.

## Execute without changing the question

Use the frozen schedule. Preserve append-only attempts. Retry only under the
pre-registered rule. Never replace a weak but usable answer. If the user later
authorizes replacement of an unusable answer, preserve the failed attempt and
record the deviation.

Do not convert missing results to zero. Do not exclude a model, matter, or
outlier after seeing results from the primary analysis. Post-hoc slices are
diagnostic only.

## Analyze the result and the mechanism

Report in this order:

1. the absolute aggregate ranking for every tested configuration;
2. the absolute score for every legal-quality dimension;
3. consistency by target matter and model;
4. required-item gains, losses, and material errors;
5. paired contrasts that explain the effect of each changed factor; and
6. calls, tokens, latency, monetary cost, artifact-development effort, and
   answer length as separate resource measurements.

The weighted aggregate gives the overall quality ordering. The dimension
profile shows where each configuration exceeds or falters. Do not describe
absolute results as merely descriptive when the decision is to select the best
legal answer. Use paired contrasts for causal interpretation and uncertainty,
not as a substitute for the quality ranking.

Report sample size, positive and negative cells, effect size, and uncertainty
when the design supports them. If two configurations are too close to
distinguish reliably, name the observed leader and the uncertainty. Do not
invent a tie and do not claim a stable winner without the required evidence.

Keep these claims separate:

- **Verified observation:** present in a stored artifact or recomputed result.
- **Supported cause:** multiple trace facts or a controlled contrast favor it
  over a stated rival.
- **Plausible cause:** fits the data but lacks a discriminating comparison.
- **Contradicted cause:** the data contains a direct counterexample.
- **Unknown:** the run cannot distinguish the causes.

Trace each important error through five points: candidate input, intermediate
work, final answer, evaluator judgment, and matched counterfactual. Determine
whether the failure is setup, missing input, selection, legal application,
intermediate-to-final transfer, wrapper/presentation, or evaluation.

Do not call an error an attention or execution failure until source coverage
is verified. Do not call a correct intermediate ledger a successful mechanism
if the final answer reverses it. Do not call a treatment positive from a small
holistic score if item-level legal review or an independent judge disagrees.

## Decide and propose what is next

Apply frozen rules without moving them, but verify that they answer the stated
decision. If a historical fixed gate conflicts with a later clarified quality-
selection objective, preserve the original gate result and separately report
the absolute quality ranking under the clarified objective. Do not let the old
gate erase the observed quality leader.

A failed setup yields no mechanism result. A one-matter lead supports
replication, not a claim of consistency. A quality leader with model- or
matter-specific legal harm is still the observed aggregate leader, but it is
not yet a consistent leader. State both facts.

Do not reject a legal-quality leader because of calls, tokens, latency,
monetary cost, dependency, maintenance, or artifact-development effort unless
the experiment had a valid predeclared tradeoff rule for that measure. Report
those measurements for later optimization.

The next experiment must target the largest unresolved cause with the smallest
new contrast. State what observation would support and falsify it. Also state
what should not be built or repeated.

Update `current.md` after consequential findings. Update `contextmap.md` when
the new experiment paths become authoritative. Append to `decisions.md` for a
durable result, failed setup, promotion, parking decision, or supersession.

Before completion, run the repository-required checks that match the work. For
skill-only changes, validate this skill and run the scaffold test. For an
application change, also run the full AltBench test, build, and browser checks
required by `AGENTS.md`.
