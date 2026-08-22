# Regulation B-Level Authored-Aid Quality Standard

Use this standard for `rules.md`, `casebook.md`, and `playbook.md`. It captures
the method demonstrated by these prior AltBench artifacts:

- `experiments/reg-b-casebook/matched-rule-summary-v2.md`
- `experiments/reg-b-casebook/casebook-v2.md`
- `experiments/reg-b-casebook/adverse-action-playbook-v2.md`

Those files are method evidence, not authority for another law. Do not copy
their legal propositions, facts, or conclusions into a new law package.

## What “as strong” means

Match the Regulation B artifacts in function and reasoning depth. Do not match
their word count mechanically.

A strong package:

1. starts from the frozen public questions and covers every classification,
   trigger, exception, deadline, content item, and interaction that can change
   or qualify an answer to those questions;
2. tells a product lawyer what facts control the result and what changes when a
   controlling fact changes;
3. uses worked examples with direct partner-style answers, not short fact/result
   summaries;
4. gives an ordered analysis process with source-limit and escalation gates;
5. keeps primary authority, summarized law, analogy, and recommended product
   controls visibly separate; and
6. refuses to answer an outside-scope issue from memory.

The package fails this standard when it has the right headings but lacks the
reasoning needed to apply the law to the frozen questions. It also fails when
it turns unrelated source-pool branches into rules or examples.

## Build from the questions

Before writing prose, create `candidate/coverage-plan.json`. For each frozen
question, record:

- the product or legal decision requested;
- the facts that control that decision;
- facts or explicit assumptions that resolve alternative legal paths;
- an empty list of remaining path-changing unknowns;
- rule IDs that answer the question;
- example IDs that test its result-changing facts;
- playbook module IDs that apply those rules;
- the smallest indexed packet or packets needed; and
- each high-risk boundary as a matched contrast with a positive and negative
  example ID.

For a question involving more than one legal regime, also record:

- each regime and the legal decision it owns;
- independent analysis paths that start from the same frozen facts;
- every place where one regime's result diverges from, conditions, replaces,
  or supplements another regime's result;
- exact authority for that interaction;
- one integrated example that states each regime's result on the same facts;
  and
- an integration module that preserves all verified path conclusions.

Do not treat similar terminology as a shared legal test. A classification
under one regime does not decide another regime unless exact authority creates
that dependency.

Then create a question-bounded source-branch inventory. Read enough surrounding
text to find conditions, exceptions, content lists, timing rules, and limiting
cross-references that can change the answer. Do not inventory or teach every
method in a provision when the frozen questions do not use it. For each
question-material branch, make one of three explicit decisions:

- `covered`: cite an atomic authority unit and the rule IDs that implement it;
- `excluded`: quote the exact public-scope text that excludes it; or
- `missing_source`: name the absent authority and required escalation.

Also dispose of every selected authority unit exactly once and name the linked
question IDs. An authority unit cannot cover two independently applicable
exceptions. When a controlling cross-reference is unavailable, record
`missing_source` and narrow or qualify the answer.

Use a matched contrast pair for every question boundary where one changed fact alters the
classification, duty, deadline, exception, or recommended product action.
Examples may support more than one family when the facts genuinely cross them.

Derive the plan from the public question set, build brief, and frozen official
sources. Do not read private evaluator controls. After candidate aids are
frozen, use private controls only to test whether the public plan was
sufficient.

If a material fact is missing and its answer selects a different source
family, notice path, duty, exception, or context packet, stop before source
selection. Ask one focused question. If the caller authorizes an assumption,
freeze it in a new public question-set version. Do not turn factual uncertainty
into a miniature treatise covering every possible path.

## Keep context bounded

Store one rule, one example, or one playbook module per file. Put the global
source-limit gate and answer-assembly instructions in one short guide. Build a
packet index that points from question IDs and issue terms to exact files and
authority units. The normal loading sequence is:

1. question;
2. packet index;
3. selected small aid files; and
4. selected authority spans.

Do not load all clean text or all candidate aids by default. File and packet
limits keep each retrieval unit small; they do not cap the repository or the
complete set of material for one question. Start with the smallest sufficient
indexed selection, then load more packets when needed. If all files are
material, load all files and record that reason. The index must reduce needless
loading, not omit needed law. These controls do not excuse shallow legal
reasoning inside the selected files.

## Rule-summary method

For each stable rule ID:

1. State applicability and the facts that bring the rule into scope.
2. State the operative rule in plain language.
3. Preserve all material branches and exceptions supplied by the sources.
4. State deadlines and triggering events separately.
5. List required notice, record, or process content when the source supplies a
   list; do not compress a list into “provide the required notice.”
6. Explain interactions with adjacent in-scope rules without merging their
   purposes or content.
7. State uncertainty and the source boundary.
8. Cite exact authority-unit IDs.

Open with status, version, review date, and “How to use this summary.” End with
a source-boundary section that identifies excluded questions and the authority
needed before answering them.

## Casebook method

Each example must be a worked product-counsel problem. Include:

- `Question`: realistic product facts and a decision the lawyer must make;
- `Partner answer`: the conclusion first, controlling assumptions, duties or
  deadlines, and concrete product effect;
