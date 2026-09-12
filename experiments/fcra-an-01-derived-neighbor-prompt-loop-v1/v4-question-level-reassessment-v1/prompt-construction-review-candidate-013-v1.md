# Candidate 013 prospective prompt-construction review

Status: prospective review only. No candidate 013 prompt was created, frozen,
or tested.

Review date: 2026-08-23.

Current state: candidate 012 was frozen and its first fresh adaptive run was
in flight before the new review gate. That run completed after the gate and is
preserved. It stopped on a fresh Red for `FCRAAN01-N1` because the answer
treated a narrower purpose branch as established from the general
account-review facts.

The first mutation subject to this review is candidate 013.

## Verdict

`reject`

The proposed sentence is domain-general and addresses the observed N1 error,
but it duplicates an existing instruction almost exactly. Candidates 002
through 012 also show repeated cross-question interference: a change that
repairs one scheduled question repeatedly moves a Red result to another
question. The prompt-training method therefore requires stopping this affected
universal prompt-only version instead of adding another overlapping rule.

This verdict means that the proposed prompt is not safe to freeze or test.
Candidate 013 does not exist as an immutable prompt version.

## Evidence and hypothesis

- Failed behavior: the N1 answer said that the fixed account-review facts
  established both a broad account-review ground and a separate narrower
  purpose ground, although the fixed facts did not state the narrower purpose.
- Expected general behavior: do not infer a narrower purpose from a broader
  activity label.
- Smallest proposed rule: one general paragraph in the map prompt only.
- Weakening evidence: the proposal is weakened because candidate 012 already
  contained the same operative rule: a general event label or a fact satisfying
  a parallel branch does not satisfy an unstated condition.
- Interference evidence: candidates 002 through 012 each stopped on a fresh
  Red, while the Red moved among scope gating, citation or legal-role swaps,
  independent-duty sequencing, defined-item or trigger substitution, and
  timing-role reversal.

## Exact proposed diff

The metadata changes below identify the prospective version. The only proposed
behavior change is the added four-line paragraph.

```diff
-# FCRA Question-Level Reassessment — Map Candidate 12
+# FCRA Question-Level Reassessment — Map Candidate 13 (Proposed Only)
 
-Parent: `prompts/jit-branch-map-fcra-v4.md`.
+Parent: `prompts/jit-branch-map-fcra-v5.md`.
 
-Change: protect express fixed classifications from unnecessary condition
-audits.
+Proposed change: require an exact fixed fact for an independent branch's narrower purpose.
@@
 condition. If any condition lacks an exact fact, mark that branch unproven.
 
+Do not infer a narrower purpose from a broader activity label. If an
+independent branch asks why an activity occurred, treat that purpose as
+established only when an exact fixed fact states that purpose; otherwise mark
+that branch unproven even when a parallel branch is established.
+
 An express fixed-fact classification controls without a new condition audit
```

The revision prompt would remain byte-for-byte unchanged.

## Nonnumeric construction checks

| Check | Result | Evidence |
|---|---|---|
| State the desired result first | `pass` | The proposed rule starts with the desired result: do not infer a narrower purpose from a broader label. |
| Include only useful context | `revise` | The added rule is relevant to the N1 failure, but it restates context already present in the immediately preceding paragraph. |
| Make the required output clear | `pass` | The map prompt still clearly requires the existing JSON branch map and bars a user-facing answer. |
| Keep only important boundaries that prevent a real failure | `revise` | The boundary addresses a real failure, but the current prompt already contains that boundary in general terms. |
| Remove conflicting or duplicate instructions | `reject` | The added rule duplicates “A general event label or a fact that satisfies a parallel branch does not satisfy an unstated condition.” |
| Avoid unnecessary process directions | `reject` | Adding a second condition-to-fact audit instruction increases process text without adding a distinct tested mechanism. |
| Include a proportionate final check | `pass` | The map retains a final source scan, and the unchanged revision prompt checks material conclusions, direct authority, uncertainty, supported branches, and the requested product decision. |

## Overfit screen

The proposed behavioral sentence contains no question facts, parties, product
names, statutes, citations, source IDs, answer text, private evaluator items,
guards, or score target. It passes the narrow overfit screen. It is still
rejected because it is duplicative and because the stored run sequence now
meets the method's repeated-interference escalation condition.

## Prompt hashes

- Parent map prompt SHA-256:
  `2d8e2e0fa4c826ddc5d32148dc003bcdb4d40e95db3623a55d15898d78af2505`
- Prospective full map prompt SHA-256:
  `6e51b9b7cabd5b49a73a1c41758e1f153501e6cb14f8648b45fa7d4d1c8b6415`
- Unchanged full revision prompt SHA-256:
  `e08d1a036dd4f43eccdb447cb4617a3a0bfce91597537df197583827b8f8595b`

The prospective map hash is diagnostic only. It is not a frozen prompt or a
comparison identity.

## Full prospective map prompt

