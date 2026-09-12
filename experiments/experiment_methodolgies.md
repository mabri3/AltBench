# AltBench Legal Experiment Methodologies

Status: canonical cross-thread method and experiment sequence

Last updated: `2026-08-19`

This file preserves the method used for AltBench legal-content experiments.
Use it when a new thread designs, runs, or reviews an experiment. The file name
keeps the spelling requested when it was created.

## Current position

Stage 1 is complete. The original Regulation B smoke tests showed that a model
can answer one answerable-now question when it receives a manually selected,
issue-matched packet and clear issue-family instructions.

Stage 2 is complete for the roles-and-permissions family. It tested four new,
answerable-now, unseen questions with a manually selected bounded packet.
Authority plus matched rules transferred well. A source-grounded audit of that
small packet was the strongest condition. The larger casebook-plus-playbook
treatment did not produce a reliable cross-model gain. Routing was not part of
this stage.

A later active-casebook probe isolated the analogy view from an equal-call
rules view. The casebook view was `-2.246` aggregate and negative in 9 of 12
matched cells. The examples were generally relevant. The main failure was an
authority-free analogy handoff that left legal questions open and invited the
final auditor to add unsupported or peripheral branches. Do not repeat that
handoff unchanged.

A matched-deprivation correction later gave the rules specialist only the
question and matched rule summary. The casebook view remained negative at
`-2.758`; the predeclared boundary sensitivity remained negative at `-1.639`.
Unequal specialist access to the official corpus did not explain the result.

A matched-budget pass test compared two ways to spend a second call: revise a
shared first draft or answer independently from scratch. Neutral revision was
`+0.071`, with no accuracy or coverage change. Direct revision of its own draft
was `+0.700`, but one large gain repaired an abruptly truncated draft. Use a
second pass as a tested recovery option, not a proven default quality gain.

The completed joint-credit full-packet run does not replace Stage 2. It mixed
under-specified questions with a large all-source packet and a generic audit.
Preserve it as an all-source, no-routing stress test. It shows that this setup
does not work well. It does not show that a relevant, bounded packet fails.

## Core terms

### Answerable now

A question is **answerable now** when:

1. The fixed facts select the legal branch needed for the main conclusion.
2. The loaded authority covers that conclusion.
3. The model can give a useful current answer without waiting for a user reply.
4. Any remaining unknown facts only qualify the answer. They do not prevent
   the main conclusion.
5. The evaluator scores only the issues that the supplied facts and authority
   make ripe for decision.

An answerable-now question can still have limits and open facts. It must state
those limits. It must not be scored against facts or later events that the
question does not supply.

`Answerable now` does not mean that a candidate teaching packet, evaluator
package, reference answer, or prior score already exists. It describes whether
the frozen task can receive a useful current answer.

### Evaluator ready

A question is **evaluator ready** when its exact facts and response type are
frozen, closed official sources support the complete scored universe, required
items and critical guards have usable state boundaries, a Sol High
source-grounded reference answer has been verified, and the private evaluator
package has passed independent Opus review.

Evaluator readiness is separate from answerability and novelty. It does not
require candidate rules, examples, playbooks, or retrieval packets. It does
not make a previously tested question unseen. A clarification-detection matter
can be evaluator ready when the expected clarification and safe interim
direction are themselves frozen and source-supported.

### Experimental coverage-only derived question

A generated near-neighbor question is `experimental_coverage_only` when its
facts, source boundary, required items, guards, and Sol High reference draft
have passed source, fact, structure, leakage, and provenance checks, but the
question-specific package has not received manual Opus and lawyer review.

This status permits a bounded prompt-process probe. It does not make the
question evaluator ready. It cannot support evaluator calibration, production
legal-validity claims, or a claim that the answer key is legal truth. The
original seed retains its own review status. Promotion of a derived question
requires a new version and ordinary independent and human legal review.

### Novelty and exposure

Answerability and novelty are separate controls.

A Stage 2 question is **unseen** when the candidate has not previously answered
that question or a materially identical version, and the candidate packet does
not contain that question or its answer. The question can be in the same legal
family as an earlier question. It must change material facts, roles, timing,
channel, or outcome so the model must transfer the packet's reasoning.

Use these exposure labels:

