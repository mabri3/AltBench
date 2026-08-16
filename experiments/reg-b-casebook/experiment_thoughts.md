# Experiment Thoughts: Authority, Rules, Casebooks, and Playbooks

Status: durable experiment rationale; do not load this file into candidate or
judge context

This note explains the thinking behind the “Playbooks vs Examples” experiment
line. It does not report scores, model names, run IDs, or experiment outcomes.
The versioned protocols and result files in this directory remain the source of
truth for those details.

## Purpose

AltBench is testing whether a small and clear scaffold can help a model do
useful product-counsel work. The key question is not only whether the model has
the law. The key question is how the system should present legal knowledge so
the model can select, apply, and explain it.

The experiment line started from a practical training comparison:

- A lawyer can give a junior associate the legal sources.
- A lawyer can also give the associate a short statement of the rules.
- A lawyer can show the associate similar matters and explain why they came out
  as they did.
- A lawyer can give the associate an ordered process for analyzing a new
  matter.

Those are different forms of assistance. The tests were designed to separate
them before AltBench combines or automates them.

The long-term product idea is broader than one Regulation B benchmark. A small
legal assistant should handle a large share of recurring in-house questions.
For questions it cannot safely answer, it should identify the missing facts,
uncertain issues, and focused questions that need lawyer escalation. This
experiment line tests how to package the recurring knowledge. It does not yet
test the escalation workflow.

## Working definitions

These terms must remain distinct. Earlier discussion sometimes used “scenario
guide” for a document that mixed several of them. That ambiguity is why the
later experiments separated the formats.

### Authority

Authority is the current legal source material. Examples include statutes,
regulations, official interpretations, and other sources that can support a
legal proposition.

Authority answers:

> What does the controlling source say?

Authority is the legal foundation. The other formats are teaching and analysis
aids. They do not become legal authority merely because they help a model.

### Rule summary

A rule summary is a compact, declarative statement of the substantive law. It
contains the important rules, exceptions, qualifications, and citations. It
does not contain worked scenarios and does not prescribe an analysis sequence.

A rule summary answers:

> What are the rules in a form that is easier to find and use?

The matched rule summaries in this experiment were designed to contain the
same legal propositions as the related casebook. This makes it possible to
compare format instead of comparing complete content with incomplete content.

### Casebook

A casebook is a set of concrete, solved examples. In this repository,
“casebook” means synthetic teaching examples. It does not mean judicial
opinions or case law.

Each useful entry contains:

- A product or legal question.
- The material facts.
- A partner-style answer.
- An explanation of why the facts lead to that answer.
- Facts that make a new matter analogous.
- Facts that make a new matter not analogous.
- The supporting authority.
- A review date.

A casebook answers:

> How was a similar matter analyzed, and which facts changed the result?

The core mechanism is case-based reasoning. The model compares the new matter
with solved matters. It must identify the important similarities and
differences. A contrast pair is stronger than one positive example because it
shows the boundary where the answer changes.

### Playbook

A playbook is an ordered analysis procedure. It tells the model what to inspect,
in what order, and what it must confirm before it answers. It is closer to a
partner's work instructions or a checklist than to a legal treatise.

A playbook answers:

> What steps must I perform so I do not miss a material issue or branch?

A playbook can include:

- Scope and entry conditions.
- Facts to identify.
- Classification steps.
- Decision branches.
- Required authority checks.
- Required output checks.
- Missing-fact and uncertainty checks.
- A final coverage check.

The rule summary should carry the complete declarative law. The playbook should
carry the complete procedure. The playbook can point to each required legal
issue, but it should not repeat all legal prose. Repeating the law would make it
unclear whether a gain came from procedure or from seeing the same rule twice.

### Scenario card or scenario map

A scenario card maps trigger facts to likely classifications, issues,
authority, missing facts, and possible actions. It must not map a fact pattern
directly to a mandatory final answer.

The early “scenario guide” idea mixed:

- A short playbook.
- One or more worked examples.
- An issue and authority map.
- Common-error warnings.

That hybrid can be useful as a product artifact. It is not a clean experiment
treatment. The later test design split it into rules, casebook examples, and a
playbook so each mechanism could be measured.

### Partner packet

A partner packet is the combined treatment:

