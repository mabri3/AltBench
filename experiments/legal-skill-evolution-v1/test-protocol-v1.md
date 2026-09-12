# Planned test protocol — portable legal skill learning

Status: **designed, not frozen**. The complete implementation and proposed defaults are in `legal-skill-evolution.handoff-plan.md`, sections 6–10. This file is not execution authorization.

## Decision and hypothesis

Determine whether prompt-only evolution improves the selected learner beyond the seed skill on new scenario families. Select the observed legal-quality leader and distinguish it from a consistent leader and an application default.

Primary hypothesis: for each declared learner, the frozen evolved skill improves the weighted legal-quality aggregate over the seed skill on held-out families while satisfying the declared consistency and item-level checks.

Target: in-house product counsel, bounded federal consumer-credit decision notice analysis. Models: `chatgpt/gpt-5.6-sol/medium` and `chatgpt/gpt-5.6-luna/medium`. Teacher: `chatgpt/gpt-6-astra/high`. Evaluator: isolated Sol Medium.

## Units, eligibility, and exposure

The distinct unit is the scenario family. Default pilot: 15 families, four cases each. Split 9/3/3 families into train/validation/private test, producing 36/12/12 cases. Paired cases remain in one split. Three fresh answer repetitions measure stability, not additional coverage.

Cases require source coverage, public/private separation, traceable provenance, and an honest review label. Previously exposed or materially identical examples remain training/regression material. Model-checked generated keys are experimental coverage, not lawyer-reviewed legal truth.

## Conditions and causal contrasts

For each learner: sources only, seed skill, evolved skill. Hold the public question/facts, frozen workflow source packet, core assistant prompt, exact learner/effort, one-call answer path, output limits, and evaluator fixed. Skill core/adapter version is the changed factor.

Primary contrast: evolved minus seed within each learner.
Secondary contrast: evolved minus sources-only within each learner.
Report absolute profiles for all six configurations. Report each learner separately.

If a learner retains the seed version, evolved is an alias of seed. Resolve that alias before final-test execution and reuse its outputs. Do not claim a learned improvement from repeated samples of an unchanged configuration.

Rivals and distinguishing observations:
- Memorization: improvement on training but not sealed new families.
- Extra evidence: verify identical source hashes and no key-derived context.
- Extra intelligence: verify one learner call and no runtime teacher/formatter.
- Judge preference: check source-grounded items, score scale, repeated-answer calibration, and independent review of material disputes.
- Target-model instruction limits: compare actual Sol and Luna final answers, not only Astra's proposal quality.

## Evaluation and analysis

Use AltBench's 0–100 dimensions: accuracy 30%, coverage 25%, usefulness 20%, support 15%, communication 10%. Compute the aggregate in code. Mean within each family, then weight families equally. Report full profiles, required-item states, material errors, pair consistency, protected slices, repetitions, and missing results.

Blind and balance answer labels. Give the evaluator exact frozen sources and private keys, without model identities, earlier scores, or proposal history. Semantic source support is a review finding; code checks identity, schema, hashes, and arithmetic. Do not silently rescale or clamp invalid judgments.

The proposed acceptance rule is in blueprint section 8: higher pooled aggregate, positive difference in at least two of three repetition blocks, no new confirmed material error/guard breach, protected accuracy/coverage nonregression, and no loss of citation-support or minimal-pair rates. Valid unresolved disputes require review. A high-scoring rejected candidate remains an observed aggregate leader if the data show it.

No fixed raw-point minimum or cost discount is used. Report small effects and measurement uncertainty without inventing stability. Sol judging Sol is a stated limitation. No fourth model call is authorized by this plan.

## Evolution and private final test

Run at most three proposals per learner; stop after two consecutive rejected proposals or a setup/resource stop. The maintainer and proposer see training-only evidence and sanitized dispositions. Each lineage is separate.

Lock both learner versions before a single preregistered final-test campaign. Its three planned repetitions do not permit adaptive reuse. No final-test result feeds another proposal. An exposed final set is retired for selection.

## Failure and retry rules

Preserve every attempt. Non-empty useful text remains an answer despite wrapper errors. Never replace a weak usable answer. No answer remains missing, not zero quality. At most one predeclared retry may follow a transport failure with no usable output. Record uncertain timeouts and any wrapper repair as separate calls. A setup defect yields no mechanism result.

Resume verifies immutable inputs and skips completed cells. Configuration drift requires a new linked run. Do not pool invalid and repaired protocols.

## Resources and preflight

No calls are currently scheduled or authorized. Before a live run, the CLI must enumerate roles/cases/repetitions/versions, output limits, retries, and expected calls; verify source coverage, role isolation, exact model/effort, schemas, label balance, output paths, and hashes.

Illustrative validation count only: 12 cases × 2 versions × 2 learners × 3 repeats = 144 learner calls; 72 paired judge calls; 216 total before training, Astra roles, and final testing.

Report calls, tokens, latency, actual/estimated monetary cost, development effort, user effort, and learning time separately. Unknown values remain unknown.

## Authorization and freeze

Current scope: blueprint, build prompt, and planning record only. No application build, source-corpus generation, model call, external review, commit, push, or deployment has started.

The companion prompt will authorize the stated local build when submitted by the user. It does not authorize a paid/live model experiment. This protocol stays mutable until inputs, review receipts, call schedules, and authorization are complete. The freeze manifest remains `not_frozen`.