- `Unseen` — eligible for Stage 2 if also answerable now.
- `Previously tested` — useful for regression or calibration, but not evidence
  of question-level generalization.
- `Packet example` — candidate teaching material, never a held-out question.
- `Materially similar to prior test` — not eligible until the distinction is
  reviewed and documented.

Repeated calls on one unseen question measure model stability. They do not
create additional question coverage. Stage 2 needs several distinct unseen
questions in the same family.

### Clarification-detection question

A clarification-detection question lacks one decisive fact. A good response
must ask one focused question and give safe interim direction. It must not be
scored as if the missing fact were already known.

### Multi-turn completion question

A multi-turn question tests whether the system can receive the answer to a
clarifying question, retain it, assemble the correct context, and then complete
the legal analysis. This is a later test. It is not part of Stage 2.

### Issue-matched packet

An issue-matched packet contains the authority and aids relevant to the
question or a small family of closely related questions. It can include:

- Current primary authority.
- A matched rule summary.
- A casebook with different-fact examples.
- A playbook with an analysis sequence.
- A source-grounded audit instruction, if the audit is the treatment being
  tested.

The packet must not contain the held-out question's answer, private evaluator
controls, or a question-specific checklist that reveals the expected result.
Clear issue-family instructions are permitted. A hidden answer key is not.

## The context rule

> Keep the broad legal library outside active model context. Send the smallest
> sufficient, issue-matched packet for the current question. If one bounded
> domain packet is intended to solve several closely related questions, send
> the largest packet justified for that domain, not the full corpus. Test
> packet selection separately from answer generation.

This rule has three parts:

1. **Library:** Store all available sources and aids outside the prompt.
2. **Selection:** Select only the material justified by the current question
   or narrow question family.
3. **Answer:** Give the selected packet to the answer model and test whether it
   uses that packet correctly.

Loading all available material is not routing. It is an all-context stress
test. Use it only when the experiment expressly tests long-context attention.

### Simple explanation

The legal library is a large filing cabinet. The model's prompt is a small
desk. Put the files needed for today's question on the desk. Do not empty the
whole cabinet onto it.

## Testing methodology used to date

### Standard record for new experiments

Use the repository skill at `.agents/skills/run-altbench-experiment/` for every
new design, run, analysis, replication, or promotion review. New experiment
folders must preserve these standard roles:

- `origin-v1.md`: the discussion, user purpose, decision at stake, prior
  evidence, disagreements, and rejected alternatives;
- `test-protocol-v1.md`: hypothesis, rival hypotheses, matched contrast,
  primary unit, endpoints, gates, failure policy, and scope;
- `source-coverage-v1.md`: every scored proposition and critical guard mapped
  to exact candidate-visible authority;
- `freeze-manifest-v1.json`: exact hashes, models, prompts, schedules, schemas,
  and expected calls;
- `run-log-v1.md`: append-only attempts, failures, retries, replacements, and
  deviations;
- `analysis-v1.json`: validated machine-readable results;
- `manual-review-v1.md`: answer-level legal review and evaluator review;
- `results-v1.md`: decision, evidence, cause analysis, limitations, and next
  discriminating test.

Existing experiment folders remain historical. Do not rewrite them only to
match this layout.

Before any model call, verify source-to-score coverage, candidate/evaluator
separation, exact model and effort identity, candidate and judge schemas,
balanced labels, output paths, and expected call counts. A label such as
`oracle`, `corrected`, or `full` does not prove legal coverage.

After the run, trace each material error through candidate input, intermediate
work, final answer, evaluator judgment, and its matched counterfactual. Classify
the cause as setup invalidity, missing input, selection, legal application,
branch loss, intermediate-to-final transfer, new unsupported content,
delivery, evaluation, or stability. Label each causal statement as verified,
supported, plausible, contradicted, or unknown.

The full review of the four example threads and the reasons for these standards
is in `examples-1-4-methodology-review-v1.md`.

### 1. Freeze the experiment before calls

Before an experiment starts, record:

- The hypothesis.
- The exact questions and fixed facts.
- The candidate-visible packet for each condition.
- The private evaluator checklist and error guards.
- Provider, model, and effort.
- Candidate and judge prompts.
- Number of repetitions and call order.
- The advancement or stopping rule.
- Allowed retry, exclusion, and failure rules.
- Expected calls, tokens, latency, and cost when available.