- Authority.
- A rule summary.
- A casebook.
- A playbook.

It most closely resembles how a partner might train a junior associate. It is a
composition candidate, not the first causal test. Its parts must first show
value alone.

### Raw, Staged, Workspace, and RLM-lite

These are execution or context mechanisms. They are not legal-content formats.

- **Raw** is one direct answer call with the selected sources and core prompt.
- **Staged** adds separate analysis or research calls before the answer call.
- **Workspace** gives the model persistent working state, such as a draft and
  selected evidence, across calls.
- **RLM-lite** keeps a large corpus outside the prompt and gives the model
  bounded tools to list, search, read, analyze batches, and combine findings.

This distinction matters. A casebook can fail because its content is weak, the
model ignores it, the system loads the wrong casebook, or the corpus is too
large to manage. Those are four different problems and need four different
tests.

## The central theory

The experiments test four layers in order:

1. **Content:** Does the source contain the needed law and distinctions?
2. **Representation:** Are rules, examples, procedures, or a combination the
   best way to help the model use that content?
3. **Attention and execution:** Does the model follow the useful material when
   it is present?
4. **Selection and scale:** Can the system load the correct material from a
   larger library without adding more cost and failure than the aid is worth?

The order is deliberate. Automatic routing cannot rescue a casebook that does
not help when it is manually supplied. Workspace cannot prove that a playbook
is useful if both are introduced in the same test. RLM-lite is unnecessary when
the complete source packet already fits comfortably in direct context.

## How the test sequence developed

### 1. Separate large-context management from legal-reasoning aids

The first discussion compared two ideas that solve different problems:

- RLM-style context management helps a model work over many large documents.
- Scenario maps and examples help a model reason about recurring legal fact
  patterns.

The near-term hypothesis favored examples because the active matter did not
require large-corpus machinery. RLM-lite was parked until a frozen matter no
longer fits direct context or makes direct delivery materially wasteful.

### 2. Turn a scenario guide into a testable candidate

The first proposed candidate was a Markdown scenario guide. It included facts
to identify, a decision path, an authority map, answer requirements, worked
comparisons, and common mistakes.

The theory was that one reusable document could help the model transfer from a
known scenario family to new questions. The test needed three separate
artifacts:

```text
Candidate guide -> candidate sees it
Held-out question -> candidate sees it
Evaluation sheet -> candidate never sees it
```

The held-out questions had to change material facts. A simple rewrite would
only test repetition.

### 3. Split case-based reasoning from procedural reasoning

The user identified that a partner might give a junior associate both an
analogous matter and instructions. This exposed two mechanisms inside the
scenario guide:

- **Casebook:** learn from solved matters.
- **Playbook:** follow a general process.

The experiment line chose to test the casebook first. Concrete examples were
the more direct and smaller hypothesis. They might also demand less abstract
reasoning from a weaker model.

The first casebook format used contrast pairs. It was designed to test three
abilities:

1. **Direct recognition:** A new question closely matches an example.
2. **Analogy:** Surface facts differ, but the same legal distinction controls.
3. **Boundary recognition:** The matter looks similar, but one material fact
   changes the answer.

Boundary recognition is the main safety check. Examples can anchor the model to
an attractive but wrong answer.

### 4. Test whether a supplied casebook helps

The first bounded casebook test manually supplied the correct casebook. It kept
the question, authority, prompt, context strategy, and evaluation method fixed.
The treatment changed only whether the casebook was present.

This test asked:

> If the correct casebook is handed to the model, does it produce a better
> answer?

It deliberately did not ask whether AltBench could find the correct casebook.
Manual loading separated content value from routing quality.

Full context was used because the small casebook fit. Workspace, external
research, and automatic selection were excluded because each would add another
cause for success or failure.

### 5. Separate casebook value from the Staged process

An answer-only Raw arm and answer-only Staged arm would be almost the same when
both receive the same casebook. This led to a two-factor test:

| | No casebook | With casebook |
| --- | --- | --- |
| Raw | Authority and one answer call | Authority, casebook, and one answer call |
| Staged | Authority and staged reasoning | Authority, casebook, and staged reasoning |

The comparisons had different meanings:

