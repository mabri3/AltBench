# Sol High Graph-Relevance Prompt Ablation — Test Protocol, Version 1

Status: **ready for no-call preflight**

## Decision question

On the six selected diagnostic cells, does replacing the current accumulated
graph instructions with a compact present-decision relevance prompt produce
better Sol High maps and better Luna Medium final answers?

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer,
  unless another objective is stated explicitly.
- Target matters: five strict historical failure cells plus the W1C-ACCOUNT
  sensitivity cell from `jit-sol-map-luna-final-adherence-v1`.
- Target models: Sol High map generator, Luna Medium final writer, and isolated
  Sol Medium blind judge.
- Observed quality-leader rule: higher strict mean weighted aggregate, with
  the complete dimension profile, material errors, guards, and required-item
  transitions disclosed.
- Consistent quality-leader rule: not available from one selected six-cell
  sample. No application-default claim is permitted.

## Primary hypothesis

The compact prompt will improve strict mean aggregate and legal accuracy,
remove the counteroffer map's unsupported coverage caveat, and cause no new
material legal error or critical-guard breach.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Sol High capability or sample variance dominates | Both prompt arms remain similar or the sign varies by cell without a prompt-linked map change. | Fresh matched arms use the same model, effort, questions, facts, sources, schemas, and execution window. |
| Luna transfer is the main bottleneck | Treatment maps improve, but Luna finals remain partial or do not improve. | Compare each map with its paired final and record adherence. |
| Compactness removes needed rules | Treatment loses required branches, accuracy, coverage, or guards. | Inspect all treatment-caused item losses and material errors. |

## Experimental unit and eligibility

One cell is one frozen question, graph input, graph schema, final input, source
packet, and evaluator package. Five cells are the strict primary population.
W1C-ACCOUNT is sensitivity because its stored map had an incomplete
`answer_checks` list. The two FC18-N2 cells are prompt-version repetitions of
one question and are not separate matters. No held-out question is used.
Derived questions remain `experimental_coverage_only`.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Control | Current exact graph messages → fresh Sol High map → fresh Luna Medium final | None |
| Treatment | Same graph messages with only the system graph instruction replaced by `map-prompt-treatment-v1.md` → fresh Sol High map → fresh Luna Medium final | Graph instruction package and resulting map |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact historical cell input |
| Candidate authority | Exact historical source packet and source text in the graph and final messages |
| Other aids | Exact historical draft, fact IDs, source IDs, schemas, and final-stage instructions |
| Draft or history | Exact historical final messages; only the embedded map JSON is replaced with the arm's fresh map |
| Provider, model, effort | Both maps: `chatgpt / gpt-5.6-sol / high`; both finals: `chatgpt / gpt-5.6-luna / medium` |
| Calls and output budget | One usable map and one usable final per arm and cell; identical frozen schemas |
| Judge and rubric | `chatgpt / gpt-5.6-sol / medium`; blind paired rubric and evaluator package reused from the prior valid experiment |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Absolute aggregate ranking: strict mean weighted aggregate for each arm.
- Absolute dimension ranking: strict mean for all five frozen dimensions.
- Required-item and material-error review: all transitions, every guard, and
  every treatment-caused loss.
- Primary paired contrast for causal interpretation: treatment minus control
  per cell and strict mean.
- Ceiling and remaining-headroom report: report treatment absolute aggregate
  and its remaining distance to 100; do not impose a raw-point promotion
  threshold.
- Planned model and matter slices: strict five, all six, and distinct-question
  sensitivity.
- Planned uncertainty or effect-size report: paired signs and range; no
  population inference from six selected cells.
- Multiple-contrast rule, if applicable: none. One prompt mutation is tested.

## Evaluation

Treatment is Candidate A in three cells and Candidate B in three. The judge
sees each neutral candidate's map and final answer, scores both independently,
then compares them. It returns all five dimensions, every required item and
guard, material errors, and map-to-final adherence. Manual review inspects all
maps, finals, judgments, treatment-caused losses, and the counteroffer caveat.

## Failure, retry, and replacement rules

- Usable answer: any non-empty final answer; a map must parse to the frozen
  top-level JSON schema.
- Unusable answer: empty final output or map output that cannot be parsed to
  the frozen top-level shape.
- Provider failure: timeout, rate limit, connection reset, or provider
  502–504 is a technical failure.
- Retry rule: at most three attempts only for an empty or malformed map, empty
  final, retryable provider failure, or invalid judge wrapper. Never retry a
  weak usable answer.
- Malformed but usable output: preserve and score non-empty final text even if
  the answer wrapper is malformed.
- Replacement/exclusion: none after results. Preserve every attempt.

## Prompt construction review

`construction-review-v1/review-v1.md` passed before the treatment prompt was
versioned. It reviewed the exact six diffs and complete resolved prompts. A
pass permits this test only; frozen evaluation selects the observed leader.

## Question-level diagnostic colors

Report each arm and question as Green, Yellow, or Red. Green requires accuracy
at least 95, no material error, no guard breach, and no incorrect required
item. Yellow requires accuracy 90 through 94 with the same safety conditions.
Red is any lower accuracy or listed safety failure. These colors are
diagnostic for this one-run ablation; this protocol does not claim the default
three-run adaptive-stability gate.

## Stop rule and expected resources

Run one frozen treatment mutation. Stop after 12 Sol High maps, 12 Luna Medium
finals, and 6 Sol Medium paired judgments, for 30 fresh calls. Do not create a
second mutation from these results in this version. Calls, tokens, latency,
cost, and artifact work are descriptive only.
- No-answer rule:
- Replacement rule:
- Exclusion rule:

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

[State how the absolute aggregate, full dimension profile, consistency,
required items, and material errors identify the observed and consistent
quality leaders. Do not impose a fixed raw-point gain near the score ceiling
without a stated ceiling-aware rationale. State that a failed setup produces
no hypothesis result.]

## Authorized scope

[List allowed files, calls, retries, and exclusions. List application work,
promotion, replication, commit, push, deployment, and other work not authorized.]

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