Hash or otherwise freeze the exact inputs when the experiment is large enough
that later drift could change the result. Do not repair a completed answer
inside the same frozen test unless repair is an explicit condition.

### 2. Change one main cause at a time

AltBench has used controlled content and process ablations. An **ablation** is
a comparison in which one part is added, removed, shown, or hidden while the
other important inputs stay fixed.

Methods used include:

| Method | Purpose | Main control |
|---|---|---|
| Smoke test | Check whether a small candidate can help at all before a full run. | One frozen question and one small treatment. |
| Rules versus casebook | Test declarative rules against worked examples. | Same legal propositions, authority, question, and judge. |
| Factorial or 2x2 test | Measure two mechanisms alone and together. | Frozen A/B/C/D conditions and planned contrasts. |
| Playbook test | Test an ordered analysis process. | Same packet except for the playbook. |
| Worksheet visible/hidden test | Separate reasoning-record value from final-answer display. | Same worksheet process; change whether the judge sees it. |
| Exact-draft audit | Test whether a second source-grounded review improves the same draft. | The revision receives the exact stored draft. |
| Matched-deprivation specialist test | Remove unequal source access from rules-versus-examples comparisons. | Each specialist receives only its matched aid; the final auditor and authority stay fixed. |
| Matched-budget pass test | Test revision against another use of the same second-call budget. | Share a first draft; compare a draft-aware revision with a fresh independent answer and judge both against the first draft. |
| Repair and replay | Correct a known content defect and rerun only affected cells. | Preserve the old result and label the repaired version. |
| Provider replication | Test whether an effect repeats across model services. | Same packet, questions, judge, and scoring process. |
| Full-context stress test | Test attention when every source is loaded. | Treat large context as the variable; do not call it routing. |

### 3. Keep candidate conditions isolated

Each condition starts from the same frozen facts and permitted sources. Its
history and any later discoveries remain separate. Candidate conditions do not
see private evaluator controls, judge work, or another condition's answer,
except when the protocol expressly uses an exact prior draft for revision.

### 4. Rank absolute quality and use paired judging for causation

For quality selection, rank all configurations by absolute weighted aggregate,
then show every absolute dimension, consistency by target matter and model,
and required-item or material-error findings. This identifies the observed
quality leader and shows where it exceeds or falters.

For direct treatment comparisons:

1. Freeze both answers.
2. Remove condition and provider labels from the judge input.
3. Randomize the answer order behind neutral labels.
4. Use a fresh paired judgment for that contrast.
5. Compute the within-pair delta as the primary causal contrast.

Paired contrasts explain the effect of a changed factor and reduce judge-
calibration noise. They do not replace the absolute quality ranking when the
decision is which configuration produces the best legal answer.

Near the top of a bounded score, do not require a fixed raw-point gain without
a ceiling-aware rationale. Report remaining headroom and the fraction recovered
alongside the aggregate, dimensions, and item findings.

Use the same judge across provider replications unless judge variation is the
named experiment variable.

### 5. Score quality and resources separately

The current legal-quality score uses these weights:

| Dimension | Weight |
|---|---:|
| Legal accuracy | 30% |
| Material issue coverage | 25% |
| Practical usefulness and actionability | 20% |
| Source support and traceability | 15% |
| Communication quality | 10% |

Report model calls, tokens, latency, monetary cost, artifact-development effort,
answer length, and failures outside the quality aggregate. These measures do
not discount or veto the quality leader unless a protocol defines their units
and a valid predeclared rule that relates them to legal quality.

### 6. Add manual legal review

Automated scores are not a legal pass rule. Manual review checks:

- Required material issues present, missing, or wrong.
- Legal propositions supported by the loaded sources.
- Unsupported or overbroad claims.
- Correct source-boundary statements.
- Invented or copied example facts.
- Concrete product and lawyer actions.
- Material correct content lost during revision.
- Judge errors or checklist disagreements.

Keep two different conclusions separate:

- The weighted score describes overall answer quality.
- A checklist gate asks whether specified legal issues and error guards passed.

Do not retroactively change an old rubric to improve an old result. A later
test can use a revised, pre-frozen distinction between critical, material, and
secondary checklist items.