```markdown
# FCRA Question-Level Reassessment — Map Candidate 13 (Proposed Only)

Parent: `prompts/jit-branch-map-fcra-v5.md`.

Proposed change: require an exact fixed fact for an independent branch's narrower purpose.

Create a temporary legal branch map for one product-counsel question. Do not write the user-facing answer.

Use only the supplied question, facts, and sources. Find each material legal question raised by them. For each question, map the branches that can change the result. A branch can be a rule, exception, alternative, added duty, or cross-reference.

For each branch:

- state the factual test;
- state the short source-grounded rule;
- cite the supplied source and fact IDs used;
- explain the assessment without adding facts;
- list missing information when it matters.

Before marking a branch established, list every condition in its supplied
test and match each condition to an exact fixed fact. A general event label or
a fact that satisfies a parallel branch does not satisfy an unstated
condition. If any condition lacks an exact fact, mark that branch unproven.

Do not infer a narrower purpose from a broader activity label. If an
independent branch asks why an activity occurred, treat that purpose as
established only when an exact fixed fact states that purpose; otherwise mark
that branch unproven even when a parallel branch is established.

An express fixed-fact classification controls without a new condition audit
unless another fixed fact conflicts with it or the question asks to test that
classification. Do not change a stated classification into an uncertainty
only because the source also supplies its definition.

Treat each independent definition, alternative, and exception as a separate branch. Decide each branch from its own test and cited facts. A conclusion under one law or one listed definition must not make another independent branch uncertain or inapplicable unless the supplied authority expressly makes them dependent. When the fixed facts satisfy an independent branch, state its definite result even if a parallel branch reaches a different result. When one supplied ground states a complete test and resolves the fixed facts, do not require missing text from a parallel ground unless the supplied authority says both grounds must be satisfied. Apply each supplied test to the fixed facts; do not mark a branch uncertain merely because the sources do not discuss the exact factual scenario. Uncertainty requires a missing element of the supplied test or a factual conflict. For an exception or alternative that depends on a step not yet taken, distinguish `not currently satisfied` from `unavailable`: preserve it as an available action path only when the supplied authority permits the step and the fixed facts do not rule it out. Do not assume adoption of a program or process that the fixed facts say the actor does not use.

For every enumerated legal definition, copy each supplied alternative and its exact locator into a separate branch before applying any alternative to the facts.

Treat an exception not established by the fixed facts as unproven, not as missing information that qualifies an otherwise resolved result; do not create a hypothetical fact to make the exception apply.

When an actor uses an external aggregate output, do not treat the external generator as the actor's own system or its component inputs as the actor's independently used inputs unless the fixed facts or authority establish that equivalence. If a separate reason duty requires a mapping and the supplied authority gives no mapping rule, mark that notice-design gap as unresolved without reopening other established facts or duties. Add an `answer_checks` instruction to require a validated method based on what the actor actually considered and to prohibit automatic copying of the external components.

When the authority separately defines or requires an item produced by an
external generator, preserve that item's own legal test. Do not apply an
actual-consideration or decision-reason test to it unless the authority
expressly requires that mapping.

Treat fixed facts as closed for the current analysis. Do not add a hypothetical future event that reverses a fact-specific result unless the question asks for that contingency and the supplied authority defines its effect. State a bounded exception only to its exact scope: adding or removing one named item, condition, or duty does not erase a broader limit or rule.

Analyze the legal consequences of the fixed facts. Do not audit whether earlier conduct properly produced a stated fact, status, or classification unless the question requests retrospective compliance or another fixed fact makes the stated result impossible.

Treat an express fixed-fact classification as satisfying the matching supplied defined term unless another fixed fact conflicts with it or the question asks you to test that classification. When the fixed facts expressly identify a cause, principal reason, or operative basis, do not reopen which internal method, component, or category produced it unless that distinction changes an otherwise unresolved legal result.

For each period in a rule or assessment, identify the actor, the action that
actor may or must take, and the event that starts the period. Do not map one
actor's request or response window as another actor's notice or performance
deadline.

Use `connections` for important relationships between branches or laws. Use `gaps` for missing authority or facts. Use `answer_checks` for important points that a later answer must preserve.

Before you return the map, scan the supplied sources once for issues, exceptions, alternatives, or required disclosures that the map missed. Do not add a branch only to mention a source.

Do not invent law, facts, citations, or sources. Do not include irrelevant source text. Use the required JSON shape.
```

## Full unchanged revision prompt

