# AltBench experiment standards from Examples 1–4

## Contents

1. Required standards
2. Failure patterns found in the four examples
3. Interpretation rules

## Required standards

### Start from the product decision

Record the decision the experiment can change. State whether the test is a
setup check, mechanism probe, replication, transfer test, quality-selection
test, or application-default test. The strength of the conclusion cannot
exceed that stage. Unless the user defines another objective, select for the
best legal answer rather than an undefined quality-cost compromise.

### Rank legal quality before resources

For a quality-selection test, rank every configuration by its absolute weighted
aggregate and show every absolute dimension score. Then show consistency by
matter and model, required-item results, material errors, and paired contrasts.

The observed quality leader is the highest-scoring tested configuration in the
stated target population. A consistent quality leader must also survive the
planned matter/model and legal-error review. An application default is a later
decision. Do not collapse these three claims into one `promotion` label.

Calls, tokens, latency, monetary cost, dependencies, maintenance, and artifact-
development effort remain separate measurements. They receive decision weight
only when the experiment defines a valid metric and predeclared rule relating
them to legal quality.

On a bounded score with little remaining headroom, do not require a fixed raw-
point gain without a ceiling-aware rationale. Report absolute score, remaining
headroom, fraction recovered, dimensions, and item changes.

### Preserve the discussion origin

Summarize the earlier discussion, user purpose, prior observations,
disagreements, and rejected options. Cite the relevant thread title or stored
artifact. Do not rely on chat history as the only reason the experiment exists.

### Audit source-to-score coverage before calls

For every required issue and critical-error guard, record:

- exact legal proposition;
- candidate-visible source file and exact legal unit;
- whether operative text, definitions, exceptions, and cross-references are
  present;
- whether the evaluator sees anything the candidate does not;
- disposition if coverage is incomplete.

A title such as `oracle`, `corrected`, or `full` is not proof of coverage.

### Pre-register rival causes

For each main hypothesis, name at least one credible rival. Examples:

- context volume versus missing authority;
- focused instruction versus an extra model call;
- model capability versus treatment effect;
- legal improvement versus judge preference;
- detection of an error versus transfer of the correction into the final
  answer.

Design the primary contrast to distinguish them.

### Match the control to the causal question

Hold question, facts, authority, rules, model, effort, draft, call count,
output budget, and judge constant unless one is the named factor. Compare a
specialist call with an equal-budget generic call. Compare a revision against
the exact same stored draft.

### Separate data roles

Keep four data classes distinct:

1. Candidate-visible facts, authority, and aids.
2. Private evaluator checks and answer key.
3. Candidate and intermediate outputs.
4. Judge outputs and later human review.

Hash blind packages before unblinding. Do not let a later reviewer see prior
scores, arm names, or conclusions.

### Validate the measurement instrument

Preflight exact models, efforts, structured-output schemas, labels, and call
counts. When the expected effect is small or promotion matters, use a second
independent reviewer from another model family or a full human legal review.
Do not average conflicting reviewers. Reconcile item-level disagreements.

### Freeze failure handling

Define usable, unusable, malformed, over-limit, no-answer, provider failure,
retry, replacement, and exclusion before calls. Preserve every attempt. Never
replace weak usable output. Never score no-answer as legal-quality zero.

### Analyze quality, consistency, and mechanism

Report absolute aggregate quality first, then every dimension, required-item
transitions, critical errors, model/matter heterogeneity, treatment-caused
losses, and paired contrasts. Trace why an answer changed. A score delta alone
does not identify the cause. Report resources separately and do not use them to
discount quality without a valid tradeoff rule.

### Keep post-hoc work diagnostic

Outlier removal, dropping a model, new checklist items, new hypotheses, and
cross-experiment comparisons can explain results. They cannot change the
frozen primary decision. Label them as post-hoc and use them to design a new
test.

### Preserve invalid and negative results

A failed setup gives no causal result, but it can expose a needed preflight.
A valid null can park one implementation. Do not pool invalid and repaired
versions or measurements on different scales.

## Failure patterns found in the four examples

### Example 1 — confidence outran independent evidence

- A focused-rules effect was described with moderately high confidence after
  one main judge. A later independent regrade reported an approximately null
  effect and poor agreement with that judge.
- The regrade artifacts were lost, so its pair-level claims were not initially
  reproducible.
- A wrong Gemini model version entered one synthesis and required correction.
- Several conclusions came from four matters and were discussed as if they
  proved a general harness direction.

Standard: persist every independent review, verify exact model identity, and
require cross-judge or human item-level confirmation before using small score
gains for promotion.

### Example 2 — the stronger design still had packet defects

- The matched-budget design fixed the extra-call confound and used a blind
  independent review.
- RB-13 and CX-09 were later found not to be clean evidence because their rule
  or fact packets were defective.
- Provider failures and user-directed reruns made the attempt history material
  to interpretation.
- The strongest finding was not the mean score. It was repeated RB-11 harm:
  the treatment resolved an unknown residence fact in two lanes.

Standard: complete question readiness and proposition coverage before calls;
preserve attempt lineage; give repeated treatment-caused legal harm veto power
over a small aggregate gain.

### Example 3 — source coverage invalidated the main experiment

- The `oracle` packet omitted operative provisions scored in H1, H3, H4, and
  H5. It changed legal coverage as well as context dose.
- The private checks came from a fixed rule summary rather than the authority
  that varied by dose.
- An Opus preflight used an unsupported effort setting.
- Early explanations focused on context and attention before the source defect
  was fully audited. Later cross-run comparisons required correction after the
  wider history was inspected.

Standard: map each scored item to exact candidate text, align the evaluator
with each condition's allowed evidence, validate all provider settings, and
declare a fatal setup failure before interpreting treatment effects.

### Example 4 — missing authority was mistaken for model execution failure

- H4 required detailed FCRA analysis, but the candidate packet mainly supplied
  Regulation B authority. The private evaluator had rules the candidate did
  not.
- The first explanation called the errors execution failures. The user later
  forced the missing-material check, which showed a mixed cause.
- DeepSeek's ledger found the correct 90-day rule, but the final answer
  reversed it. Detection succeeded; transfer failed.
- A one-question H5 pass produced a strong gain, but the H1–H3 replication
  failed. The effect was matter-dependent.
- Judge schemas failed in complete batches before corrected requests ran.

Standard: check input sufficiency before behavioral diagnosis; distinguish
detection from final transfer; treat one-matter success as replication-worthy
only; and dry-probe structured judge schemas before a full batch.

## Interpretation rules

- `Observed` means the exact artifact or recomputation shows it.
- `Causal` requires a controlled contrast that rejects a credible rival.
- `General` requires several materially distinct questions and relevant model
  lanes, not repetitions of one question.
- `Observed quality leader` means the highest absolute aggregate and strongest
  dimension profile in the stated target population.
- `Consistent quality leader` requires valid setup, planned cross-matter and
  cross-model evidence, and item-level review of material harm.
- `Application default` is a later decision. Resource measures affect it only
  through a defined and validated tradeoff rule.
- `Failed setup` means no treatment conclusion.
- `Null` means the tested implementation did not clear the planned screen. It
  does not prove that the broad idea can never work.
