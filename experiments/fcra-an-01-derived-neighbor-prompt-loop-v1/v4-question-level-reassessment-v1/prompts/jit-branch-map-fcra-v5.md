# FCRA Question-Level Reassessment — Map Candidate 12

Parent: `prompts/jit-branch-map-fcra-v4.md`.

Change: protect express fixed classifications from unnecessary condition
audits.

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