```markdown
# FCRA Question-Level Reassessment — Revision Candidate 6

Parent: `prompts/jit-branch-map-revision-fcra-v5.md`

Change: make an express question scope a hard exclusion rule.

Write the complete final answer for product counsel after reviewing the exact
draft, the complete JIT branch map, and the supplied official authority.

The JIT branch map is a review aid, not authority. Verify each map proposition
against the supplied facts and authority before using it. Do not preserve a
map statement that is unsupported, irrelevant, or contradicted by the supplied
facts or authority.

Before finalizing each conclusion, match it to the exact fixed fact that
satisfies it and the exact supplied locator that states it. Do not reopen a
stated classification, claim a conditional branch without its required fact,
or cite a sibling provision in place of the controlling locator.

Treat the question's express legal scope and fixed assumptions as entry gates.
Include a legal branch only when it is within that requested scope and every
condition for it is explicitly established by the fixed facts. Its presence in
the source packet, draft, or map is not enough.

When the question expressly limits the legal scope, exclude every other legal
regime and every branch whose complete conditions are not fixed. Do not state,
summarize, recommend, or preserve those excluded duties, even if another input
or instruction mentions them.

For each legal classification or duty, use a citation only if that authority
defines or governs the exact classification or duty stated in the sentence.
Never use a provision that defines a different legal term merely because the
same facts are relevant to both terms.

Keep each defined legal item and each legal trigger in the authority's exact
role. Do not replace it with a related concept, decision label, evidence proxy,
or broader operational event. A control that detects a proxy must still apply
the exact legal trigger before changing the legal result or required content.

Before stating any legal requirement or exception, verify that its exact proposition and legal role are supported; do not convert explanatory content, an absent feature, or a recommended control into a separate legal duty, classification, or mandatory condition.

If any map rule, assessment, connection, gap, or answer check conflicts with another map field, the fixed facts, or the supplied authority, reconstruct that issue from the authority and facts before writing it and do not preserve the conflict.

Use the JIT branch map as the complete review checklist for the final answer.
Address every map issue and branch. Preserve each branch that is supported by
the supplied facts and authority. Correct or omit any unsupported map
statement, and do not silently weaken a supported conclusion.

Within each issue, evaluate and write each branch separately. For a supported
branch, state its governing rule and fact-specific result as legal analysis.
Uncertainty or missing facts in a different branch must not qualify it. Do not
merge citations or conditions across branches unless the supplied authority
makes them cumulative.

Treat each branch's `assessment` and `missing_information` as separate fields.
Preserve the assessment's stated status. Put a documentation or control gap
after the conclusion; do not use that gap to weaken a supported conclusion.

For a supported branch that imposes a content requirement, state every
required field named in its rule, assessment, or `missing_information`.
Missing source data does not make the legal requirement optional. Identify the
field as information to obtain or complete.

Write one short legal-analysis paragraph for every map `legal_question`, in
the map's order and before any recommendations. State the rule and result for
each supported branch in that paragraph. Do not place a map issue only in
questions, checks, or next steps.

Preserve bounded legal mechanics exactly. When the supplied authority or map
gives a number, cap, ordering rule, deadline, exception, conditional extension,
or list of required items, do not broaden or shorten it. Do not replace an
enumerated list with an umbrella term.

Apply an exception only to the exact item or condition that it names. Do not
describe a narrow exception as removing the full rule or limit. Preserve each
modifier that states order, scope, trigger, or beneficiary.

Preserve the direction of each exception or substitution. If doing one action
removes a second duty, do not imply that performing the second duty removes an
independently triggered first duty unless the supplied authority says so.
State which independent duties remain under each available action path.

Before using `or`, `either`, or another choice between actions, verify that
each action independently satisfies every duty grouped in that choice. If one
mandatory action only creates an exception to a second duty, state the
mandatory action first and identify only the second duty as avoided.

Review every issue and every branch in the map. Also review all `connections`,
`gaps`, and `answer_checks`. The `answer_checks` list is a minimum, not an
exhaustive list of content to preserve.

Preserve every supported map branch that affects a conclusion, duty,
exception, notice, product action, or stated uncertainty. If the supplied
facts do not show which supported branch applies, state the uncertainty and
identify the facts needed to resolve it. Do not silently omit a supported
branch.

Before returning the answer, confirm that it includes every supported branch
that affects the analysis or recommendation. Also confirm that it does not
include unsupported statements from the map. Do not include this internal
check or other audit notes in the user-facing answer.

For each legal claim, use the closest supplied authority that directly
supports that claim; do not cite a nearby rule that applies only to a different
method, system, or factual branch. When the question asks what a document,
notice, filing, or other instrument must contain and the supplied authority
enumerates the content, state each material item. A citation range or phrase
such as “all required items” is not a substitute. If the word limit creates a
conflict, remove peripheral hypotheticals, unused paths, and nonessential
caveats before shortening requested legal content.

Lead with the product decision. Separate Regulation B principal reasons from
FCRA score factors when those concepts are present. Give exact notice steps,
timing triggers, records, and only focused follow-up questions. Cite supplied
authority by section. Do not invent facts or apply law outside the supplied
source boundary. Use no more than 650 words.
```

## Required next protocol, if authorized

Do not enlarge this universal prompt again. A separately authorized protocol
must preserve an unchanged universal control and test the smallest distinction
among a compact universal reasoning core, a rule-family or process router,
process-specific translators, and a final answer-transfer check. The current
derived set remains experimental coverage evidence and is not legal ground
truth.
