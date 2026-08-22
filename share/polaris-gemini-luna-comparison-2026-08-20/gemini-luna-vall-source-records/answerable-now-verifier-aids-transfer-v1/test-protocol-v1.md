# Answerable-Now Verifier and Teaching-Aids Transfer — Protocol, Version 1

Status: **authorized; legal-material and execution preflight passed; ready to freeze; no candidate calls yet**

## Decision question

Across five new answerable-now Regulation B matters and the Luna and Gemini
model lanes, which of the ten authority-dose and aid configurations produces
the best legal answers on the five frozen dimensions?

## Hypotheses and rivals

Primary hypothesis: VALL is the observed and consistent legal-quality leader
because the three aids add complementary issue finding, analogy, and execution
structure to the same source-grounded verifier.

Credible rivals:

| Rival | Distinguishing observation |
|---|---|
| Verifier saturates supplied authority | V equals or beats aided conditions |
| Rules focus the verifier without analogy noise | VR leads overall and avoids fixed-fact losses |
| Analogies transfer on these new matters | VC leads or repairs more required items without repeated expansion |
| Process structure is the main missing piece | VP leads and gains actionability or coverage without accuracy loss |
| Combined material dilutes or conflicts | VALL loses to one or more single-aid arms and has transfer losses |
| Best packet is model-specific | Luna and Gemini have different stable leaders |
| Narrow authority changes aid value | Aid ordering differs materially between clean and oracle |

## Target population and unit

The target population is RB-01 through RB-05 in `questions-v1.md`, answered
once by Luna Medium and once by Gemini Flash Medium. The primary experimental
unit is a model-question cell. There are ten cells. Matter diversity, not
repeated sampling, supplies the transfer evidence. The prior experiment is a
separate planned synthesis, not a repetition counted as new coverage.

## Arms

| Aid | Verifier and revision inputs beyond draft and authority |
|---|---|
| V | None |
| VR | `rules-v1.md` |
| VC | `casebook-v1.md` |
| VP | `playbook-v1.md` |
| VALL | All three aids |

Each aid is crossed with:

- `clean`: all four clean current relevant-section files; and
- `oracle`: the exact question-specific excerpt file.

The ten configurations are clean:V, clean:VR, clean:VC, clean:VP, clean:VALL,
oracle:V, oracle:VR, oracle:VC, oracle:VP, and oracle:VALL.

## Held constants and call path

For each model-question cell, make one fresh source-free draft. Share that exact
draft across all ten configurations. Each configuration then makes:

1. one same-model source-grounded claim-ledger call; and
2. one same-model final-revision call using the exact draft and ledger.

Hold the core prompt, draft prompt, verifier prompt, revision prompt, audit
standards, question, fixed facts, 500-word limit, model, and effort constant.
Only authority dose and aid material change.

## Quality selection

Primary ranking: all ten exact configurations by mean absolute weighted
aggregate across the ten model-question cells. Weights are legal accuracy 30%,
material issue coverage 25%, practical usefulness/actionability 20%, source
support/traceability 15%, and communication quality 10%.

Then report:

1. all five absolute dimensions for every configuration;
2. aid ranking pooled equally across the two doses;
3. dose ranking pooled equally across the five aids;
4. results by model and matter;
5. every required-item gain, loss, and material error; and
6. paired VALL-V, VR-V, VC-V, VP-V, and oracle-clean contrasts.

The observed quality leader is the exact configuration with the highest pooled
aggregate. Do not impose a raw-point improvement gate.

A configuration is called a consistent quality leader only if it is also top
two within each model lane, has a median per-cell rank of two or better, appears
in the top two in at least six of ten cells, and has no treatment-attributable
material legal error of the same type in two or more cells. Otherwise report
the observed leader and the specific inconsistency.

If the top two pooled configurations differ by less than one aggregate point,
state that the observed order has less than one point of separation. Do not
invent a tie unless the stored scores are equal.

Report each score's remaining headroom to 100. No fixed +2 gate is used.

## Planned prior-result synthesis

After the new result is frozen, combine it with the corrected neutral
Luna/Gemini cells from
`experiments/narrow-authority-verifier-aids-factorial-v1/`. Use only the same
ten configurations and equal weight per model-question cell. Report:

- the nine-matter, two-model absolute ranking;
- every dimension;
- rank stability by experiment and model; and
- item and material-error patterns.

Do not mix DeepSeek into this synthesis. Do not rejudge, replace, or edit the
prior artifacts. Label the combined table as cross-experiment synthesis.

## Evaluator

Sol Medium receives all ten final answers for one model-question cell behind
neutral labels. The label order rotates across cells. The judge sees the
question, clean official authority sufficient for evaluation, and the eight
private required items for that question. It scores every answer independently
before ranking.

Judging must run from an empty neutral temporary directory with no repository
visibility. The schema permits only the ten neutral labels and exactly eight
item states per answer. One no-candidate schema dry probe must pass before the
freeze.

Manual review covers every final answer, every item marked incorrect, every
correct-to-incorrect transition, every material finding, and any judge claim
that conflicts with current authority.

## Material gate

No candidate call may occur until:

- all five questions are answerable from fixed facts;
- both authority doses cover `40/40` scored items;
- oracle excerpts reproduce exact clean-source lines;
- aids pass accuracy, scope, conflict, wording, and fixed-fact review;
- candidate and evaluator packets are separate and leakage checks pass;
- model identities and effort settings are verified;
- expected counts and balanced label rotations reconcile;
- the neutral judge schema dry probe passes; and
- every exact input is hashed in `freeze-manifest-v1.json`.

An independent material review is required because the expected differences
may be small and prior material defects affected conclusions. Any failed gate
is a setup failure. Repair before freezing; never pool a failed setup.

## Failure and retry rules

- Preserve every attempt, error, raw output, and retry reason.
- Non-empty candidate text is usable even if a wrapper or requested shape
  fails. Extract and preserve it. Do not replace a weak but usable answer.
- Retry a connection, timeout, rate-limit, service-unavailable, empty-output,
  or unusable-wrapper failure up to three total attempts with a changed timing
  condition. After three failures, run one delayed recovery attempt only after
  a provider-health check. Preserve the cell as no-answer if recovery fails.
- Apply the same technical retry rule to the judge. A judge failure does not
  alter candidate output.
- Never score a no-answer as zero or silently exclude it. Report the affected
  paired comparisons as unavailable.

## Schedule and expected resources

Rotate the base condition order left by offsets 0 through 9 across the ten
model-question cells. Assign Candidate A through J in the same rotated order.

| Item | Expected successes |
|---|---:|
| Source-free drafts | 10 |
| Claim ledgers | 100 |
| Final revisions | 100 |
| Total candidate calls | 210 |
| Neutral Sol judgments | 10 |
| Judge schema dry probe | 1 |
| Opus | 0 |

Calls, tokens, latency, available monetary cost, answer length, source bytes,
and material-development effort are separate reported results. They have no
quality-selection weight in this protocol.

## Stop and completion rules

Stop before candidate calls if the material gate fails. After the freeze, run
the complete schedule and do not change questions, packets, prompts, scores, or
rules in response to results. Complete only when the absolute rankings,
dimensions, consistency, item findings, paired contrasts, resource measures,
manual review, and planned prior-result synthesis are all stored.

This experiment selects an observed and possibly consistent quality leader. It
does not authorize an application default or integration.