- Casebook with Raw minus Raw alone: casebook value in one call.
- Casebook with Staged minus Staged alone: casebook value after staged work.
- Staged minus Raw without a casebook: staged-process value by itself.
- Staged minus Raw with a casebook: staged-process value after examples are
  available.
- The difference between those effects: whether the mechanisms reinforce or
  interfere with each other.

Workspace stayed off. Otherwise, examples, staged prompts, persistent drafting,
revision, and source selection would all change together.

### 6. Isolate analogy from compact rule content

A casebook contains legal explanations as well as examples. A gain over raw
authority could come from shorter and clearer rules, not from analogy. The next
test therefore used three content conditions:

| Condition | Candidate context |
| --- | --- |
| Authority | Current authority only |
| Matched rules | Authority plus a no-example rule summary |
| Casebook | Authority plus worked examples |

The rule summary and casebook were matched for substantive proposition
coverage, citations, exceptions, and qualifications. The intended main
difference was declarative rules versus worked scenarios.

Held-out questions were grouped by the kind of transfer they required:

- Near analogies.
- Boundary or near-miss questions.
- Questions that combine principles from more than one example.

The primary comparison was casebook minus matched rules. Authority-only was a
useful baseline because it showed the value of any compact teaching aid.

The possible interpretations were defined before the run:

- **Casebook greater than rules greater than authority:** evidence that examples
  add an analogy benefit.
- **Casebook approximately equal to rules, and both greater than authority:**
  compact legal content helps, but examples have not earned their extra upkeep.
- **Rules greater than casebook greater than authority:** declarative rules are
  the better broad format.
- **Neither aid greater than authority:** the prior effect may have depended on
  question fit or ordinary model variation.

### 7. Test generality and content completeness

Later tests reused the same format comparison for two different purposes:

- **Generality:** Does the treatment logic hold across different candidate
  models, or is it model-specific?
- **Content completeness:** If a format is missing a needed proposition, repair
  the matched sources and rerun only the affected held-out questions.

These tests were not meant to select a favorite model. They were meant to avoid
mistaking one model's behavior or one source gap for a general conclusion about
rules or examples.

The repair logic also separated two failure classes:

- The needed rule is absent or unclear: improve the source content, then rerun.
- The needed rule is present but not used: stop adding prose and test attention
  or execution mechanisms.

### 8. Test the combined information packet

A later configuration test supplied authority, matched rules, and the casebook
together. This asked a practical composition question:

> If the model receives both concise rules and worked examples, can it use the
> combined packet reliably?

This was not a causal format test. It could not identify which component caused
any change. Its purpose was to screen a plausible operating configuration after
the isolated format tests.

## Future test sequence

The following order preserves the reasoning in the thread. Each step should be
separately authorized and preregistered before it runs.

### 1. Build a matched playbook candidate

Create a passive Markdown playbook for the same scenario family.

Before testing it:

- Keep the full substantive law in the matched rule summary.
- Give the playbook a complete analysis procedure.
- Use a coverage ledger that maps every required issue to one playbook step.
- Do not include worked scenarios.
- Do not repeat the full rule prose.
- Keep the playbook candidate-facing and the scoring checklist evaluator-only.

This construction check matters. An incomplete playbook test would measure
missing content, not procedural value.

### 2. Run the rules, casebook, and playbook composition test

Use a two-factor content design:

| Condition | Authority | Matched rules | Casebook | Playbook |
| --- | ---: | ---: | ---: | ---: |
| A — Rules baseline | Yes | Yes | No | No |
| B — Rules plus playbook | Yes | Yes | No | Yes |
| C — Rules plus casebook | Yes | Yes | Yes | No |
| D — Partner packet | Yes | Yes | Yes | Yes |

This design answers:

- Does a playbook help when there are no examples? B minus A.
- Does a casebook help when there is no playbook? C minus A.
- Does a playbook help the model use examples? D minus C.
- Do examples add value after a procedure is present? D minus B.
- Do the two mechanisms reinforce or interfere with each other?

Use Raw first. Keep Workspace, Staged reasoning, research, and routing off. The
first question is whether the passive content formats work, not whether another
mechanism can force the model to use them.

Use new held-out questions that include close matches, changed boundary facts,
combined issues, and at least one question outside the playbook's scope. Freeze
the questions and private checklists before candidate calls.

### 3. Test an enforced analysis worksheet only if needed

