# Oracle Rules-Plus-Playbook Replication — Protocol, Version 1

Status: **preflight; no candidate calls yet**

## Decision question and hypothesis

Across five fresh answerable-now Regulation B matters and Luna Medium and
Gemini Flash Medium, which of V, VR, VC, VP, VRP, and VALL produces the best
legal answers? Primary hypothesis: `oracle:VRP` ranks first pooled, no worse
than second in each model, and causes no repeated treatment-attributable
material error.

Rivals are verifier saturation (V), rules sufficiency (VR), analogy transfer
(VC), playbook sufficiency (VP), full combination (VALL), model-specific packet
preference, and judge-specific close ordering.

## Units and arms

The ten units are RB-12, RB-14, RB-15, RB-18, and RB-19 once for each model.
One fresh source-free draft is shared across all six arms in a model-question
cell. Every arm receives exact question-specific oracle authority.

| Arm | Added verifier and revision aid |
|---|---|
| `oracle:V` | none |
| `oracle:VR` | rules |
| `oracle:VC` | casebook |
| `oracle:VP` | playbook |
| `oracle:VRP` | rules plus playbook |
| `oracle:VALL` | rules, casebook, and playbook |

Each arm makes one same-model claim-ledger call and one final-revision call.
Question, draft, authority, prompts, audit standards, 500-word limit, model,
effort, schemas, and call path are held constant.

## Quality selection and analysis

Rank all arms by mean absolute weighted aggregate across ten cells. Weights are
accuracy 30%, coverage 25%, usefulness 20%, source support 15%, communication
10%. Report every dimension pooled and by model, matter results, required-item
states, material errors, and paired VRP-V, VRP-VR, VRP-VP, and VALL-VRP deltas.
Report remaining headroom to 100 and uncertainty. Do not impose a fixed point
gain or use resource measures to discount quality.

Support VRP only if it is pooled first, top two in each model, and has no same-
type treatment-attributable material error in two or more cells. Otherwise
falsify it and still name the observed and consistent leaders.

## Evaluation

Sol Medium receives all six final answers for one cell behind balanced neutral
labels. It sees only the question, exact oracle, eight private items, critical
guard, and rubric. It scores each answer independently before ranking. If the
top two pooled primary scores differ by 0.5 or less, run a complete fresh Sol
High judgment set with a separate balanced rotation. Do not average judges.
All judge calls use empty temporary directories without repository access.
Manual review covers all answers, incorrect items, V-to-arm losses, material
findings, and authority conflicts.

## Material gate

Before candidate calls: verify fresh fixed-fact matters; 40/40 source coverage;
exact oracle lines; current-law, conflict, leakage, and wording checks for all
aids; candidate/evaluator separation; model identities and efforts; candidate
and judge schema probes; balanced labels; call counts; and hashes. Run an
independent legal-material review. A failed setup has no hypothesis result.

## Failure and retry rules

Preserve every attempt. Non-empty text is usable even if a wrapper fails; never
replace a weak answer. Retry connection, timeout, rate-limit, unavailable,
empty-output, or unusable-wrapper failures up to three total attempts. After
three failures, use one delayed recovery only after a health check. Apply the
same rule to judges. Never score no-answer as zero or silently exclude it.

## Schedule and resources

Balance six labels across ten cells so label counts differ by no more than one.
Use a separate rotation for the trigger judge.

| Item | Expected successes |
|---|---:|
| Drafts | 10 |
| Claim ledgers | 60 |
| Revisions | 60 |
| Candidate calls | 130 |
| Primary judgments | 10 |
| Trigger judgments | 0 or 10 |
| Schema/model probes | at least 4 |
| Independent material review | at least 1 |

Report tokens, calls, latency, available monetary cost, answer length, source
bytes, and material-development effort separately.

## Authorized scope

Authorized: experiment-local materials, scripts, calls, retries, analysis,
manual review, results, and control-plane updates. Excluded: application code,
model routing/default changes, DeepSeek, Opus, commit, push, and deployment.