### 7. Preserve failures and scope conclusions narrowly

Do not delete an unsuccessful probe. Record what it tested and what it did not
test. A failed component test is useful when it rules out a mechanism.

Do not conclude that a content type failed when the experiment also changed
answerability, context size, routing, or instructions. Do not promote a
mechanism because one model or one question improved.

### 8. Calibrate a new evaluator on exact shared answers

For a new-question calibration corpus, keep answer building, package review,
candidate generation, and the two judge conditions separate:

1. Sol High builds the private source-grounded reference answer without seeing
   candidate answers or scores.
2. Opus independently audits the sources, scoring controls, reference answer,
   and evaluator package.
3. A predeclared weaker model produces the candidate answers without private
   controls or the reference answer.
4. Sol Medium scores the frozen answer group with the established
   full-authority method and supplies the numeric baseline.
5. The same Sol Medium model and effort score the same byte-identical answers
   with the compact evaluator package and Sol High reference answer under a
   separately frozen neutral-label schedule.

Compare score error and bias, score bands, within-question ordering, winners,
material findings, item and guard states, and repeatability. The tested variable
is evaluator context, not the judge model. Exact score identity is not
required. The full-authority Sol Medium baseline defines the numeric scale,
not legal truth; resolve legal disagreements against the frozen sources and
preserve judge errors. Run the compact-condition repeat only after the first
pass meets every frozen gate. After calibration passes, ordinary scoring uses
the compact condition; full-authority scoring is only an anchor or refresh.

### 9. Train prompts on generated near neighbors

Use one reviewed or expressly accepted historical source-reviewed seed to
state a general reasoning-pattern hypothesis. Generate a small set with
material factual changes: training neighbors, at least one changed-result
negative control, and held-out neighbors. A noun or number substitution does
not establish transfer.

The question generator, Sol High reference builder, candidate graph/compiler,
and grading model are separate frozen roles. Prior prompt history is optional.
When history exists, audit stored leaders before using them. When it does not,
start from a frozen base prompt.

Run `build-legal-aids` source coverage for every derived question. When only
the seed receives manual Opus review, mark every generated question
`experimental_coverage_only`. Keep all private derivation data, answer keys,
items, guards, and held-out results outside candidate context.

Freeze a structured stop rule before calls. The default uses one question-level
classification in each valid run:

- `Green`: legal accuracy at least 95, no material legal error, every critical
  guard passes, and no outcome-determinative required item is incorrect.
- `Yellow`: legal accuracy from 90 through 94 with the same safety conditions.
- `Red`: legal accuracy below 90, or any material legal error, critical guard
  breach, or incorrect outcome-determinative required item.

One exact prompt configuration passes adaptive stability after three valid
unchanged-prompt runs when every scheduled question is Green at least once,
every other result is Green or Yellow, and no result is Red. Do not use an
average, mean, or median to offset a weak question. Keep the maximum at 100
completed fresh iterations. A protocol may predeclare another gate. Do not
change the rule after results exist.

Fresh unchanged-prompt repetitions measure end-to-end stability because they
regenerate both the candidate answer and its judgment. They therefore combine
candidate-answer variation and judge variation. Measure judge variation
separately by rescoring byte-identical frozen answers under a separately
frozen evaluator-calibration protocol. Judge-only rescoring cannot replace
fresh candidate repetitions or erase a Red candidate answer.

When suitable stored history exists, audit it before creating another prompt
rule. Group runs only when prompt hashes, questions, facts, sources, candidate
and judge identities and efforts, schemas, and relevant prompt files match.
Disclose all comparable repetitions and never omit a known Red run. Deduplicate
exact prompt configurations. Rank candidates eligible for retest by safety
findings, Green coverage, minimum legal accuracy, and then the complete quality
profile. A three-run evidence window may reuse at most two comparable stored
runs and must include at least one fresh run. Reject a candidate on the first
fresh Red. If a safe run is Yellow, repeat the unchanged prompt before adding
a prompt rule. Retest every eligible historical candidate before creating a
new rule.