If the passive playbook contains the correct steps but the model skips them,
test a short required worksheet before the final answer. The worksheet could
require the model to record each issue, relevant fact, applicable branch,
authority check, and unresolved fact.

This is an attention and execution test. It is smaller and more direct than a
general Workspace test.

Compare:

- Winning passive content packet.
- The same packet plus the required worksheet.

Do not add new legal content in the worksheet condition.

### 4. Reintroduce Workspace only after the worksheet question

Workspace becomes relevant if the worksheet helps but cannot be maintained
across many documents or follow-up turns. At that point compare:

- Winning passive packet.
- Packet plus worksheet.
- Packet plus Workspace.
- Packet plus worksheet and Workspace, only if the simpler contrasts justify
  it.

Workspace should manage persistent work. It should not silently decide the law
or compensate for an unproven content format.

### 5. Test automatic content selection

Routing is a separate hypothesis. Test it only after one content format or
combination earns continued use when manually supplied.

Start with a small directory. Each entry should contain:

- A stable content ID.
- “Use for” topics and fact patterns.
- “Do not use for” boundaries.
- The review date.
- The kind of content: rules, casebook, playbook, or partner packet.

The model selects an ID. The host loads only a listed item through a bounded
read operation.

The selector test must include:

- Questions that clearly need one item.
- Similar questions that need no item.
- Questions that need a different item.
- Questions that need two compatible items.
- Questions near a “do not use” boundary.

Record correct loads, missed loads, unnecessary loads, conflicting loads, and
answer quality. A routing failure must not be confused with a content failure.

### 6. Grow from one scenario family toward the recurring-question corpus

The intended corpus is not “80 percent of the law.” It is a maintained set of
recurring question families that covers a large share of actual in-house work.

For each family:

1. Collect representative questions from real workflow experience.
2. Group them into legal distinctions, not only surface topics.
3. Build contrast pairs around facts that change the answer.
4. Reserve unseen close, boundary, combined, and out-of-scope questions.
5. Require lawyer review of the teaching content and evaluation sheet.
6. Track the authority date and refresh rule-dependent content when the law
   changes.

The earlier idea of roughly twenty Regulation B questions is a corpus-building
target, not a reason to write twenty random examples before the format proves
useful.

### 7. Test small question-matched packets

If broad rule summaries or casebooks create attention problems, test the
smallest selected packet that can answer one question:

- One matched rule excerpt.
- One analogous example.
- Current authority.

This distinguishes a weak representation from a context-selection problem. It
also gives a bounded bridge between manual full-context tests and automatic
routing.

### 8. Test RLM-lite only at the scale threshold

RLM-lite is a Memory experiment for a large corpus. It is not a replacement for
rules, casebooks, or playbooks.

Trigger the test only when a frozen multi-document matter no longer fits direct
context or makes direct delivery clearly wasteful. Compare:

1. `full_context`
2. `lexical_tools`
3. `rlm_lite`

The RLM-lite condition should expose only bounded, read-only operations:

- `list_documents`
- `search_documents`
- `read_slice`
- `analyze_batches`
- `combine_results`

Use the selected candidate model for every analysis call. Preserve exact source
IDs and ranges. Measure legal quality, source recall, calls, tokens, latency,
traceability, and maintenance. Do not add arbitrary code execution or
unrestricted recursion unless the bounded test first shows a clear need.

## Design rules for every replay

### Change one layer at a time

Do not change content format, model workflow, routing, and Memory in one test.
When several mechanisms change together, the result cannot identify the cause.

### Match substantive coverage

Before comparing formats, use a proposition ledger. For every required legal
proposition, record whether it appears in the authority packet, rule summary,
casebook, and playbook coverage map. Repair material mismatches before the run.

The formats need not use the same words. They must cover the same law needed by
the frozen questions.

### Use held-out questions

Candidate teaching material must not contain the evaluation question or a
canned answer to it. The evaluation set should test:

- Direct recognition.
- Analogy across different surface facts.
- Boundary recognition when one fact changes the result.
- Combination of several rules or examples.
- Out-of-scope recognition.

### Use contrast pairs

For each major issue, include a positive example and a near-miss or contrary
example. This teaches which fact controls and exposes anchoring.

### Freeze before running

