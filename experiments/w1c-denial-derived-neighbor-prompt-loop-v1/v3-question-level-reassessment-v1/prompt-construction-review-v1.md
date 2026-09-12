# Prospective Prompt Construction Review

Status: `reject`

This review applies before the first not-yet-frozen DENIAL v3 mutation. No v3 prompt version, run freeze, or model call exists.

Baseline map: `../v2/prompts/jit-branch-map-v41.md`

Baseline map SHA-256: `a19ac55513c46b99c07d2e67c02b645b40a999d31ff3439aff5f2ce55cad7d9d`

Baseline revision: `prompts/jit-branch-map-revision-v24.md`

Baseline revision SHA-256: `42971c18a3539e2193e743fd5ef50ab23ed1d63115a936547de77b61668566ff`

## Stored diagnosis

The closest stored sample is v2 iteration 6. Its map correctly preserved `four overdrafts in six months` and required five score factors when enquiries ranked fifth. The final first stated four overdrafts, then changed the repeated value to two. It required all five factors but did not expressly state that the key factors must be listed in order of importance. This is verified intermediate-to-final transfer loss. Missing authority and map selection are contradicted as causes.

## Proposed exact diff

```diff
 Preserve bounded legal mechanics exactly. When the supplied authority or map
 gives a number, cap, ordering rule, deadline, exception, conditional extension,
 or list of required items, do not broaden or shorten it. Do not replace an
 enumerated list with an umbrella term.
+Before return, compare every repeated fixed quantity and ordered list in the
+answer with the fixed facts and map, and correct any mismatch or lost ordering
+modifier.
```

## Full resolved proposed prompt

```text
# JIT Branch-Map Revision v25 proposal

Write the complete final answer for product counsel after reviewing the exact
draft, the complete JIT branch map, and the supplied official authority.

The JIT branch map is a review aid, not authority. Verify each map proposition
against the supplied facts and authority before using it. Do not preserve a
map statement that is unsupported, irrelevant, or contradicted by the supplied
facts or authority.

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
Before return, compare every repeated fixed quantity and ordered list in the
answer with the fixed facts and map, and correct any mismatch or lost ordering
modifier.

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

## Construction checks

| Check | Result | Evidence |
|---|---|---|
| State the desired result first | pass | The first instruction requests the complete product-counsel answer. |
| Include only useful context | revise | The proposed comparison targets a verified transfer error but repeats controls already in the prompt. |
| Make the required output clear | pass | The requested final answer, order, content, and word limit are clear. |
| Keep only important failure boundaries | revise | Exact quantities and ordered lists matter, but the current prompt already names numbers, ordering rules, modifiers, lists, map conflicts, and a final confirmation. |
| Remove conflicts and duplicates | reject | The new sentence duplicates the bounded-mechanics paragraph, the modifier-preservation rule, the conflict-reconstruction rule, and the final confirmation. |
| Avoid unnecessary process directions | reject | The sentence adds another internal comparison pass after 11 stored rule mutations moved errors between questions. |
| Include a proportionate final check | pass | The existing prompt already checks supported branches, unsupported statements, source support, exact mechanics, uncertainty, and practical action. |

## Decision

Reject the proposed mutation before versioning or freezing it. The exact desired behavior already exists in the frozen revision prompt. A stochastic failure to follow an existing clear rule does not support adding a duplicate instruction. The 11 stored DENIAL candidates also show cross-question interference: repairs to source classification, fixed-fact handling, timing, or notice content moved Red results among the seed and three adaptive questions.

Under the updated prompt-loop method, stop this affected universal prompt-only version. A later controlled router, process-specific translator, or candidate-population experiment requires separate authorization. This review is a construction screen, not a quality score.