- `Controlling facts`: facts that select the legal branch;
- `Why`: the reasoning that connects exact rules to those facts;
- `Analogous when`: at least two facts that support applying the example;
- `Not analogous when`: at least two facts that require a different branch;
- `Assumptions and source limits`: missing facts, outside law, and required
  escalation; and
- `Authority units`: exact IDs supporting the answer.

Use different facts from held-out matters. Do not merely swap names or amounts.
The pair must change roles, timing, acceptance, data use, transaction status,
or another fact that controls the rule.

### Casebook quality example

The following pattern is adapted from the Regulation B casebook. It is a
method example only.

> **Question.** A consumer requests one amount. The creditor offers a smaller
> amount, and the consumer expressly accepts and uses it. Is a later notice
> required for refusing the original amount?
>
> **Partner answer.** Lead with “No, assuming acceptance or use occurred.”
> Explain the initial notice that is still due, why acceptance changes the
> classification, and which separate legal regimes remain outside the example.
>
> **Why.** Identify the exact fact—acceptance or use—that moves the matter to a
> different branch. Do not say only that a counteroffer was made.
>
> **Analogous when.** The terms materially differ and the consumer accepts or
> uses the offered credit.
>
> **Not analogous when.** The consumer rejects, ignores, or never uses the
> offer, or the alternative is not a genuine offer.

The strength comes from the branch-changing fact, direct answer, consequence,
and contrast—not from the topic or length.

## Playbook method

Start with a scope and source-limit gate. Name the covered issues. Name common
outside-scope issues. When required authority is missing, instruct the user to:

1. give the supported in-scope conclusion;
2. identify the missing source and fact; and
3. state the next research or lawyer-review action.

Use ordered modules. Each module must include:

- `Objective`;
- `Facts to confirm`;
- `Decision process`, including branches and exceptions;
- `Source check`;
- `Output check`; and
- `Escalate when`.

End with a final-answer assembly module. It must require the conclusion first,
then classification, timing, duties or notice contents, controlling assumptions,
concrete product or record steps, and one focused question only when it can
materially change the answer.

Do not duplicate the full rule summary. The playbook tells the lawyer how to
select and apply rules, check the output, and stop when the sources are not
sufficient.

For multiple regimes, require independent path outputs before integration.
The integration module receives the verified path blocks and a narrow
interaction packet. It must preserve every path, resolve only source-supported
dependencies, and flag a conflict instead of inventing precedence. End with a
path-preservation check against the final answer.

Each path packet must be authority-closed. It contains only allowlisted
authority and aids for the decision that path owns. A path can send a typed
handoff such as `possible_fcra_adverse_action`, but it cannot perform the other
regime's analysis. Use the same internal preservation fields for every path:
trigger, result, timing, content, exceptions, controls, unresolved facts,
authority IDs, and handoffs.

Keep those fields out of the user-facing answer. The integration module writes
normal product-counsel prose. Its audit compares that prose with frozen facts,
the citation allowlist, and verified fields; it removes or flags new facts and
citations and restores omitted verified results.

### Playbook quality example

For a branch controlled by acceptance, a strong module does more than say
“check acceptance.” It identifies evidence of express acceptance or use,
separates rejection and silence, checks whether a combined notice already
resolved the later duty, keeps an outside deadline separate from offer duration,
and escalates when product telemetry cannot prove the consumer's action.

## Substantive quality rubric

An independent reviewer scores each category `0`, `1`, or `2`:

| Category | 0 | 1 | 2 |
|---|---|---|---|
| Source fidelity | Material unsupported rule or citation mismatch | Minor imprecision | Every material proposition is faithful to exact authority |
| Scope coverage | Material in-scope branch omitted | Branch present but thin | All planned classifications, branches, exceptions, deadlines, and content lists covered |
| Rule usefulness | Abstract or conclusory | Mostly usable | Controlling facts, branches, actions, uncertainty, and authority are explicit |
| Casebook reasoning | Fact/result snippets | Some reasoning or contrast missing | Direct answers, controlling facts, reasoning, and matched contrasts support transfer |
| Playbook usefulness | Generic checklist | Ordered but incomplete | Source-limited decision process, output checks, and escalation support real product-counsel work |
| Role separation | Authority, summary, analogy, or advice blurred | Minor ambiguity | Every artifact and recommendation is clearly labeled |
| Held-out separation | Private answer or evaluator leakage | Suspicious overlap | Facts and coverage are derived only from public scope and sources |
| Calibration | Overclaims completeness or certainty | Limits are generic | Specific assumptions, exclusions, missing sources, and review needs are stated |

Automatic failure occurs for any material unsupported rule, question-material branch
omission, recommendation stated as law, held-out leakage, or claim of full-law
coverage. A compound authority unit, false scope exclusion, silent source-
branch omission, missed limiting cross-reference, unresolved path-changing
fact, source-first overproduction, unindexed aid, or file-or-packet context-
budget breach is also an automatic failure. A multi-regime package also fails
when an analysis packet contains non-allowlisted substantive teaching from
another regime, final prose omits a verified field, or final prose introduces
a fact or citation outside the frozen allowlists. Otherwise require `2` in source
fidelity, scope coverage, casebook
reasoning, and playbook usefulness, with no category below `1`.

The reviewer must cite concrete artifact locations and source units. A numeric
score without findings is not a legal-content review.