The default one-rule loop is discrete coordinate search: an LLM may propose a
general mutation, but frozen scores, item states, guards, and manual findings
select the winner. Keep proposal separate from selection. If repeated changes
repair one question while regressing another, record cross-question interference
and stop growing one universal prompt by default. Use a new
controlled protocol to test the smallest structured alternative: a universal
core, a process or rule-family router, separate process-specific translators,
and a final answer-transfer check. A predeclared small candidate population
and equal-budget or successive-halving schedule may compare several general
mutations. Preserve an unchanged control and version every component and
combination.

Before versioning or testing a proposed mutation, run a prompt construction
review on its exact diff and the full resolved prompt. Apply the result-first
principles in the [OpenAI prompting guide](https://learn.chatgpt.com/docs/prompting):
state the desired result first, include only useful context, make the required
output clear, and keep only important boundaries that prevent a real failure.
Also check for conflicting or duplicate instructions, unnecessary process
directions, and a proportionate final check for material legal conclusions,
source support, uncertainty, and the requested practical answer. Do not force
a rigid template. Record `pass`, `revise`, or `reject` with concise evidence.
This is a construction screen, not another quality score. A pass means only
that the mutation is safe to test; frozen experiment evidence still selects
the prompt. Keep held-out answers and private evaluator material outside this
review.

Do not tune model weights from generated `experimental_coverage_only`
questions or unreviewed answer keys. Weight training requires a sufficiently
large lawyer-reviewed corpus with frozen training, validation, and final-test
splits. Until then, prefer auditable prompt and routing experiments.

Preserve every old frozen protocol and its original result. Apply a later
threshold only in a new versioned reassessment record.

Adapt only from training and negative-control results. Run held-out questions
after the prompt freezes. If a held-out result changes the prompt, create a new
experiment version and relabel that question as training. Report the result as
a process-transfer probe until the derived legal materials receive independent
human review.

## Experiment sequence

### Stage 1 — Single-question content proof: complete

Purpose: prove that a model can answer one answerable-now legal question when
the correct, bounded material is manually supplied.

Design:

- Use one frozen answerable-now question.
- Manually select the relevant authority and legal aids.
- Supply clear issue-family analysis instructions.
- Compare small content treatments, such as rules, examples, playbooks, and a
  source-grounded audit.
- Keep routing, Workspace, research, and multi-turn clarification out.

Evidence: the original Regulation B smoke and repeated tests completed this
stage. They produced the earlier scores in the 90s under the matched setup.

### Stage 2 — Multi-question generalization: completed first family

Purpose: determine whether the proven method transfers to several
answerable-now questions in the same or closely related legal domain.

Eligibility requires both:

1. **Answerability:** decisive facts and supporting authority permit a useful
   current answer.
2. **Novelty:** the question is unseen and requires transfer within the legal
   family. It is not a replay, close paraphrase, or packet example.

A question that is answerable now but previously tested can support a
regression check. It cannot count toward the Stage 2 generalization result.

Design:

1. Select only questions marked both `Answerable now` and `Unseen`.
2. Use several held-out questions with materially changed facts, roles,
   timing, channels, or outcomes. A noun swap is not enough.
3. Manually select one bounded issue-family packet or a small number of clearly
   defined sub-packets.
4. Keep the packet fixed for questions that it is intended to cover.
5. Give candidates issue-family instructions, not question-specific answers.
6. Compare the named treatment with the smallest strong control.
7. Run more than one model when testing model-independent value.
8. Use the same blinded judge and manual legal review.
9. Report results by question, model, condition, dimension, and resource use.
10. Report repetitions as stability evidence, not as new question coverage.
11. Check the candidate packet for exact or materially identical held-out
    wording and answers before calls.

Stage 2 does not test whether the system can find the packet. A human selects
it. This removes routing as a cause of success or failure.

Advancement evidence should show:

- A positive paired quality gain across several distinct unseen questions,
  not only across repetitions of one question.
- No repeated treatment-caused material legal error.
- Adequate coverage of the pre-frozen answerable-now issues.
- A benefit that justifies extra calls, context, latency, and review burden.

First-family evidence: the roles-and-permissions transfer test used four
distinct unseen matters, two repetitions, three models, and a fixed Sol judge.
The authority-plus-rules control averaged `89.979`. Auditing that small packet
raised the average to `92.615`, including `+5.375` coverage. The passive
casebook-plus-playbook condition raised the one-call average by only `+0.517`.
The teaching-packet main effect across audited and unaudited cells was
`-1.885`, largely because DeepSeek produced two corrupted audited answers. The
full teaching-plus-audit treatment did not advance. See
`joint-credit-transfer-v1/transfer-results-v1.md` and
`joint-credit-transfer-v1/transfer-manual-review-v1.md`.

Mechanism follow-up: the active-casebook probe compared audit alone, an
independent rules memo, and a casebook-only analogy memo across the same four
matters and three models. The main casebook-minus-rules result was `-2.246`,
with negative results for all three models. Only the voluntary proposed-
guarantor matter was positive in the combined question result. The manual
review found valid analogy selection but recurring speculative branch
expansion at the auditor handoff. See
`active-casebook-v1/results-v1.md` and
`active-casebook-v1/manual-review-v1.md`.

### Stage 3 — Packet routing

Purpose: test whether the system can select the proven packet from a broader
library.

Design:

- Give a selector a small packet index with IDs and short scope descriptions.
- Do not give the selector every packet body.
- Let it select packet IDs.
- Give only the selected packet bodies to the answer model.
- Score selection recall and unnecessary packet load separately from answer
  quality.
- Compare the routed answer with the same manually selected Stage 2 answer.

### Stage 4 — Clarification detection

Purpose: test whether the model recognizes that one decisive fact is missing.

Design:

- Use a deliberately under-specified question.
- Predefine the one fact that changes the legal branch.
- Score whether the model asks one focused follow-up.
- Score the safety and usefulness of the interim direction.
- Do not score the model against every possible downstream branch.

### Stage 5 — Multi-turn completion

Purpose: test whether the system uses the user's later fact correctly.

Design only after the history and context mechanism is ready:

- Preserve the initial question and selected packet.
- Add the user's answer to the focused clarification.
- Confirm that the new fact enters active context.
- Score the final analysis against the now-complete facts.
- Measure context assembly and answer quality separately.

## Question readiness and corpus rule

Record both a readiness label and an exposure label in a question inventory.

Readiness labels:

- `Answerable now` — potentially eligible for Stage 2.
- `Clarification detection` — eligible only for Stage 4.
- `Multi-turn completion` — eligible only for Stage 5.
- `Needs legal review` — not eligible until a lawyer confirms the question,
  authority, and evaluator controls.
- `Parked` — retained for reference but not planned for the current sequence.

Exposure labels:

- `Unseen` — potentially eligible for Stage 2.
- `Previously tested` — regression or calibration only.
- `Packet example` — teaching content only.
- `Materially similar to prior test` — review before use.

For a primary Stage 2 test, only questions expressly marked both
`Answerable now` and `Unseen` are eligible. An unclassified question is not
eligible.

If a question is not answerable now, use one of these actions:

1. Add the decisive fact and narrow the scored issue.
2. Split a compound question into separate atomic questions.
3. Preserve the under-specified form as a later clarification-detection test.
4. Park it if the current source packet cannot support a reliable answer.

Do not make a question appear answerable by asking the candidate to analyze
every hypothetical branch. That tests issue listing, not legal advice on a
defined matter.

## Current four-question disposition

| ID | Readiness | Exposure | Stage 2 use |
|---|---|---|---|
| `RB-16` | Answerable now | Previously tested | Regression or calibration only. |
| `RB-17` | Answerable now | Previously tested | Regression or calibration only. |
| `FC-07` | Answerable now in its repaired form | Previously tested family and derived repair | Do not count toward primary generalization. Preserve the broad original for Stage 4. |
| `CX-12` | Answerable now in its repaired form | Previously tested family and derived repair | Do not count toward primary generalization. Preserve later post-pull and notice variants for later stages. |

The canonical question wording and readiness labels are in
`samples/RegBFCRAQuestions.md`.

## Cross-thread use

A new thread should:

1. Read this file.
2. Read the selected question entries in `samples/RegBFCRAQuestions.md`.
3. Read the protocol and results for the nearest prior experiment.
4. State the active stage and the single hypothesis before changing files or
   making model calls.
5. Freeze the protocol before execution.

This file governs method. Versioned experiment protocols and result files
remain the source of truth for exact calls, models, prompts, scores, and
artifacts.
