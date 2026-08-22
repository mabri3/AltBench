# Oracle Five-Arm Consistency Replication — Protocol, Version 1

Status: **frozen; material and execution preflight passed; no candidate calls yet**

## Decision question

Across five new answerable-now Regulation B underwriting matters and the Luna
and Gemini model lanes, which oracle V/VR/VC/VP/VALL configuration produces
the best legal answers, and does `oracle:VALL` become a consistent top-two
configuration for both models?

## Hypotheses and rivals

Primary hypothesis: `oracle:VALL` remains the pooled observed quality leader,
ranks no worse than second in each model lane, and causes no repeated material
legal error because its three aids provide complementary rule focus, analogies,
and execution structure.

| Rival | Distinguishing observation |
|---|---|
| Verifier saturates narrow authority | V leads or ties the aided arms without item losses |
| Rules are sufficient | VR leads and VALL adds no coverage or actionability |
| Analogies best transfer the new family | VC leads without analogy drift or fixed-fact reopening |
| Process structure is the main gain | VP leads, especially for Gemini, through coverage or usefulness |
| Combined aids dilute attention | VALL loses to a single-aid arm or causes transfer losses |
| Packet preference is model-specific | Luna and Gemini again have different stable leaders |
| Judge preference causes a close order | A triggered independent judgment materially changes the top-two order or item findings |

## Target population and unit

The target population is repaired RB-06 through RB-10 in `questions-v1.md`,
answered once by Luna Medium and once by Gemini Flash Medium. These matters
were not prior candidate inputs. The primary unit is one model-question cell;
there are ten. Matter diversity, not repeated sampling, supplies new coverage.

## Arms

All arms receive the same question-specific oracle authority and the same
source-free draft for their model-question cell.

| Configuration | Verifier and revision input beyond draft and oracle authority |
|---|---|
| `oracle:V` | No teaching aid |
| `oracle:VR` | `rules-v1.md` |
| `oracle:VC` | `casebook-v1.md` |
| `oracle:VP` | `playbook-v1.md` |
| `oracle:VALL` | Rules, casebook, and playbook |

For each model-question cell, make one fresh source-free draft. Share that
exact draft across all five arms. Each arm then makes one same-model
source-grounded claim-ledger call and one same-model final-revision call.

Hold the core prompt, draft prompt, verifier prompt, revision prompt, audit
standards, question, fixed facts, 500-word limit, model, effort, authority,
call path, and output schema constant. Only the teaching-aid packet changes.

## Quality selection

Rank all five configurations by mean absolute weighted aggregate across the
ten cells. Weights are legal accuracy 30%, material issue coverage 25%,
practical usefulness/actionability 20%, source support/traceability 15%, and
communication quality 10%.

Then report:

1. all five absolute dimensions for each configuration;
2. separate configuration rankings and dimensions for Luna and Gemini;
3. results by matter;
4. every required-item gain, loss, and material error;
5. paired VR-V, VC-V, VP-V, and VALL-V contrasts; and
6. the equal-cell synthesis with the prior valid oracle Luna/Gemini results.

`oracle:VALL` supports the working hypothesis only if it ranks first pooled,
ranks no worse than second in each model, and has no treatment-attributable
material legal error of the same type in two or more cells. Another pooled
leader or another below-top-two Gemini result falsifies that working
hypothesis. Report the observed leader even when it fails consistency.

Do not impose a fixed raw-point gain. Report absolute scores, all dimensions,
remaining headroom to 100, cell ranks, and uncertainty.

## Evaluator

Primary judging uses Sol Medium. It receives all five final answers for one
model-question cell behind neutral labels, with balanced rotations. It sees
only the exact question, that question's oracle authority, and its eight
private required items. It scores every answer independently before ranking.

If the top two pooled primary scores differ by `0.5` points or less, run a
second complete judgment set using Sol High. Use independent balanced labels,
a neutral temporary directory, the same checklist-only authority boundary,
and no first-judge scores or conclusions. Do not average the judges. Reconcile
item-level disagreements and report both absolute profiles and orders.

Every judge call runs from an empty neutral temporary directory with no
repository visibility. One no-candidate schema probe must pass before freeze.
Manual review covers all final answers, every incorrect item, every
correct-to-incorrect transition versus V, every material finding, and any
judge claim that conflicts with the supplied current authority.

## Material gate

No candidate call may occur until:

- all five matters are fixed-fact answerable now and exposure-clean;
- oracle authority covers all `40/40` items and all critical guards;
- every legal line in oracle is exact text from the frozen current CFPB pages;
- the rules, casebook, and playbook pass legal, scope, conflict, leakage,
  current-law, and poor-wording review;
- candidate and evaluator packets are separate;
- Luna Medium, Gemini Flash Medium, Sol Medium, and the Sol High trigger path
  have verified identities and supported efforts;
- expected counts and balanced labels reconcile;
- candidate and both judge schemas pass dry probes; and
- all exact inputs are hashed in `freeze-manifest-v1.json`.

An independent legal-material review is required. Any failed gate is a setup
failure. Repair before freezing; never pool a failed setup.

## Failure and retry rules

- Preserve every attempt, error, raw output, and retry reason.
- Non-empty candidate text is usable even when a wrapper fails. Extract and
  preserve it. Never replace a weak but usable answer.
- Retry a connection, timeout, rate-limit, service-unavailable, empty-output,
  or unusable-wrapper failure up to three total attempts with changed timing.
- After three failures, make one delayed recovery attempt only after a
  provider-health check. Preserve no-answer if recovery fails.
- Apply the same technical retry rule to judges. A judge failure does not
  alter candidate output.
- Never score no-answer as zero or silently exclude it. Mark affected paired
  comparisons unavailable.

## Schedule and expected resources

Rotate five conditions and Candidate A through E across the ten cells so each
condition occupies each label twice. The independent trigger judge uses a
separate balanced rotation.

| Item | Expected successes |
|---|---:|
| Source-free drafts | 10 |
| Claim ledgers | 50 |
| Final revisions | 50 |
| Total candidate calls | 110 |
| Primary neutral Sol Medium judgments | 10 |
| Triggered neutral Sol High judgments | 0 or 10 |
| Execution/schema probes | 4 |
| Independent material-review calls | At least 1; repeat only after a stated repair |
| Opus | 0 |

Calls, tokens, latency, available monetary cost, answer length, source bytes,
and material-development effort are separate reported results. They have no
quality-selection weight.

## Authorized scope

The user authorized experiment-local questions, packets, prompts, scripts,
model calls, retries under this rule, analysis, manual review, results, and
control-plane updates. Application code, model-specific routing, an
application default, commit, push, deployment, and Opus calls are excluded.

Complete only when preflight, the frozen candidate schedule, primary judgment,
any required trigger judgment, analysis, manual review, results, integrity
checks, and control-plane updates are stored.