Freeze and record:

- Candidate-facing content.
- Held-out questions.
- Evaluator-only checklists.
- Authority snapshots.
- Prompt and Harness settings.
- Context and workflow settings.
- Repetition plan and treatment order.
- Promotion and stopping rules.

The exact model and provider may vary by experiment. Their identities belong in
the run record, not in this theory note.

### Repeat, balance, and blind the conditions

Use matched repetitions because one model can answer the same question
differently across calls. Alternate or randomize treatment order so provider
drift does not favor one condition. Keep each history isolated. Blind the judge
to the content condition when the application permits it.

Do not retry or exclude a completed answer merely because it is weak. Record
failures and incomplete answers under the frozen protocol.

### Reuse historical controls only with exact proof

A prior run can replace a fresh control only when the relevant frozen input is
the same. Verify the question, provider and model settings, prompt hashes,
authority hashes, workflow, context policy, and assembled candidate message.

If a casebook or playbook block is removed from a treatment input, the remaining
input should match the historical control byte for byte. If it does not, use a
fresh control and do not claim a matched comparison.

### Prefer issue checklists over one score

The main evidence should show whether the answer handled each material issue,
applied each controlling distinction, avoided copied facts, cited support, and
gave useful product actions. A weighted aggregate score is supporting evidence.

### Measure the cost of the aid

Track calls, tokens, latency, answer length, maintenance work, and source-review
burden. A format must earn its complexity. More context is not automatically a
better scaffold.

### Keep safety boundaries visible

- Teaching material is not legal authority.
- The candidate must verify important propositions against current authority.
- A matched example is evidence for reasoning, not proof of legal correctness.
- Missing facts and uncertainty must remain visible.
- Automated evaluation does not replace lawyer review.
- No test result should automatically change prompts, routing, or default
  configuration.

## Advancement criteria

Set the exact threshold before each run. The general standard is:

- No repeated material legal error caused by the treatment.
- Better required-issue coverage on more than one question type and across
  repeated observations.
- No material reduction in legal accuracy or source support.
- For a casebook, improvement on analogy, boundary, or combined questions, not
  only on answer style or direct recognition.
- For a playbook, improvement both without examples and after examples are
  present. This shows that the procedure is useful alone and in composition.
- No recurring copied-example facts, false analogy, or mechanical checklist
  answer that ignores a material difference.
- Evidence that the benefit is not limited to one candidate model before the
  format becomes a broad default.
- Calls, tokens, latency, answer length, review effort, and maintenance cost are
  proportionate to the legal-quality gain.
- Independent lawyer review before promotion to a supported or default
  product condition.

A candidate that does not meet its rule should remain parked, be revised only
for a named content defect, or be removed. A failed bounded probe is useful
because it narrows the next hypothesis.

## Replay blueprint

A future model can reconstruct the experiment line with this sequence:

1. Select one legal scenario family with recurring product-counsel questions.
2. Freeze the current authority packet.
3. Create a proposition ledger for the issues required by the held-out set.
4. Write a matched declarative rule summary.
5. Write a casebook with concrete contrast pairs and no held-out question.
6. Write a playbook with the complete procedure and no worked examples.
7. Create a private evaluation set with close, boundary, combined, and
   out-of-scope questions.
8. Run the rules, rules-plus-casebook, rules-plus-playbook, and combined packet
   under the same one-call full-context condition.
9. Review issue-level legal behavior before aggregate scores.
10. If content is present but ignored, test an enforced worksheet.
11. If persistent work becomes necessary, test Workspace.
12. After a content packet earns use, test directory-based automatic loading.
13. After the corpus crosses the direct-context threshold, test RLM-lite.

For exact historical questions, hashes, repetition counts, and run mechanics,
use the evaluator protocols and result artifacts listed in `contextmap.md`.

## Simple explanation

Authority is the law book.

Rules are the short notes about what the law book says.

A casebook is a set of solved examples.

A playbook is the checklist for solving a new problem.

Workspace is the model's desk where it keeps work in progress.

RLM-lite is a filing clerk for a room that has too many documents to put on the
desk.

The tests first ask which learning aid works. Later tests ask whether the model
follows it, whether AltBench can find it, and whether the system can manage many
of them. Keeping those questions separate makes each answer useful.
